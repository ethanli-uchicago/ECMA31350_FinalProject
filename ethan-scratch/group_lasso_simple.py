"""Group lasso over channels: the short version.

Question: does a whole TYPE of relationship (a "channel") help predict household take-up?

Each of the 12 channels is one group of 14 features. The model is a logistic regression with a penalty that switches a whole channel on or off:

    minimize  average logloss  +  lam * sum over channels of  sqrt(size) * (length of that channel's coefficients)

Household covariates, caste and survey flags are controls: they are never penalized.
Results are scored on held-out villages, using the same folds as your other models.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import expit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
import models as M  # your data loading, folds and scoring functions

N_LAMBDAS = 20 # how many penalty strengths to try
STEPS = 300 # solver steps per penalty strength

# 1. which columns are which
fd = M.feature_dictionary()
controls = fd[fd["group"].isin(["hh_covariates", "caste", "survey_flag"])]["feature"].tolist()
channels = {name: g[g["group"].isin(["own_position", "leader_relation"])]["feature"].tolist()
            for name, g in fd[fd["layer"].notna() & (fd["layer"] != "combined")].groupby("layer")}
all_cols = controls + [c for cols in channels.values() for c in cols]


# 2. prepare the numbers
def whiten(train, test):
    """Standardize using training rows, then rotate so the columns are uncorrelated.
    (Otherwise a channel's penalty would depend on how its correlated columns are scaled.)"""
    mu, sd = train.mean(0), train.std(0)
    keep = sd > 0
    a, b = (train[:, keep] - mu[keep]) / sd[keep], (test[:, keep] - mu[keep]) / sd[keep]
    eigval, eigvec = np.linalg.eigh(a.T @ a / len(a))
    ok = eigval > 1e-8 * eigval.max()
    rotate = eigvec[:, ok] / np.sqrt(eigval[ok])
    return a @ rotate, b @ rotate


def prepare(train_df, test_df):
    """Matrix = [intercept | controls | channel 1 | channel 2 ...]; also returns, for each
    channel, which columns of the matrix belong to it."""
    parts_tr, parts_te = [np.ones((len(train_df), 1))], [np.ones((len(test_df), 1))]
    for cols in [controls] + list(channels.values()):
        a, b = whiten(train_df[cols].to_numpy(float), test_df[cols].to_numpy(float))
        parts_tr.append(a)
        parts_te.append(b)
    sizes = [p.shape[1] for p in parts_tr]
    ends = np.cumsum(sizes)
    groups = [np.arange(ends[i] - sizes[i], ends[i]) for i in range(2, len(sizes))]  # channels only
    return np.hstack(parts_tr), np.hstack(parts_te), groups


# 3. the solver
def fit(Z, y, groups, lam, theta=None):
    """Proximal gradient descent with momentum. Each step: (a) move the coefficients to fit the
    data better, then (b) shrink each channel's coefficients together, setting the whole
    channel to zero if it is too weak. The intercept and controls are not shrunk."""
    n = len(y)
    step = 4 * n / np.linalg.norm(Z, 2) ** 2           # a safe step size
    if theta is None:
        theta = np.zeros(Z.shape[1])
        theta[0] = np.log(y.mean() / (1 - y.mean()))
    look = theta.copy()                                # momentum point
    t = 1.0
    for _ in range(STEPS):
        gradient = Z.T @ (expit(Z @ look) - y) / n     # (a) how to fit better
        new = look - step * gradient
        for idx in groups:                             # (b) shrink each channel
            length = np.linalg.norm(new[idx])
            cutoff = step * lam * np.sqrt(len(idx))
            new[idx] = 0 if length <= cutoff else new[idx] * (1 - cutoff / length)
        t_next = (1 + np.sqrt(1 + 4 * t * t)) / 2      # momentum update
        look = new + (t - 1) / t_next * (new - theta)
        theta, t = new, t_next
    return theta


def penalty_ladder(Z, y, groups):
    """From the penalty that zeroes every channel, down to 1/1000 of it."""
    controls_only = fit(Z, y, groups, lam=1e9)         # huge penalty: channels stay at zero
    gradient = Z.T @ (expit(Z @ controls_only) - y) / len(y)
    biggest = max(np.linalg.norm(gradient[g]) / np.sqrt(len(g)) for g in groups)
    return np.geomspace(biggest, biggest * 1e-3, N_LAMBDAS), controls_only


# 4. one outer fold
def run_fold(train, test, seed):
    y = train["MF"].to_numpy(float)
    Z, Zte, groups = prepare(train, test)
    lams, controls_only = penalty_ladder(Z, y, groups)

    # choose the penalty by inner cross-validation (inner folds are whole villages too)
    losses = np.zeros((5, len(lams)))
    for k, (tr, va) in enumerate(M.inner_splits(train, seed)):
        Ztr, Zva, g_in = prepare(train.iloc[tr], train.iloc[va])
        theta = None
        for i, lam in enumerate(lams):                 # warm start: reuse the last solution
            theta = fit(Ztr, y[tr], g_in, lam, theta)
            losses[k, i] = M.logloss(y[va], expit(Zva @ theta))
    best = int(losses.mean(0).argmin())

    theta = fit(Z, y, groups, lams[best])              # refit on all training rows
    names = list(channels)
    kept = [n for n, g in zip(names, groups) if np.linalg.norm(theta[g]) > 0]
    return expit(Zte @ theta), expit(Zte @ controls_only), kept


# 5. loop over folds, report
if __name__ == "__main__":
    df = M.load_sample("primary").merge(M.load_outer_folds(), on=["village", "hhid"])
    out, kept_by_fold = [], []
    for f in sorted(df["fold"].unique()):
        train = df[df["fold"] != f].reset_index(drop=True)
        test = df[df["fold"] == f]
        p_gl, p_ctrl, kept = run_fold(train, test, M.SEED + f)
        out.append(pd.DataFrame({"MF": test["MF"].to_numpy(), "group_lasso": p_gl,
                                 "controls_only": p_ctrl}))
        kept_by_fold.append(kept)
        print(f"fold {f}: kept {len(kept)} channels: {kept}", flush=True)
    out = pd.concat(out)

    print("\nHeld-out scores (lower Brier / log loss is better)")
    for name in ["controls_only", "group_lasso"]:
        print(f"  {name:14s} Brier {M.brier(out['MF'], out[name]):.5f}   "
              f"log loss {M.logloss(out['MF'], out[name]):.5f}   AUC {M.auc(out['MF'], out[name]):.3f}")
    print("\nShare of folds in which each channel was kept")
    share = pd.Series({c: np.mean([c in k for k in kept_by_fold]) for c in channels})
    print(share.sort_values(ascending=False).round(2).to_string())
