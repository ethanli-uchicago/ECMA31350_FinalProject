"""Group lasso (logit) over relationship channels.  DRAFT, lives in ethan-scratch.

Idea 1 of the project plan: which network channels predict household take-up?
Each of the 12 survey channels (borrow money, lend money, give advice, ...) is one GROUP of
features (its own-position and leader-relation features, 14 columns per channel). The group
lasso penalty  lam * sum_g sqrt(p_g) * ||b_g||_2  keeps or drops a whole channel at once, so
"which channels matter" is read off directly, instead of lasso picking one correlated column
from each channel.

    minimize   (1/n) * logloss(b0, b_ctrl, b_groups)  +  lam * sum_g sqrt(p_g) * ||b_g||_2

Household covariates, caste and survey flags are UNPENALIZED controls (as in the plan: "only
beta penalized"), so a channel is selected only if it adds signal beyond them.

Design choices (all switchable below, none discussed with the team yet):
  * groups are whitened (orthonormalized) inside the training rows, as Yuan and Lin (2006) and
    Huang and Montoya (2020) recommend, so the penalty does not depend on how a channel's
    correlated columns are scaled or coded;
  * the combined (union) layer is left out by default, because it is the union of the 12 channels
    (redundant) and its neighborhood-composition features sit on it;
  * evaluation reuses the saved village-blocked outer folds and the inner-fold rule of
    analysis/models.py, so scores are on the same held-out households as the existing models.

Run:   python group_lasso_channels.py --test        (solver checks only, ~seconds)
       python group_lasso_channels.py               (nested CV on the primary sample)
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.special import expit

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "analysis"))
import models as M  # noqa: E402  (shared data loading, folds, metrics)

OUT = HERE / "results_group_lasso"
CONTROL_GROUPS = ["hh_covariates", "caste", "survey_flag"]
CHANNEL_GROUPS = ["own_position", "leader_relation"]   # features that form a channel group
N_LAM = 30
LAM_RATIO = 1e-3


# ---------------------------------------------------------------- design
def build_design(include_combined=False, include_neighborhood=False):
    """Returns (control columns, {group name: [columns]}) from the feature dictionary."""
    fd = M.feature_dictionary()
    ctrl = fd.loc[fd["group"].isin(CONTROL_GROUPS), "feature"].tolist()
    groups = {}
    for layer, g in fd[fd["layer"].notna()].groupby("layer", sort=False):
        if layer == "combined" and not include_combined:
            continue
        keep = CHANNEL_GROUPS + (["neighborhood"] if include_neighborhood else [])
        cols = g.loc[g["group"].isin(keep), "feature"].tolist()
        if cols:
            groups[layer] = cols
    return ctrl, groups


def _whiten(Xtr, Xte, tol=1e-8):
    """Standardize on training rows, drop constant columns, then rotate so the training
    covariance is the identity (drops directions with ~zero variance)."""
    mu, sd = Xtr.mean(0), Xtr.std(0)
    keep = sd > 0
    Ztr, Zte = (Xtr[:, keep] - mu[keep]) / sd[keep], (Xte[:, keep] - mu[keep]) / sd[keep]
    if Ztr.shape[1] == 0:
        return Ztr, Zte
    lam, V = np.linalg.eigh(Ztr.T @ Ztr / len(Ztr))
    ok = lam > tol * lam.max()
    W = V[:, ok] / np.sqrt(lam[ok])
    return Ztr @ W, Zte @ W


def _standardize_only(Xtr, Xte):
    mu, sd = Xtr.mean(0), Xtr.std(0)
    keep = sd > 0
    return (Xtr[:, keep] - mu[keep]) / sd[keep], (Xte[:, keep] - mu[keep]) / sd[keep]


def prepare(Xtr, Xte, ctrl_idx, group_idx, whiten=True):
    """Build [intercept | controls | group 1 | group 2 ...] for train and test, and the
    column index lists of the penalized groups. Controls are always whitened (they are
    unpenalized, so this only improves conditioning)."""
    tf = _whiten if whiten else _standardize_only
    blocks_tr, blocks_te = [np.ones((len(Xtr), 1))], [np.ones((len(Xte), 1))]
    col = 1
    if len(ctrl_idx):
        a, b = _whiten(Xtr[:, ctrl_idx], Xte[:, ctrl_idx])
        blocks_tr.append(a), blocks_te.append(b)
        col += a.shape[1]
    groups = []
    for idx in group_idx:
        a, b = tf(Xtr[:, idx], Xte[:, idx])
        if a.shape[1] == 0:
            groups.append(np.array([], int))
            continue
        groups.append(np.arange(col, col + a.shape[1]))
        col += a.shape[1]
        blocks_tr.append(a), blocks_te.append(b)
    return np.hstack(blocks_tr), np.hstack(blocks_te), groups


# ---------------------------------------------------------------- solver
def lipschitz(Zc):
    """Upper bound on the Lipschitz constant of the mean logloss gradient."""
    return float(np.linalg.norm(Zc, 2) ** 2 / (4 * len(Zc)))


def fit_group_lasso(Zc, y, groups, lam, L, theta0=None, max_iter=5000, tol=1e-6):
    """FISTA with gradient restart. Zc: n x d with a leading column of ones (intercept).
    Columns not in any group are unpenalized. Group weights are sqrt(group size)."""
    n, d = Zc.shape
    y = np.asarray(y, float)
    step = 1.0 / L
    if theta0 is None:
        theta = np.zeros(d)
        theta[0] = np.log(y.mean() / (1 - y.mean()))
    else:
        theta = theta0.copy()
    yk, t = theta.copy(), 1.0
    w = [np.sqrt(len(g)) for g in groups]
    converged = False
    for it in range(max_iter):
        grad = Zc.T @ (expit(Zc @ yk) - y) / n
        v = yk - step * grad
        new = v.copy()
        for idx, wg in zip(groups, w):
            if len(idx) == 0:
                continue
            nv = np.linalg.norm(v[idx])
            thr = step * lam * wg
            new[idx] = 0.0 if nv <= thr else v[idx] * (1 - thr / nv)
        if (yk - new) @ (new - theta) > 0:      # gradient restart
            t, yk_next = 1.0, new.copy()
        else:
            t_new = (1 + np.sqrt(1 + 4 * t * t)) / 2
            yk_next = new + (t - 1) / t_new * (new - theta)
            t = t_new
        theta, yk = new, yk_next
        # stop on the optimality conditions (checked every 10 steps), not on step size:
        # with momentum the step size can stay above `tol` long after the solution is reached
        if it % 10 == 9 and kkt_gap(Zc, y, theta, groups, lam) < tol:
            converged = True
            break
    return {"theta": theta, "ok": converged, "iters": it + 1}


def kkt_gap(Zc, y, theta, groups, lam):
    """Largest violation of the optimality conditions (should be near 0)."""
    n = len(y)
    grad = Zc.T @ (expit(Zc @ theta) - y) / n
    pen = np.zeros(len(theta), bool)
    gap = 0.0
    for idx in groups:
        if len(idx) == 0:
            continue
        pen[idx] = True
        wg, nb, gg = np.sqrt(len(idx)), np.linalg.norm(theta[idx]), grad[idx]
        if nb > 0:
            gap = max(gap, np.linalg.norm(gg + lam * wg * theta[idx] / nb))
        else:
            gap = max(gap, max(np.linalg.norm(gg) - lam * wg, 0.0))
    gap = max(gap, np.abs(grad[~pen]).max(initial=0.0))   # unpenalized columns: gradient = 0
    return float(gap)


def lambda_path(Zc, y, groups, L, n_lam=N_LAM, ratio=LAM_RATIO):
    """lam_max = smallest lam at which every group is zero (given the unpenalized fit)."""
    base = fit_group_lasso(Zc, y, groups, lam=1e9, L=L)
    grad = Zc.T @ (expit(Zc @ base["theta"]) - y) / len(y)
    lmax = max(np.linalg.norm(grad[idx]) / np.sqrt(len(idx)) for idx in groups if len(idx))
    return np.geomspace(lmax, lmax * ratio, n_lam), base["theta"]


# ---------------------------------------------------------------- cross-validation
def _path_one_split(X, y, tr, va, ctrl_idx, group_idx, lams, whiten):
    Ztr, Zva, groups = prepare(X[tr], X[va], ctrl_idx, group_idx, whiten)
    L = lipschitz(Ztr)
    out, theta = np.empty(len(lams)), None
    for i, lam in enumerate(lams):
        fit = fit_group_lasso(Ztr, y[tr], groups, lam, L, theta)
        theta = fit["theta"]
        out[i] = M.logloss(y[va], expit(Zva @ theta))
    return out


def model_group_lasso(train, test, splits, ctrl, groups, whiten=True):
    """Tune lam by inner CV on `train`; return held-out probabilities for `test` for the
    CV-min and one-SE choices, plus info rows (selected channels, group norms)."""
    names = list(groups)
    cols = ctrl + [c for n in names for c in groups[n]]
    ctrl_idx = np.arange(len(ctrl))
    start = len(ctrl)
    group_idx = []
    for n in names:
        group_idx.append(np.arange(start, start + len(groups[n])))
        start += len(groups[n])
    Xtr, ytr = train[cols].to_numpy(float), train["MF"].to_numpy(float)
    Xte = test[cols].to_numpy(float)

    Ztr, Zte, g_full = prepare(Xtr, Xte, ctrl_idx, group_idx, whiten)
    L = lipschitz(Ztr)
    lams, _ = lambda_path(Ztr, ytr, g_full, L)
    inner = Parallel(n_jobs=M.N_JOBS, backend="multiprocessing")(
        delayed(_path_one_split)(Xtr, ytr, tr, va, ctrl_idx, group_idx, lams, whiten)
        for tr, va in splits)
    losses = np.stack(inner)                                  # (splits, lam)

    preds, info = {}, []
    for variant, one_se in [("group_lasso_cv_min", False), ("group_lasso_cv_1se", True)]:
        i = M.pick_lambda(losses, one_se)
        fit = fit_group_lasso(Ztr, ytr, g_full, lams[i], L)
        theta = fit["theta"]
        preds[variant] = expit(Zte @ theta)
        norms = {n: float(np.linalg.norm(theta[idx])) if len(idx) else 0.0
                 for n, idx in zip(names, g_full)}
        sel = [n for n, v in norms.items() if v > 0]
        info.append({"variant": variant, "lam": float(lams[i]), "lam_index": int(i),
                     "cv_logloss": float(losses[:, i].mean()), "n_selected": len(sel),
                     "selected": json.dumps(sel), "group_norms": json.dumps(norms),
                     "converged": bool(fit["ok"]),
                     "kkt_gap": kkt_gap(Ztr, ytr, theta, g_full, lams[i])})
    # unpenalized logit on the controls only: the "no channels" reference
    base = fit_group_lasso(Ztr, ytr, g_full, 1e9, L)
    preds["controls_only"] = expit(Zte @ base["theta"])
    info.append({"variant": "controls_only", "n_selected": 0, "selected": "[]"})
    return preds, info


def run_nested(sample="primary", whiten=True, include_combined=False,
               include_neighborhood=False, tag="primary", max_new=None):
    """Outer loop. Each outer fold is cached to results_group_lasso/cache/, so an interrupted
    run resumes where it stopped; max_new stops after that many NEW folds (None = all).
    Returns (preds, infos) once every fold is done, else None."""
    ctrl, groups = build_design(include_combined, include_neighborhood)
    df = M.load_sample(sample).merge(M.load_outer_folds(), on=["village", "hhid"], validate="1:m")
    cache = OUT / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    preds, infos, new, t0 = [], [], 0, time.time()
    todo = list(df.groupby(["repeat", "fold"]).groups)
    for (r, f) in todo:
        path = cache / f"{tag}_r{r}_f{f}.pkl"
        if path.exists():
            p_df, i_rows = pd.read_pickle(path)
        else:
            if max_new is not None and new >= max_new:
                continue
            rep = df[df["repeat"] == r]
            train, test = rep[rep["fold"] != f], rep[rep["fold"] == f]
            assert not set(train["village"]) & set(test["village"])
            splits = M.inner_splits(train.reset_index(drop=True), M.SEED + 1000 * r + f)
            p, info = model_group_lasso(train.reset_index(drop=True), test, splits, ctrl, groups, whiten)
            p_df = []
            for variant, pv in p.items():
                assert np.all((pv >= 0) & (pv <= 1)) and len(pv) == len(test)
                p_df.append(pd.DataFrame({"village": test["village"].to_numpy(),
                                          "hhid": test["hhid"].to_numpy(), "MF": test["MF"].to_numpy(),
                                          "repeat": r, "fold": f, "variant": variant, "p": pv}))
            p_df = pd.concat(p_df, ignore_index=True)
            i_rows = [{**d, "repeat": r, "fold": f} for d in info]
            pd.to_pickle((p_df, i_rows), path)
            new += 1
            print(f"  repeat {r} fold {f}: done ({time.time() - t0:5.0f}s)", flush=True)
        preds.append(p_df)
        infos += i_rows
    if len(preds) < len(todo):
        print(f"{len(preds)}/{len(todo)} folds finished; run again to continue")
        return None
    return (pd.concat(preds, ignore_index=True).assign(model="group_lasso", sample=sample),
            pd.DataFrame(infos).assign(model="group_lasso", sample=sample))


# ---------------------------------------------------------------- reporting
def score_table(preds):
    rows = []
    for (v,), g in preds.groupby(["variant"]):
        rows.append({"variant": v, "brier": M.brier(g["MF"], g["p"]),
                     "logloss": M.logloss(g["MF"], g["p"]), "auc": M.auc(g["MF"], g["p"])})
    return pd.DataFrame(rows).sort_values("brier").reset_index(drop=True)


def selection_stability(infos, variant="group_lasso_cv_min"):
    """Share of outer folds in which each channel is selected."""
    d = infos[infos["variant"] == variant]
    sel = d["selected"].map(json.loads)
    names = sorted({n for s in sel for n in s} | set(json.loads(d["group_norms"].iloc[0])))
    return (pd.Series({n: np.mean([n in s for s in sel]) for n in names})
            .sort_values(ascending=False).rename("share_of_folds_selected"))


def existing_scores(sample="primary"):
    """Pooled scores of the models already run (for a side-by-side)."""
    path = M.RESULTS / "scores_pooled.csv"
    if not path.exists():
        return None
    s = pd.read_csv(path)
    return s[s["sample"] == sample]


# ---------------------------------------------------------------- self-test
def self_test():
    """(1) singleton groups, no controls == the lasso in analysis/models.py (same objective);
    (2) KKT conditions hold for real groups on real data; (3) lam_max really zeroes all groups."""
    rng = np.random.default_rng(0)
    n, p = 800, 12
    X = rng.normal(size=(n, p))
    X[:, 1] += 0.8 * X[:, 0]
    y = (rng.random(n) < expit(-1 + 1.2 * X[:, 0] - 0.9 * X[:, 3])).astype(float)
    Z, _, _ = prepare(X, X, np.array([], int), [np.array([j]) for j in range(p)], whiten=False)
    groups = [np.array([j + 1]) for j in range(p)]
    L = lipschitz(Z)
    lam = 0.03
    ours = fit_group_lasso(Z, y, groups, lam, L)["theta"]
    ref = M.fit_logit(Z[:, 1:], y, lam, alpha=1.0)
    d_b = np.max(np.abs(ours[1:] - ref["b"]))
    d_0 = abs(ours[0] - ref["b0"])
    print(f"test 1  singleton groups vs models.fit_logit lasso: max |diff| coef {d_b:.2e}, intercept {d_0:.2e}")
    assert d_b < 1e-4 and d_0 < 1e-4

    ctrl, grp = build_design()
    df = M.load_sample("primary")
    cols = ctrl + [c for g in grp.values() for c in g]
    X = df[cols].to_numpy(float)
    y = df["MF"].to_numpy(float)
    ctrl_idx = np.arange(len(ctrl))
    start, gidx = len(ctrl), []
    for g in grp.values():
        gidx.append(np.arange(start, start + len(g)))
        start += len(g)
    Z, _, gr = prepare(X, X, ctrl_idx, gidx, whiten=True)
    L = lipschitz(Z)
    lams, _ = lambda_path(Z, y, gr, L)
    print(f"test 2  {len(grp)} channel groups, {len(ctrl)} controls, lam path {lams[0]:.4f} -> {lams[-1]:.5f}")
    top = fit_group_lasso(Z, y, gr, lams[0] * 1.0001, L)["theta"]
    nz_top = sum(np.linalg.norm(top[i]) > 1e-8 for i in gr)
    print(f"test 3  groups nonzero just above lam_max: {nz_top} (should be 0)")
    assert nz_top == 0
    for lam in [lams[5], lams[15], lams[-1]]:
        fit = fit_group_lasso(Z, y, gr, lam, L)
        sel = sum(np.linalg.norm(fit["theta"][i]) > 1e-8 for i in gr)
        print(f"        lam {lam:.5f}: {sel:2d} groups, converged={fit['ok']}, iters={fit['iters']}, "
              f"KKT gap {kkt_gap(Z, y, fit['theta'], gr, lam):.1e}")
        assert kkt_gap(Z, y, fit["theta"], gr, lam) < 1e-4
    print("all checks passed")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--sample", default="primary", choices=list(M.SAMPLES))
    ap.add_argument("--no-whiten", action="store_true", help="standardize only, no orthonormalization")
    ap.add_argument("--combined", action="store_true", help="add the combined layer as a 13th group")
    ap.add_argument("--neighborhood", action="store_true", help="add neighborhood features to groups")
    ap.add_argument("--max-new", type=int, default=None, help="stop after this many new outer folds (resumable)")
    a = ap.parse_args()
    if a.test:
        self_test()
        sys.exit()
    OUT.mkdir(exist_ok=True)
    tag = f"{a.sample}{'_nowhiten' if a.no_whiten else ''}{'_comb' if a.combined else ''}"
    print(f"Group lasso over channels, sample={a.sample}, folds={M.SPLIT}")
    res = run_nested(a.sample, not a.no_whiten, a.combined, a.neighborhood, tag, a.max_new)
    if res is None:
        sys.exit()
    preds, infos = res
    preds.to_parquet(OUT / f"preds_{tag}.parquet", index=False)
    infos.to_parquet(OUT / f"info_{tag}.parquet", index=False)
    sc = score_table(preds)
    sc.to_csv(OUT / f"scores_{tag}.csv", index=False)
    st = selection_stability(infos)
    st.to_csv(OUT / f"selection_stability_{tag}.csv")
    pd.set_option("display.width", 140)
    print("\nPooled out-of-fold scores (village-blocked folds)")
    print(sc.round(5).to_string(index=False))
    ex = existing_scores(a.sample)
    if ex is not None:
        print("\nFor reference, existing models (analysis/results), block B1 = same controls, B4 = all features")
        print(ex[ex["block"].isin(["B1", "B4"]) & ex["variant"].isin(
            ["base_rate", "lasso_cv_min", "elastic_net", "random_forest", "boosting"])]
            [["block", "variant", "brier", "logloss", "auc"]].round(5).to_string(index=False))
    print("\nShare of outer folds in which each channel is selected (CV-min lam)")
    print(st.round(2).to_string())
