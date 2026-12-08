"""Interpretation refits for notebook 07 (decision 2026-12-07: coefficients, permutation
importance by block and channel, SHAP for boosting, partial dependence, learning curve).

Every refit uses the same outer folds and the settings each outer fold chose in the main
run (read from the saved info files), on the full feature set. A refit should therefore
reproduce the saved held-out predictions; `refit_fold` checks this. Everything here is
descriptive: with correlated features, coefficients and importance are split across
near-copies (Zou and Hastie 2005; Strobl et al. 2008) and none is a causal effect.
"""
import json

import numpy as np
import pandas as pd
from scipy.special import expit
from sklearn.ensemble import RandomForestClassifier

import models as M

OUT = M.RESULTS / "interpret"
N_PERM = 10


def feature_meta():
    """Block (C/O/L/N), channel and feature type for every feature of the full set."""
    fd = M.feature_dictionary().set_index("feature")
    part = {g: p for p, gs in M.BLOCK_PARTS.items() for g in gs}
    cols = M.block_features(M.FULL)
    meta = pd.DataFrame({"feature": cols, "block": [part[fd.loc[c, "group"]] for c in cols],
                         "group": [fd.loc[c, "group"] for c in cols],
                         "channel": [fd.loc[c, "layer"] if fd.loc[c, "group"] in ("own_position", "leader_relation")
                                     else "(not a channel)" for c in cols]})
    # feature type: the measure name without the channel prefix (net_<channel>_<measure>)
    meta["measure"] = [c.split("_", 2)[2] if b in ("O", "L") else c for c, b in zip(meta["feature"], meta["block"])]
    return meta


def _saved(model, sample):
    info = pd.read_parquet(M.result_path("info", model, sample, M.FULL))
    preds = pd.read_parquet(M.result_path("preds", model, sample, M.FULL))
    return info, preds


def refit_fold(sample, fold, repeat=0):
    """Refit lasso (CV min), relaxed lasso, elastic net, forest and boosting on one outer
    training set with that fold's saved settings. Returns the test rows, the fitted
    predictors (functions of the unscaled test matrix) and standardized coefficients."""
    import lightgbm as lgb
    cols = M.block_features(M.FULL)
    df = M.load_sample(sample).merge(M.load_outer_folds(), on=["village", "hhid"], validate="1:m")
    df = df[df["repeat"] == repeat]
    train, test = df[df["fold"] != fold], df[df["fold"] == fold]
    Xtr, ytr, Xte = train[cols].to_numpy(float), train["MF"].to_numpy(float), test[cols].to_numpy(float)
    mu, sd = Xtr.mean(0), Xtr.std(0)
    keep = sd > 0
    Ztr = (Xtr[:, keep] - mu[keep]) / sd[keep]
    kcols = [c for c, k in zip(cols, keep) if k]

    def scaler(X):
        return (X[:, keep] - mu[keep]) / sd[keep]

    out = {"test": test, "predict": {}, "coef": {}, "objects": {}}
    pick = lambda info, v: info[(info["variant"] == v) & (info["repeat"] == repeat) & (info["fold"] == fold)].iloc[0]

    # lasso (CV min) and relaxed lasso
    info, _ = _saved("lasso", sample)
    r = pick(info, "lasso_cv_min")
    fit = M.fit_logit(Ztr, ytr, r["lam"], 1.0)
    out["coef"]["lasso_cv_min"] = pd.Series(fit["b"], kcols)
    out["predict"]["lasso_cv_min"] = lambda X, f=fit: expit(f["b0"] + scaler(X) @ f["b"])
    r = pick(info, "relaxed_lasso")
    fit = M.fit_logit(Ztr, ytr, r["lam"], 1.0)
    act, post = M.post_refit(Ztr, ytr, fit["b"])
    g = float(r["gamma"])
    b = g * fit["b"]
    b[act] += (1 - g) * post["b"]
    b0 = g * fit["b0"] + (1 - g) * post["b0"]
    out["coef"]["relaxed_lasso"] = pd.Series(b, kcols)
    out["predict"]["relaxed_lasso"] = lambda X, b0=b0, b=b: expit(b0 + scaler(X) @ b)

    # elastic net
    info, _ = _saved("elastic_net", sample)
    r = pick(info, "elastic_net")
    fit = M.fit_logit(Ztr, ytr, r["lam"], r["alpha"])
    out["coef"]["elastic_net"] = pd.Series(fit["b"], kcols)
    out["predict"]["elastic_net"] = lambda X, f=fit: expit(f["b0"] + scaler(X) @ f["b"])

    # random forest
    info, _ = _saved("random_forest", sample)
    r = pick(info, "random_forest")
    rf = RandomForestClassifier(M.RF_TREES_FINAL, max_features=int(r["mtry"]), min_samples_leaf=int(r["min_leaf"]),
                                n_jobs=-1, random_state=M.SEED).fit(Xtr, ytr)
    out["predict"]["random_forest"] = lambda X, m=rf: m.predict_proba(X)[:, 1]
    out["objects"]["random_forest"] = rf

    # boosting
    info, _ = _saved("boosting", sample)
    r = pick(info, "boosting")
    params = {**M.GBM_PARAMS, "n_estimators": max(int(r["n_trees"]), 1)}
    gb = lgb.LGBMClassifier(num_leaves=int(r["num_leaves"]), random_state=M.SEED, **params).fit(Xtr, ytr)
    out["predict"]["boosting"] = lambda X, m=gb: m.predict_proba(X)[:, 1]
    out["objects"]["boosting"] = gb

    # the refits must reproduce the saved held-out predictions
    out["max_diff"] = {}
    for model, variants in [("lasso", ["lasso_cv_min", "relaxed_lasso"]), ("elastic_net", ["elastic_net"]),
                            ("random_forest", ["random_forest"]), ("boosting", ["boosting"])]:
        _, preds = _saved(model, sample)
        for v in variants:
            sp = preds[(preds["variant"] == v) & (preds["repeat"] == repeat) & (preds["fold"] == fold)]
            sp = sp.set_index("hhid").loc[test["hhid"], "p"].to_numpy()
            out["max_diff"][v] = float(np.abs(out["predict"][v](Xte) - sp).max())
    out["Xte"], out["cols"] = Xte, cols
    return out


def permutation_importance(fitted, groups, models, seed):
    """Rise in held-out Brier when all columns of a group are shuffled together (rows
    permuted jointly, so within-group relations are kept). groups: {name: [columns]}."""
    rng = np.random.default_rng(seed)
    X, y, cols = fitted["Xte"], fitted["test"]["MF"].to_numpy(float), fitted["cols"]
    idx = {c: i for i, c in enumerate(cols)}
    rows = []
    for model in models:
        f = fitted["predict"][model]
        base = M.brier(y, f(X))
        for name, gcols in groups.items():
            j = [idx[c] for c in gcols]
            for d in range(N_PERM):
                Xp = X.copy()
                Xp[:, j] = X[rng.permutation(len(X))][:, j]
                rows.append({"model": model, "group": name, "draw": d, "brier": base,
                             "rise": M.brier(y, f(Xp)) - base})
    return pd.DataFrame(rows)


def shap_boosting(fitted):
    """LightGBM's built-in TreeSHAP contributions on the held-out rows (log-odds scale).
    The contributions plus the bias equal the model's raw score."""
    gb = fitted["objects"]["boosting"]
    X = fitted["Xte"]
    contrib = gb.predict(X, pred_contrib=True)
    raw = gb.predict(X, raw_score=True)
    assert np.allclose(contrib.sum(1), raw, atol=1e-6)
    sh = pd.DataFrame(contrib[:, :-1], columns=fitted["cols"])
    sh.insert(0, "hhid", fitted["test"]["hhid"].to_numpy())
    sh["_bias"] = contrib[:, -1]
    return sh


def pd_grid(sample, features, grid_n=20):
    """One grid per feature, shared by every fold: quantiles of the whole sample."""
    d = M.load_sample(sample)
    return {f: np.unique(np.quantile(d[f].to_numpy(float), np.linspace(0.02, 0.98, grid_n))) for f in features}


def partial_dependence_curves(fitted, grids):
    """Average predicted take-up when one feature is set to each grid value for every
    held-out household (forest and boosting). `grids` comes from `pd_grid`, so every fold
    is evaluated at the same values and the curves can be averaged over folds."""
    X, cols = fitted["Xte"], fitted["cols"]
    rows = []
    for feat, grid in grids.items():
        j = cols.index(feat)
        for model in ("random_forest", "boosting"):
            f = fitted["predict"][model]
            for v in grid:
                Xg = X.copy()
                Xg[:, j] = v
                rows.append({"model": model, "feature": feat, "value": float(v), "mean_p": float(f(Xg).mean())})
    return pd.DataFrame(rows)


def learning_curve(sample, block, fracs=(0.25, 0.5, 0.75, 1.0), repeat=0):
    """Elastic net, fully re-tuned, trained on a random share of each outer fold's
    training villages and scored on the full held-out fold."""
    cols = M.block_features(block)
    df = M.load_sample(sample).merge(M.load_outer_folds(), on=["village", "hhid"], validate="1:m")
    df = df[df["repeat"] == repeat]
    rows = []
    for f in sorted(df["fold"].unique()):
        train_all, test = df[df["fold"] != f], df[df["fold"] == f]
        vill = np.sort(train_all["village"].unique())
        for frac in fracs:
            rng = np.random.default_rng(M.SEED + 7 * f + int(100 * frac))
            keep = rng.choice(vill, max(M.N_INNER, int(round(frac * len(vill)))), replace=False) if frac < 1 else vill
            train = train_all[train_all["village"].isin(keep)].reset_index(drop=True)
            splits = M.inner_splits(train, M.SEED + 1000 * repeat + f)
            p, info = M.model_elastic_net(train[cols].to_numpy(float), train["MF"].to_numpy(float), splits,
                                          test[cols].to_numpy(float), cols)
            y = test["MF"].to_numpy(float)
            rows.append({"sample": sample, "block": block, "fold": f, "frac": frac, "villages": len(keep),
                         "households": len(train), "brier": M.brier(y, p["elastic_net"]),
                         "base": M.brier(y, np.full(len(y), train["MF"].mean()))})
    return pd.DataFrame(rows)
