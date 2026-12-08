"""Shared code for the modelling notebooks (analysis/01-06).

The notebooks call these so their cells stay short. Every choice here is logged in
`methodology_decision_log.md`; choices marked "fill-in" there have not been discussed yet.

Design: nested cross-validation. Outer folds only score; inner folds (inside the outer
training rows) tune. Standardizing, tuning and refitting all happen inside the training
rows of each fold, so held-out households never influence their own predictions.
"""
import os
import json
import time
from itertools import combinations, permutations
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import norm
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "processed"

# ---------------------------------------------------------------- configuration
# SPLIT is FLAGGED for discussion (see the log): "village" holds out whole villages,
# "household" holds out random households. Both can be set from the shell, e.g.
# MF_SPLIT=household MF_REPEATS=5 jupyter nbconvert ...
SPLIT = os.environ.get("MF_SPLIT", "village")
N_REPEATS = int(os.environ.get("MF_REPEATS", "1"))
N_OUTER = 5
N_INNER = 5
SEED = 20261203
N_JOBS = int(os.environ.get("MF_JOBS", "5"))
assert SPLIT in ("village", "household")

# LAYERS (decision 2026-12-07): "channels" drops the combined layer from the own-position
# and leader features, so the models see the 12 channels only; "all" keeps it (old runs).
LAYERS = os.environ.get("MF_LAYERS", "channels")
assert LAYERS in ("channels", "all")

RESULTS = (Path(__file__).resolve().parent / "results"
           / f"{SPLIT}_r{N_REPEATS}{'_channels' if LAYERS == 'channels' else ''}")

# Main sample: surveyed non-leaders (decision 2026-12-05). Comparison: all non-leaders.
SAMPLES = {"main": "main_surveyed_nonleaders.parquet",
           "all_nonleaders": "all_nonleaders.parquet"}

# Feature blocks (decision 2026-12-07): every non-empty subset of the four parts below, so
# every order of adding them can be read off. Parts are `group` values of the dictionary.
BLOCK_PARTS = {"C": ["hh_covariates", "caste", "survey_flag"], "O": ["own_position"],
               "L": ["leader_relation"], "N": ["neighborhood"]}
PART_LABELS = {"C": "covariates", "O": "own position", "L": "leader ties", "N": "neighborhood"}
PARTS = list(BLOCK_PARTS)
BLOCKS = ["+".join(c) for k in range(1, len(PARTS) + 1) for c in combinations(PARTS, k)]
FULL = "+".join(PARTS)


def block_parts(block):
    return block.split("+")


def order_paths():
    """The 24 orders of adding the parts, each as the list of blocks it passes through."""
    return [["+".join(p for p in PARTS if p in order[:i + 1]) for i in range(len(PARTS))]
            for order in permutations(PARTS)]

EPS = 1e-6  # probabilities are clipped to [EPS, 1 - EPS] for log loss


# ---------------------------------------------------------------- data
def load_sample(name):
    df = pd.read_parquet(PROCESSED / SAMPLES[name])
    return df.sort_values(["village", "hhid"]).reset_index(drop=True)


def feature_dictionary():
    return pd.read_csv(PROCESSED / "feature_dictionary.csv")


def block_features(block):
    fd = feature_dictionary()
    groups = [g for p in block_parts(block) for g in BLOCK_PARTS[p]]
    keep = fd["group"].isin(groups)
    if LAYERS == "channels":  # neighborhood features stay (neighbor = tied on any channel)
        keep &= ~((fd["layer"] == "combined") & fd["group"].isin(["own_position", "leader_relation"]))
    return fd.loc[keep, "feature"].tolist()


# ---------------------------------------------------------------- folds
def village_folds(rates, k, rng):
    """Assign villages to k folds with similar take-up: sort villages by take-up rate,
    cut the list into runs of k, and deal each run's villages to the k folds at random."""
    order = rates.sort_values(kind="stable").index.to_numpy()
    fold = {}
    for s in range(0, len(order), k):
        chunk = order[s:s + k]
        fold.update(zip(chunk, rng.permutation(k)[:len(chunk)]))
    return pd.Series(fold)


def make_outer_folds():
    """Outer folds for every repeat, shared by both samples so all models and samples are
    scored on the same held-out villages. Rows cover every household in the comparison
    file (all non-leaders), which contains the main sample. Village folds are balanced on
    the main sample's village take-up; household folds are drawn on the comparison file."""
    df = load_sample("all_nonleaders")
    main = load_sample("main")
    rows = []
    for r in range(N_REPEATS):
        rng = np.random.default_rng(SEED + r)
        if SPLIT == "village":
            vf = village_folds(main.groupby("village")["MF"].mean(), N_OUTER, rng)
            fold = df["village"].map(vf).to_numpy()
        else:
            skf = StratifiedKFold(N_OUTER, shuffle=True, random_state=SEED + r)
            fold = np.empty(len(df), int)
            for f, (_, te) in enumerate(skf.split(df, df["MF"])):
                fold[te] = f
        rows.append(pd.DataFrame({"village": df["village"], "hhid": df["hhid"],
                                  "repeat": r, "fold": fold}))
    out = pd.concat(rows, ignore_index=True)
    RESULTS.mkdir(parents=True, exist_ok=True)
    out.to_parquet(RESULTS / "folds.parquet", index=False)
    return out


def load_outer_folds():
    return pd.read_parquet(RESULTS / "folds.parquet")


def inner_splits(train, seed):
    """Inner folds inside one outer training set, same rule as the outer folds."""
    if SPLIT == "village":
        vf = village_folds(train.groupby("village")["MF"].mean(), N_INNER,
                           np.random.default_rng(seed))
        fold = train["village"].map(vf).to_numpy()
        return [(np.flatnonzero(fold != f), np.flatnonzero(fold == f)) for f in range(N_INNER)]
    skf = StratifiedKFold(N_INNER, shuffle=True, random_state=seed)
    return list(skf.split(train, train["MF"]))


# ---------------------------------------------------------------- metrics
def brier(y, p):
    return float(np.mean((np.asarray(p) - np.asarray(y)) ** 2))


def logloss(y, p):
    p = np.clip(np.asarray(p, float), EPS, 1 - EPS)
    y = np.asarray(y, float)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def auc(y, p):
    return float(roc_auc_score(y, p)) if len(np.unique(y)) == 2 else np.nan


def calibration_bins(y, p, n_bins=10):
    """Mean predicted vs observed take-up within deciles of the prediction."""
    d = pd.DataFrame({"y": y, "p": p})
    d["bin"] = pd.qcut(d["p"].rank(method="first"), n_bins, labels=False)
    return d.groupby("bin").agg(mean_pred=("p", "mean"), obs_rate=("y", "mean"),
                                n=("y", "size")).reset_index()


# ---------------------------------------------------------------- preprocessing
def standardize(Xtr, Xte):
    """Mean 0, variance 1 using training rows only (Lectures 3-4, p.3). Columns that are
    constant in the training rows are dropped (e.g. `surveyed` in the main sample)."""
    mu, sd = Xtr.mean(0), Xtr.std(0)
    keep = sd > 0
    return (Xtr[:, keep] - mu[keep]) / sd[keep], (Xte[:, keep] - mu[keep]) / sd[keep], keep


# ---------------------------------------------------------------- penalized logit
def fit_logit(X, y, lam, alpha=1.0, z0=None):
    """Penalized logit on the glmnet scale:
        (1/n) sum_i logloss_i + lam * (alpha * ||b||_1 + (1 - alpha)/2 * ||b||_2^2),
    intercept unpenalized. alpha = 1 is the lasso (Lecture 6, section 1.5). Solved with
    L-BFGS-B after writing b = b_plus - b_minus with both parts >= 0, which gives exact
    zeros. Returns intercept, coefficients and the solver state (for warm starts)."""
    n, p = X.shape
    y = np.asarray(y, float)
    if alpha == 0:
        def f(z):
            b0, b = z[0], z[1:]
            eta = b0 + X @ b
            r = (expit(eta) - y) / n
            val = np.mean(np.logaddexp(0, eta) - y * eta) + lam / 2 * (b @ b)
            return val, np.concatenate([[r.sum()], X.T @ r + lam * b])
        if z0 is None:
            z0 = np.zeros(p + 1)
            z0[0] = np.log(y.mean() / (1 - y.mean()))
        res = minimize(f, z0, jac=True, method="L-BFGS-B",
                       options={"maxiter": 20000, "ftol": 1e-12, "gtol": 1e-8})
        return {"b0": res.x[0], "b": res.x[1:], "z": res.x, "ok": res.success}

    def f(z):
        b0, bp, bm = z[0], z[1:p + 1], z[p + 1:]
        b = bp - bm
        eta = b0 + X @ b
        r = (expit(eta) - y) / n
        g = X.T @ r
        val = (np.mean(np.logaddexp(0, eta) - y * eta)
               + lam * (alpha * (bp.sum() + bm.sum()) + (1 - alpha) / 2 * (b @ b)))
        ridge = lam * (1 - alpha) * b
        return val, np.concatenate([[r.sum()], g + lam * alpha + ridge, -g + lam * alpha - ridge])
    if z0 is None:
        z0 = np.zeros(2 * p + 1)
        z0[0] = np.log(y.mean() / (1 - y.mean()))
    res = minimize(f, z0, jac=True, method="L-BFGS-B",
                   bounds=[(None, None)] + [(0, None)] * (2 * p),
                   options={"maxiter": 20000, "ftol": 1e-12, "gtol": 1e-8})
    b = res.x[1:p + 1] - res.x[p + 1:]
    b[np.abs(b) < 1e-10] = 0.0
    return {"b0": res.x[0], "b": b, "z": res.x, "ok": res.success}


def kkt_gap(X, y, b0, b, lam, alpha=1.0):
    """Largest violation of the optimality conditions of `fit_logit` (should be ~0)."""
    n = len(y)
    g = X.T @ (expit(b0 + X @ b) - y) / n + lam * (1 - alpha) * b
    nz = b != 0
    gap_nz = np.abs(g[nz] + lam * alpha * np.sign(b[nz])).max(initial=0)
    gap_z = np.maximum(np.abs(g[~nz]) - lam * alpha, 0).max(initial=0)
    return float(max(gap_nz, gap_z))


def near_unpenalized(n):
    """Ridge weight used for 'unpenalized' logits: equivalent to scikit-learn C = 1e4."""
    return 1.0 / (1e4 * n)


def post_refit(X, y, b):
    """Post-lasso: logit on the selected columns only (Lectures 3-4, section 1.3.1, with
    the logit in place of OLS). A tiny ridge (C = 1e4) guards against separation."""
    act = np.flatnonzero(b != 0)
    if len(act) == 0:
        return act, {"b0": np.log(np.mean(y) / (1 - np.mean(y))), "b": np.zeros(0)}
    return act, fit_logit(X[:, act], y, near_unpenalized(len(y)), alpha=0)


def lambda_max(X, y, alpha=1.0):
    """Smallest lam at which every coefficient is zero."""
    return float(np.abs(X.T @ (y - y.mean())).max() / (len(y) * max(alpha, 1e-3)))


def lambda_path(X, y, alpha=1.0, n_lam=30, ratio=1e-3):
    lmax = lambda_max(X, y, alpha)
    return np.geomspace(lmax, lmax * ratio, n_lam)


def plugin_lambda_logit(n, p, c=1.1, gamma=None):
    """Plug-in penalty of hdm::rlassologit (Chernozhukov, Hansen and Spindler 2016,
    package source R/rlassologit.R): lambda0 = c/2 * sqrt(n) * qnorm(1 - gamma/(2p)),
    gamma = 0.1/log(n), passed to glmnet as lambda0 / (2n). Returned on the glmnet scale
    used by `fit_logit`; scikit-learn's C equals 1 / (n * lambda)."""
    gamma = 0.1 / np.log(n) if gamma is None else gamma
    lambda0 = c / 2 * np.sqrt(n) * norm.ppf(1 - gamma / (2 * p))
    return float(lambda0 / (2 * n))


def _path_one_split(X, y, tr, va, alpha, lams, gammas):
    """Validation log loss along the lam path for one inner split; with gammas < 1 also
    for the relaxed blend gamma * lasso + (1 - gamma) * post-lasso."""
    Xtr, Xva, _ = standardize(X[tr], X[va])
    ytr, yva = y[tr], y[va]
    out = np.empty((len(lams), len(gammas)))
    z = None
    for i, lam in enumerate(lams):
        fit = fit_logit(Xtr, ytr, lam, alpha, z)
        z = fit["z"]
        eta_l = fit["b0"] + Xva @ fit["b"]
        if min(gammas) < 1:
            act, post = post_refit(Xtr, ytr, fit["b"])
            eta_p = post["b0"] + Xva[:, act] @ post["b"]
        for k, g in enumerate(gammas):
            eta = eta_l if g == 1 else g * eta_l + (1 - g) * eta_p
            out[i, k] = logloss(yva, expit(eta))
    return out


def cv_path(X, y, splits, alpha, lams, gammas=(1.0,)):
    """Inner-CV log loss, shape (n_splits, n_lam, n_gamma)."""
    res = Parallel(n_jobs=N_JOBS)(delayed(_path_one_split)(X, y, tr, va, alpha, lams, list(gammas))
                                  for tr, va in splits)
    return np.stack(res)


def pick_lambda(losses, one_se=False):
    """losses: (n_splits, n_lam). Index of the lam with the lowest mean inner-CV loss, or
    with one_se the largest lam within one standard error of that minimum (glmnet)."""
    mean = losses.mean(0)
    se = losses.std(0, ddof=1) / np.sqrt(losses.shape[0])
    i = int(np.argmin(mean))
    if not one_se:
        return i
    return int(np.flatnonzero(mean <= mean[i] + se[i])[0])  # lams run from large to small


def _info(variant, cols, b=None, **kw):
    d = {"variant": variant, **kw}
    if b is not None:
        sel = [c for c, bj in zip(cols, b) if bj != 0]
        d.update(n_selected=len(sel), selected=json.dumps(sel))
    return d


# ---------------------------------------------------------------- models
# Each model: fn(Xtr, ytr, splits, Xte, cols) -> ({variant: p_test}, [info dicts]).
# Xtr / Xte are unscaled; each model standardizes inside its own training rows.

def model_baselines(Xtr, ytr, splits, Xte, cols):
    """Training base rate, and a near-unpenalized logit on the same features."""
    Ztr, Zte, keep = standardize(Xtr, Xte)
    fit = fit_logit(Ztr, ytr, near_unpenalized(len(ytr)), alpha=0)
    return ({"base_rate": np.full(len(Xte), ytr.mean()),
             "logit": expit(fit["b0"] + Zte @ fit["b"])},
            [_info("base_rate", cols), _info("logit", cols, converged=bool(fit["ok"]))])


RELAX_GAMMAS = [round(g, 1) for g in np.linspace(1, 0, 11)]


def model_lasso(Xtr, ytr, splits, Xte, cols):
    """L1 logit with lam by inner CV (min and one-SE), relaxed lasso (lam and gamma by
    inner CV), and the plug-in lam with and without the post-lasso refit."""
    Ztr, Zte, keep = standardize(Xtr, Xte)
    kcols = [c for c, k in zip(cols, keep) if k]
    lams = lambda_path(Ztr, ytr, 1.0)
    L = cv_path(Xtr, ytr, splits, 1.0, lams, RELAX_GAMMAS)      # (splits, lam, gamma)
    preds, info = {}, []

    def lasso_at(lam):
        return fit_logit(Ztr, ytr, lam, 1.0)

    for variant, one_se in [("lasso_cv_min", False), ("lasso_cv_1se", True)]:
        i = pick_lambda(L[:, :, 0], one_se)
        fit = lasso_at(lams[i])
        preds[variant] = expit(fit["b0"] + Zte @ fit["b"])
        info.append(_info(variant, kcols, fit["b"], lam=lams[i], lam_index=i,
                          cv_logloss=float(L[:, i, 0].mean())))

    mean = L.mean(0)
    i, k = np.unravel_index(np.argmin(mean), mean.shape)
    g = RELAX_GAMMAS[k]
    fit = lasso_at(lams[i])
    act, post = post_refit(Ztr, ytr, fit["b"])
    eta = g * (fit["b0"] + Zte @ fit["b"]) + (1 - g) * (post["b0"] + Zte[:, act] @ post["b"])
    preds["relaxed_lasso"] = expit(eta)
    info.append(_info("relaxed_lasso", kcols, fit["b"], lam=lams[i], lam_index=int(i),
                      gamma=g, cv_logloss=float(mean[i, k])))

    lam_pi = plugin_lambda_logit(*Ztr.shape)
    fit = lasso_at(lam_pi)
    preds["plugin_lasso"] = expit(fit["b0"] + Zte @ fit["b"])
    info.append(_info("plugin_lasso", kcols, fit["b"], lam=lam_pi,
                      kkt_gap=kkt_gap(Ztr, ytr, fit["b0"], fit["b"], lam_pi)))
    act, post = post_refit(Ztr, ytr, fit["b"])
    preds["plugin_post"] = expit(post["b0"] + Zte[:, act] @ post["b"])
    info.append(_info("plugin_post", kcols, fit["b"], lam=lam_pi))
    return preds, info


ENET_ALPHAS = [0.1, 0.5, 0.9, 0.95, 1.0]


def model_elastic_net(Xtr, ytr, splits, Xte, cols):
    """Elastic-net logit; the L1 share alpha and lam are both chosen by inner CV."""
    Ztr, Zte, keep = standardize(Xtr, Xte)
    kcols = [c for c, k in zip(cols, keep) if k]
    best = None
    for a in ENET_ALPHAS:
        lams = lambda_path(Ztr, ytr, a)
        L = cv_path(Xtr, ytr, splits, a, lams)[:, :, 0]
        i = pick_lambda(L)
        if best is None or L[:, i].mean() < best[0]:
            best = (L[:, i].mean(), a, lams[i], i)
    loss, a, lam, i = best
    fit = fit_logit(Ztr, ytr, lam, a)
    return ({"elastic_net": expit(fit["b0"] + Zte @ fit["b"])},
            [_info("elastic_net", kcols, fit["b"], alpha=a, lam=lam, lam_index=i,
                   cv_logloss=float(loss))])


RF_MTRY = [5, 8, 15, 30, 60]
RF_MIN_LEAF = [1, 5, 20]
RF_TREES_TUNE = 250
RF_TREES_FINAL = 500


def model_random_forest(Xtr, ytr, splits, Xte, cols):
    """Probability forest. mtry and minimum leaf size by inner CV on log loss."""
    p = Xtr.shape[1]
    grid = sorted({(min(m, p), leaf) for m in RF_MTRY for leaf in RF_MIN_LEAF})
    scores = {}
    for m, leaf in grid:
        losses = []
        for tr, va in splits:
            rf = RandomForestClassifier(RF_TREES_TUNE, max_features=m, min_samples_leaf=leaf,
                                        n_jobs=-1, random_state=SEED).fit(Xtr[tr], ytr[tr])
            losses.append(logloss(ytr[va], rf.predict_proba(Xtr[va])[:, 1]))
        scores[(m, leaf)] = float(np.mean(losses))
    m, leaf = min(scores, key=scores.get)
    rf = RandomForestClassifier(RF_TREES_FINAL, max_features=m, min_samples_leaf=leaf,
                                n_jobs=-1, random_state=SEED).fit(Xtr, ytr)
    return ({"random_forest": rf.predict_proba(Xte)[:, 1]},
            [_info("random_forest", cols, mtry=m, min_leaf=leaf, cv_logloss=scores[(m, leaf)],
                   grid=json.dumps({f"{k[0]}_{k[1]}": v for k, v in scores.items()}))])


GBM_LEAVES = [4, 8, 16, 32]
GBM_PARAMS = dict(learning_rate=0.05, subsample=0.8, subsample_freq=1, colsample_bytree=0.8,
                  n_estimators=3000, verbose=-1, deterministic=True, force_row_wise=True)
GBM_EARLY_STOP = 100


def model_boosting(Xtr, ytr, splits, Xte, cols):
    """LightGBM. num_leaves by inner CV; number of trees by early stopping on the inner
    validation villages' log loss (median best iteration across inner folds)."""
    import lightgbm as lgb
    scores, iters = {}, {}
    for leaves in GBM_LEAVES:
        losses, best = [], []
        for tr, va in splits:
            m = lgb.LGBMClassifier(num_leaves=leaves, random_state=SEED, **GBM_PARAMS)
            m.fit(Xtr[tr], ytr[tr], eval_X=(Xtr[va],), eval_y=(ytr[va],), eval_metric="binary_logloss",
                  callbacks=[lgb.early_stopping(GBM_EARLY_STOP, verbose=False)])
            best.append(m.best_iteration_)
            losses.append(logloss(ytr[va], m.predict_proba(Xtr[va], num_iteration=m.best_iteration_)[:, 1]))
        scores[leaves], iters[leaves] = float(np.mean(losses)), int(np.median(best))
    leaves = min(scores, key=scores.get)
    params = {**GBM_PARAMS, "n_estimators": max(iters[leaves], 1)}
    m = lgb.LGBMClassifier(num_leaves=leaves, random_state=SEED, **params).fit(Xtr, ytr)
    return ({"boosting": m.predict_proba(Xte)[:, 1]},
            [_info("boosting", cols, num_leaves=leaves, n_trees=iters[leaves],
                   cv_logloss=scores[leaves],
                   grid=json.dumps({str(k): [scores[k], iters[k]] for k in GBM_LEAVES}))])


MODELS = {"baselines": model_baselines, "lasso": model_lasso, "elastic_net": model_elastic_net,
          "random_forest": model_random_forest, "boosting": model_boosting}


# ---------------------------------------------------------------- nested CV driver
def result_path(kind, model, sample, block):
    return RESULTS / f"{kind}_{model}_{sample}_{block}.parquet"


def run_nested(model, sample, block, force=False):
    """Outer loop over repeats and folds; the model tunes on inner folds of the outer
    training rows. Saves held-out predictions and per-fold info; reuses saved results
    unless force=True."""
    pp, ip = result_path("preds", model, sample, block), result_path("info", model, sample, block)
    if pp.exists() and ip.exists() and not force:
        return pd.read_parquet(pp), pd.read_parquet(ip)
    t0 = time.time()
    df = load_sample(sample).merge(load_outer_folds(), on=["village", "hhid"], validate="1:m")
    cols = block_features(block)
    preds, infos = [], []
    for (r, f), _ in df.groupby(["repeat", "fold"]):
        rep = df[df["repeat"] == r]
        train, test = rep[rep["fold"] != f], rep[rep["fold"] == f]
        if SPLIT == "village":
            assert not set(train["village"]) & set(test["village"])
        splits = inner_splits(train.reset_index(drop=True), SEED + 1000 * r + f)
        p, info = MODELS[model](train[cols].to_numpy(float), train["MF"].to_numpy(float),
                                splits, test[cols].to_numpy(float), cols)
        for variant, pv in p.items():
            assert np.all((pv >= 0) & (pv <= 1)) and len(pv) == len(test)
            preds.append(pd.DataFrame({"village": test["village"].to_numpy(),
                                       "hhid": test["hhid"].to_numpy(), "MF": test["MF"].to_numpy(),
                                       "repeat": r, "fold": f, "variant": variant, "p": pv}))
        infos += [{**d, "repeat": r, "fold": f} for d in info]
    preds = pd.concat(preds, ignore_index=True).assign(model=model, sample=sample, block=block)
    infos = pd.DataFrame(infos).assign(model=model, sample=sample, block=block)
    RESULTS.mkdir(parents=True, exist_ok=True)
    preds.to_parquet(pp, index=False)
    infos.to_parquet(ip, index=False)
    print(f"{model:14s} {sample:9s} {block}: {time.time() - t0:6.1f}s")
    return preds, infos


def run_all(model, samples=("main", "all_nonleaders"), blocks=BLOCKS, force=False):
    out = [run_nested(model, s, b, force) for s in samples for b in blocks]
    return (pd.concat([o[0] for o in out], ignore_index=True),
            pd.concat([o[1] for o in out], ignore_index=True))


# ---------------------------------------------------------------- results
def load_all_preds():
    return pd.concat([pd.read_parquet(p) for p in sorted(RESULTS.glob("preds_*.parquet"))],
                     ignore_index=True)


def load_all_info():
    return pd.concat([pd.read_parquet(p) for p in sorted(RESULTS.glob("info_*.parquet"))],
                     ignore_index=True)


KEYS = ["sample", "block", "model", "variant"]


def fold_scores(preds):
    """Brier, log loss and AUC for every model x variant x sample x block x repeat x fold."""
    rows = []
    for k, g in preds.groupby(KEYS + ["repeat", "fold"]):
        rows.append(dict(zip(KEYS + ["repeat", "fold"], k), n=len(g), brier=brier(g["MF"], g["p"]),
                         logloss=logloss(g["MF"], g["p"]), auc=auc(g["MF"], g["p"])))
    return pd.DataFrame(rows)


def pooled_scores(preds):
    """Scores on all out-of-fold predictions of a repeat pooled, averaged over repeats."""
    rows = []
    for k, g in preds.groupby(KEYS + ["repeat"]):
        rows.append(dict(zip(KEYS + ["repeat"], k), brier=brier(g["MF"], g["p"]),
                         logloss=logloss(g["MF"], g["p"]), auc=auc(g["MF"], g["p"])))
    return pd.DataFrame(rows).groupby(KEYS)[["brier", "logloss", "auc"]].mean().reset_index()
