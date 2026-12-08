"""Builds the figure and table pack in results/<run>/report/ (notebook 08).

Reads only saved results (notebooks 01-07); nothing is refit. Every table is written as
.csv and .md, every figure as .png, and each file is registered with a one-line note so
`index.md` lists everything. All outputs are descriptive prediction, not causal effects.
"""
import json
import os
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd

import models as M
import interpret as I
import report_guides as G

REPORT = M.RESULTS / "report"
SAMPLES = list(M.SAMPLES)
SAMPLE_LABEL = {"main": "main sample (3,800 surveyed non-leaders)",
                "all_nonleaders": "comparison sample (8,441 non-leaders)"}

# fixed categorical order (dataviz reference palette, validated); models and blocks
SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
MODELS6 = ["lasso_cv_min", "relaxed_lasso", "plugin_post", "elastic_net", "random_forest", "boosting"]
ALL_VARIANTS = ["lasso_cv_min", "lasso_cv_1se", "relaxed_lasso", "plugin_lasso", "plugin_post",
                "elastic_net", "random_forest", "boosting"]
LABEL = {"base_rate": "Base rate", "logit": "Logit (C only)", "lasso_cv_min": "Lasso (CV)",
         "lasso_cv_1se": "Lasso (1-SE)", "relaxed_lasso": "Relaxed lasso", "plugin_lasso": "Plug-in lasso",
         "plugin_post": "Plug-in post-lasso", "elastic_net": "Elastic net", "random_forest": "Random forest",
         "boosting": "Boosting"}
# boosting takes violet so it is not confused with the aqua of plug-in post-lasso
MCOLOR = {"lasso_cv_min": SERIES[0], "relaxed_lasso": SERIES[1], "plugin_post": SERIES[2], "elastic_net": SERIES[3],
          "random_forest": SERIES[4], "boosting": SERIES[6], "lasso_cv_1se": "#52514e", "plugin_lasso": SERIES[5]}
BCOLOR = {"C": SERIES[0], "O": SERIES[1], "L": SERIES[2], "N": SERIES[3]}
BLABEL = M.PART_LABELS
GRAY, INK, INK2 = "#888888", "#0b0b0b", "#52514e"
SEQ = LinearSegmentedColormap.from_list("seq", ["#cde2fb", "#86b6ef", "#3987e5", "#1c5cab", "#0d366b"])
DIV = LinearSegmentedColormap.from_list("div", ["#e34948", "#f0efec", "#2a78d6"])  # red = worse, blue = better

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e6e6e6", "axes.edgecolor": GRAY, "font.size": 9.5,
                     "axes.titlesize": 10.5, "axes.titlelocation": "left", "figure.dpi": 100, "axes.axisbelow": True})

TOL = 1e-9   # a gain smaller than this is floating-point noise (e.g. a model that keeps nothing equals the base rate)
REGISTRY = []   # (folder, file, kind, note)


# ---------------------------------------------------------------- saving
def _folder(folder):
    d = REPORT / folder
    d.mkdir(parents=True, exist_ok=True)
    return d


def to_markdown(df, index=True, floatfmt=4):
    """Plain pipe table (pandas' to_markdown needs the tabulate package, not installed)."""
    out = df.reset_index() if index else df.copy()
    out.columns = [" / ".join(map(str, c)) if isinstance(c, tuple) else str(c) for c in out.columns]

    def fmt(v):
        if isinstance(v, (float, np.floating)):
            return "" if not np.isfinite(v) else f"{v:.{floatfmt}f}"
        return str(v)
    rows = [[fmt(v) for v in r] for r in out.itertuples(index=False)]
    head = "| " + " | ".join(out.columns) + " |"
    sep = "|" + "|".join("---" for _ in out.columns) + "|"
    return "\n".join([head, sep] + ["| " + " | ".join(r) + " |" for r in rows])


def table(df, folder, name, note, index=True, floatfmt=4):
    d = _folder(folder)
    df.to_csv(d / f"{name}.csv", index=index)
    (d / f"{name}.md").write_text(f"{note}\n\n" + to_markdown(df, index, floatfmt) + "\n")
    REGISTRY.append((folder, f"{name}.csv / .md", "table", note))
    return df


def figure(fig, folder, name, note, headline=False):
    d = _folder(folder)
    fig.savefig(d / f"{name}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    REGISTRY.append((folder, f"{name}.png", "figure", note))
    if headline:
        h = _folder("00_headline")
        shutil.copy(d / f"{name}.png", h / f"{name}.png")
        REGISTRY.append(("00_headline", f"{name}.png", "figure", f"(copy of {folder}/{name}.png) {note}"))


def ref_lines(ax, base, oracle, horizontal=True):
    for val, ls, name in [(base, "--", "base rate"), (oracle, ":", "village-mean oracle")]:
        if horizontal:
            ax.axhline(val, color=GRAY, lw=1, ls=ls)
            ax.text(ax.get_xlim()[0], val, f" {name}", va="bottom", color=INK2, fontsize=8)
        else:
            ax.axvline(val, color=GRAY, lw=1, ls=ls)
            ax.text(val, ax.get_ylim()[1], f" {name}", va="top", ha="left", color=INK2, fontsize=8, rotation=90)


def heatmap(ax, mat, cmap, fmt="{:.4f}", center=None, vmin=None, vmax=None, fontsize=7):
    data = mat.to_numpy(float)
    if center is not None:
        lim = np.nanmax(np.abs(data - center))
        vmin, vmax = center - lim, center + lim
    im = ax.imshow(data, cmap=cmap, aspect="auto", vmin=vmin, vmax=vmax)
    ax.set_xticks(range(mat.shape[1]), mat.columns, rotation=45, ha="right")
    ax.set_yticks(range(mat.shape[0]), mat.index)
    ax.grid(False)
    lo, hi = im.get_clim()
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            v = data[i, j]
            if np.isfinite(v):
                dark = (v - lo) / (hi - lo + 1e-12)
                light_text = (dark > 0.6) if center is None else abs(v - center) / (hi - center + 1e-12) > 0.6
                ax.text(j, i, fmt.format(v), ha="center", va="center", fontsize=fontsize,
                        color="#ffffff" if light_text else INK)
    return im


# ---------------------------------------------------------------- data
def load():
    D = {}
    D["pooled"] = pd.read_csv(M.RESULTS / "scores_pooled.csv")
    D["folds"] = pd.read_csv(M.RESULTS / "scores_by_fold.csv")
    D["shares"] = pd.read_csv(M.RESULTS / "block_shares.csv")
    D["paths"] = pd.read_csv(M.RESULTS / "order_paths_by_fold.csv")
    D["preds"] = M.load_all_preds()
    D["info"] = M.load_all_info()
    D["samples"] = {s: M.load_sample(s) for s in SAMPLES}
    D["base"] = D["pooled"][D["pooled"]["variant"] == "base_rate"].set_index("sample")["brier"]
    D["oracle"] = {s: M.brier(d["MF"], d.groupby("village")["MF"].transform("mean")) for s, d in D["samples"].items()}
    D["meta"] = I.feature_meta()
    for k in ["coef", "perm", "shap", "pdp", "learning_curve", "refit_check"]:
        p = I.OUT / f"{k}.parquet"
        D[k] = pd.read_parquet(p) if p.exists() else None
    old = M.RESULTS.parent / M.RESULTS.name.replace("_channels", "") / "scores_pooled.csv"
    D["old"] = pd.read_csv(old) if old.exists() else None
    return D


def model_order(df, level=None):
    """Reorder rows (labelled with LABEL names) into the fixed model order."""
    order = [LABEL[v] for v in ["base_rate", "logit"] + ALL_VARIANTS]
    if level is None:
        return df.loc[[o for o in order if o in df.index]]
    return df.reindex(sorted(df.index, key=lambda k: (order.index(k[level]) if k[level] in order else 99, k)))


def brier_wide(D, sample, metric="brier", variants=ALL_VARIANTS):
    p = D["pooled"][(D["pooled"]["sample"] == sample) & D["pooled"]["variant"].isin(variants)]
    w = p.pivot_table(index="variant", columns="block", values=metric)[M.BLOCKS]
    return w.loc[[v for v in variants if v in w.index]].rename(index=LABEL)


# ---------------------------------------------------------------- 01 scores
def section_headline_table(D):
    for s in SAMPLES:
        pr = D["pooled"][D["pooled"]["sample"] == s].set_index(["variant", "block"])
        fs = D["folds"][D["folds"]["sample"] == s]
        base_f = fs[fs["variant"] == "base_rate"].set_index("fold")["brier"]
        rows = []
        for v in ALL_VARIANTS:
            r = {"model": LABEL[v]}
            for blk, name in [("C", "C"), (M.FULL, "full")]:
                r[f"Brier {name}"] = pr.loc[(v, blk), "brier"]
                r[f"% gain {name}"] = (D["base"][s] - pr.loc[(v, blk), "brier"]) / D["base"][s] * 100
                r[f"AUC {name}"] = pr.loc[(v, blk), "auc"]
                fb = fs[(fs["variant"] == v) & (fs["block"] == blk)].set_index("fold")["brier"]
                r[f"folds beating base {name}"] = f"{int(((base_f - fb) > TOL).sum())}/5"
            rows.append(r)
        t = pd.DataFrame(rows).set_index("model")
        table(t, "00_headline", f"summary_{s}", f"Headline table, {SAMPLE_LABEL[s]}: pooled Brier, % gain over the base rate ({D['base'][s]:.4f}), AUC and folds beating the base rate, for covariates only (C) and the full set (C+O+L+N, 235 features). Village-mean oracle (not a model): {D['oracle'][s]:.4f}.", floatfmt=4)


def section_scores(D):
    F = "01_scores"
    for s in SAMPLES:
        for metric in ["brier", "logloss", "auc"]:
            w = brier_wide(D, s, metric)
            table(w, F, f"{metric}_pooled_{s}", f"Pooled held-out {metric} for every model (rows) and feature set (columns), {SAMPLE_LABEL[s]}. "
                  + ("Lower is better." if metric != "auc" else "Higher is better; 0.5 is no ranking."))
        base = D["base"][s]
        imp = (base - brier_wide(D, s)) / base * 100
        table(imp, F, f"improvement_pct_{s}", f"% improvement in Brier over the base rate ({base:.4f}), {SAMPLE_LABEL[s]}. Positive = better than the base rate.", floatfmt=2)
        bl = D["pooled"].query("sample == @s and variant in ['base_rate', 'logit']")[["variant", "brier", "logloss", "auc"]]
        bl = pd.concat([bl, pd.DataFrame([{"variant": "village-mean oracle (reference, not a model)", "brier": D["oracle"][s]}])])
        table(bl.set_index("variant").rename(index=LABEL), F, f"baselines_{s}", f"Baselines and the village-mean oracle, {SAMPLE_LABEL[s]}.")
        fig, ax = plt.subplots(figsize=(11, 3.8))
        w = brier_wide(D, s)
        im = heatmap(ax, base - w, DIV, fmt="{:+.4f}", center=0.0, fontsize=6.3)
        ax.set_title(f"Gain over the base rate (base-rate Brier {base:.4f} − model Brier), {SAMPLE_LABEL[s]}. Positive / blue = better, red = worse")
        fig.colorbar(im, ax=ax, shrink=0.8, label="drop in Brier vs base rate")
        figure(fig, F, f"brier_heatmap_{s}", f"Every model × feature set: drop in Brier from the base rate (positive = better), {SAMPLE_LABEL[s]}.", headline=(s == "main"))
        fig, ax = plt.subplots(figsize=(11, 3.8))
        im = heatmap(ax, brier_wide(D, s, "auc"), SEQ, fmt="{:.3f}", fontsize=6.3)
        ax.set_title(f"Held-out AUC (0.5 = no ranking), {SAMPLE_LABEL[s]}")
        fig.colorbar(im, ax=ax, shrink=0.8, label="AUC")
        figure(fig, F, f"auc_heatmap_{s}", f"Every model × feature set, held-out AUC, {SAMPLE_LABEL[s]}.")
        fig, ax = plt.subplots(figsize=(11, 3.8))
        lb = D["pooled"].query("sample == @s and variant == 'base_rate'")["logloss"].iloc[0]
        im = heatmap(ax, lb - brier_wide(D, s, "logloss"), DIV, fmt="{:+.4f}", center=0.0, fontsize=6.3)
        ax.set_title(f"Gain in log loss over the base rate ({lb:.4f}), {SAMPLE_LABEL[s]}. Positive / blue = better")
        fig.colorbar(im, ax=ax, shrink=0.8, label="drop in log loss vs base rate")
        figure(fig, F, f"logloss_heatmap_{s}", f"Every model × feature set: drop in log loss from the base rate, {SAMPLE_LABEL[s]}.")

    # fold by fold, full set
    fs = D["folds"]
    rows = []
    for s in SAMPLES:
        f = fs[(fs["sample"] == s) & (fs["block"].isin([M.FULL, "C"]) | (fs["variant"] == "base_rate"))]
        f = f.assign(col=f["variant"].map(LABEL) + ", " + f["block"].where(f["variant"] != "base_rate", "-"))
        w = f.pivot_table(index="fold", columns="col", values="brier")
        table(w, F, f"brier_by_fold_{s}", f"Brier per outer fold (8-9 held-out villages each) for the covariates-only set C and the full set, {SAMPLE_LABEL[s]}.")
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=False)
    for ax, s in zip(axes, SAMPLES):
        f = fs[fs["sample"] == s]
        base = f[f["variant"] == "base_rate"].set_index("fold")["brier"]
        for k, v in enumerate(MODELS6):
            for j, blk in enumerate(["C", M.FULL]):
                g = f[(f["variant"] == v) & (f["block"] == blk)].set_index("fold")["brier"]
                gain = (base - g).loc[g.index]
                x = k + (j - 0.5) * 0.3
                ax.scatter(np.full(len(gain), x), gain, color=MCOLOR[v], s=28, marker="o" if blk == "C" else "D",
                           edgecolor="white", lw=0.8, zorder=3)
        ax.axhline(0, color=GRAY, lw=1, ls="--")
        ax.set_xticks(range(len(MODELS6)), [LABEL[v] for v in MODELS6], rotation=30, ha="right")
        ax.set_ylabel("base-rate Brier − model Brier (higher is better)")
        ax.set_title(f"Gain over the base rate in each of the 5 held-out folds\n{SAMPLE_LABEL[s]}")
    axes[0].scatter([], [], marker="o", color=GRAY, label="C (covariates only)")
    axes[0].scatter([], [], marker="D", color=GRAY, label="C+O+L+N (all 235)")
    axes[0].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    figure(fig, F, "gain_vs_base_by_fold", "Fold-by-fold gain over the base rate for C and the full set; one dot per fold. Shows how noisy the scores are.", headline=True)
    # how often each model beats the base rate
    base = fs[fs["variant"] == "base_rate"][["sample", "fold", "brier"]].rename(columns={"brier": "base"})
    v = fs[fs["variant"].isin(ALL_VARIANTS)].merge(base, on=["sample", "fold"])
    v["beats"] = v["brier"] < v["base"] - TOL
    for s in SAMPLES:
        w = model_order(v[v["sample"] == s].pivot_table(index="variant", columns="block", values="beats", aggfunc="sum")[M.BLOCKS].rename(index=LABEL))
        table(w.astype(int), F, f"folds_beating_base_{s}", f"Number of the 5 held-out folds in which each model beats the base rate by more than {TOL:g} (smaller gains are floating-point noise, e.g. Lasso 1-SE keeping nothing), {SAMPLE_LABEL[s]}.")
    # Brier by set dot plot (both samples)
    for s in SAMPLES:
        pr = D["pooled"][(D["pooled"]["sample"] == s) & D["pooled"]["variant"].isin(MODELS6)]
        order = pr[pr["variant"] == "elastic_net"].sort_values("brier")["block"].tolist()
        fig, ax = plt.subplots(figsize=(8, 5.4))
        ys = np.arange(len(order))
        for k, v in enumerate(MODELS6):
            g = pr[pr["variant"] == v].set_index("block").loc[order, "brier"]
            ax.plot(g.to_numpy(), ys + (k - 2.5) * 0.11, "o", color=MCOLOR[v], ms=6, mec="white", mew=1, label=LABEL[v])
        ax.set_yticks(ys, order); ax.invert_yaxis()
        ax.set_xlabel("Brier score (lower is better)")
        ref_lines(ax, D["base"][s], D["oracle"][s], horizontal=False)
        ax.set_title(f"Held-out Brier by feature set (sorted by elastic net), {SAMPLE_LABEL[s]}")
        ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1.02, 1))
        figure(fig, F, f"brier_by_set_{s}", f"Every feature set, all six main models, with base-rate and village-oracle lines, {SAMPLE_LABEL[s]}.", headline=(s == "main"))


# ---------------------------------------------------------------- 02 permutations
def section_permutations(D):
    F = "02_permutations"
    sh = D["shares"]
    for s in SAMPLES:
        t = sh[sh["sample"] == s].pivot_table(index="variant", columns="block", values="mean")[M.PARTS]
        t = t.loc[[v for v in ALL_VARIANTS if v in t.index]].rename(index=LABEL, columns=BLABEL)
        t["sum = value of full set"] = t.sum(1)
        table(t, F, f"block_shares_{s}", f"Each block's added value averaged over all 24 orders (Shapley value; drop in Brier, higher is better), mean over the 5 folds, {SAMPLE_LABEL[s]}.", floatfmt=5)
        pf = D["paths"][D["paths"]["sample"] == s].groupby(["variant", "fold", "added"])["change_in_value"].mean()
        pos = (pf > TOL).groupby(["variant", "added"]).sum().unstack("added")[M.PARTS]
        table(model_order(pos.rename(index=LABEL, columns=BLABEL)).astype(int), F, f"block_shares_folds_positive_{s}",
              f"In how many of the 5 folds each block's order-averaged value is above {TOL:g} (i.e. really positive), {SAMPLE_LABEL[s]}.")
        fig, ax = plt.subplots(figsize=(9, 4.2))
        width = 0.13
        for k, v in enumerate(MODELS6):
            g = sh[(sh["sample"] == s) & (sh["variant"] == v)].set_index("block").loc[M.PARTS]
            x = np.arange(4) + (k - 2.5) * width
            ax.bar(x, g["mean"], width * 0.9, color=MCOLOR[v], label=LABEL[v])
            ax.vlines(x, g["min"], g["max"], color=INK2, lw=0.8)
        ax.axhline(0, color=GRAY, lw=1)
        ax.set_xticks(range(4), [BLABEL[p] for p in M.PARTS])
        ax.set_ylabel("drop in Brier (higher is better)")
        ax.set_title(f"Each block's added value, averaged over all 24 orders; line = range over folds\n{SAMPLE_LABEL[s]}")
        ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1.02, 1))
        figure(fig, F, f"block_shares_{s}", f"Order-averaged (Shapley) value of each block per model, {SAMPLE_LABEL[s]}.", headline=True)

        # value by position
        pa = D["paths"][D["paths"]["sample"] == s]
        vp = pa.groupby(["variant", "added", "position"])["change_in_value"].mean().unstack("position")
        table(model_order(vp.rename(index=LABEL, level=0).rename(index=BLABEL, level=1), level=0), F, f"value_by_position_{s}",
              f"Mean added value of each block when added 1st, 2nd, 3rd or 4th (over orders and folds), {SAMPLE_LABEL[s]}.", floatfmt=5)
        fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharex=True, sharey=True)
        for ax, v in zip(axes.flat, MODELS6):
            for p in M.PARTS:
                y = vp.loc[(v, p)]
                ax.plot(y.index, y.values, marker="o", color=BCOLOR[p], lw=2, ms=6, mec="white", label=BLABEL[p])
            ax.axhline(0, color=GRAY, lw=1)
            ax.set_title(LABEL[v])
            ax.set_xticks([1, 2, 3, 4], ["1st", "2nd", "3rd", "4th"])
        axes[0, 0].legend(frameon=False, fontsize=8)
        for ax in axes[:, 0]: ax.set_ylabel("added value (drop in Brier)")
        fig.suptitle(f"Added value of each block by when it enters, {SAMPLE_LABEL[s]}", x=0.01, ha="left")
        fig.tight_layout()
        figure(fig, F, f"value_by_position_{s}", f"Does a block help only when added first? Added value by position, per model, {SAMPLE_LABEL[s]}.")

        # 24 order paths (pooled Brier along each order)
        pr = D["pooled"][D["pooled"]["sample"] == s].set_index(["variant", "block"])["brier"]
        base = D["base"][s]
        fig, axes = plt.subplots(2, 3, figsize=(12, 6.5), sharey=True)
        rows = []
        for ax, v in zip(axes.flat, MODELS6):
            for path in M.order_paths():
                ys = [base] + [pr[(v, b)] for b in path]
                first = path[0]
                ax.plot(range(5), ys, color=BCOLOR[first], lw=1.1, alpha=0.75)
                order = ">".join([path[0]] + [(set(M.block_parts(b)) - set(M.block_parts(a))).pop() for a, b in zip(path[:-1], path[1:])])
                rows.append({"variant": LABEL[v], "order": order, **{f"after {i + 1}": y for i, y in enumerate(ys[1:])}})
            ax.set_title(LABEL[v])
            ax.set_xticks(range(5), ["none", "1 block", "2", "3", "all 4"])
        for p in M.PARTS:
            axes[0, 0].plot([], [], color=BCOLOR[p], label=f"{BLABEL[p]} first")
        axes[0, 0].legend(frameon=False, fontsize=7.5)
        fig.supylabel(f"pooled Brier (start = base rate {base:.4f})", fontsize=9)
        fig.suptitle(f"All 24 orders of adding the four blocks, colored by the first block, {SAMPLE_LABEL[s]}", x=0.01, ha="left")
        fig.tight_layout()
        figure(fig, F, f"all_orders_overview_{s}", f"Overview: all 24 orders overlaid, one panel per model ({F}/orders_{s}/ has one figure per order), {SAMPLE_LABEL[s]}.")
        table(pd.DataFrame(rows).set_index(["variant", "order"]), F, f"order_paths_{s}",
              f"Pooled Brier after each step of each of the 24 orders, per model, {SAMPLE_LABEL[s]}.")

        # lattice: gain from adding block j to each set S lacking it
        for v in ["elastic_net", "random_forest", "boosting", "lasso_cv_min"]:
            sets = [""] + M.BLOCKS
            lat = pd.DataFrame(index=[b if b else "(none)" for b in sets if b != M.FULL], columns=[BLABEL[p] for p in M.PARTS], dtype=float)
            for S in sets:
                if S == M.FULL:
                    continue
                for p in M.PARTS:
                    if S and p in M.block_parts(S):
                        continue
                    T = "+".join(q for q in M.PARTS if q in (M.block_parts(S) if S else []) + [p])
                    before = base if not S else pr[(v, S)]
                    lat.loc[S if S else "(none)", BLABEL[p]] = before - pr[(v, T)]
            table(lat, F, f"lattice_{v}_{s}", f"{LABEL[v]}: drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, {SAMPLE_LABEL[s]}.", floatfmt=5)
            if v in ("elastic_net", "random_forest"):
                fig, ax = plt.subplots(figsize=(6.5, 6))
                im = heatmap(ax, lat, DIV, fmt="{:+.4f}", center=0.0, fontsize=7)
                ax.set_title(f"{LABEL[v]}: gain from adding a block to each set\nblue = helps, red = hurts; {SAMPLE_LABEL[s]}")
                fig.colorbar(im, ax=ax, shrink=0.7, label="drop in Brier")
                figure(fig, F, f"lattice_{v}_{s}", f"{LABEL[v]}: the gain from adding each block to every set that lacks it, {SAMPLE_LABEL[s]}.")

    # direct questions
    fs = D["folds"]
    rows = []
    for (s, v), g in fs[fs["variant"].isin(ALL_VARIANTS)].groupby(["sample", "variant"]):
        w = g.pivot_table(index="fold", columns="block", values="brier")
        b = fs[(fs["sample"] == s) & (fs["variant"] == "base_rate")].set_index("fold")["brier"]
        for name, d in [("network only (O+L+N) vs base rate", b - w["O+L+N"]), ("own position only (O) vs base rate", b - w["O"]),
                        ("leader ties only (L) vs base rate", b - w["L"]), ("neighborhood only (N) vs base rate", b - w["N"]),
                        ("C vs base rate", b - w["C"]), ("C+O vs C", w["C"] - w["C+O"]), ("C+L vs C", w["C"] - w["C+L"]),
                        ("C+N vs C", w["C"] - w["C+N"]), ("C+O+L+N vs C", w["C"] - w[M.FULL])]:
            rows.append({"sample": s, "model": LABEL[v], "comparison": name, "mean gain": d.mean(), "min": d.min(), "max": d.max(),
                         "folds improved": f"{(d > TOL).sum()}/5"})
    t = pd.DataFrame(rows)
    for s in SAMPLES:
        table(model_order(t[t["sample"] == s].drop(columns="sample").set_index(["comparison", "model"]), level=1), F, f"direct_questions_{s}",
              f"Direct comparisons, fold by fold (gain = drop in Brier; positive = the first set is better; a fold counts as improved only if the gain exceeds {TOL:g}), {SAMPLE_LABEL[s]}.", floatfmt=5)


# ---------------------------------------------------------------- 03 selection
def section_selection(D):
    F = "03_selection"
    info = D["info"][D["info"]["n_selected"].notna()].copy()
    meta = D["meta"].set_index("feature")
    for s in SAMPLES:
        n = info[info["sample"] == s].pivot_table(index="variant", columns="block", values="n_selected")[M.BLOCKS]
        n = n.loc[[v for v in ALL_VARIANTS if v in n.index]].rename(index=LABEL)
        table(n, F, f"n_selected_{s}", f"Mean number of features kept (over the 5 folds) by each penalized model in each set, {SAMPLE_LABEL[s]}.", floatfmt=1)
        tot = pd.Series({b: len(M.block_features(b)) for b in M.BLOCKS})
        fig, ax = plt.subplots(figsize=(11, 3.4))
        im = heatmap(ax, n, SEQ, fmt="{:.1f}", fontsize=6.5)
        ax.set_xticks(range(len(M.BLOCKS)), [f"{b} ({tot[b]})" for b in M.BLOCKS], rotation=45, ha="right", fontsize=7)
        ax.set_title(f"Features kept by each penalized model (mean over folds; features available in brackets), {SAMPLE_LABEL[s]}")
        fig.colorbar(im, ax=ax, shrink=0.8)
        figure(fig, F, f"n_selected_{s}", f"How many features each penalized model keeps in each set, {SAMPLE_LABEL[s]}.")
        full = info[(info["sample"] == s) & (info["block"] == M.FULL)].copy()
        full["selected"] = full["selected"].map(json.loads)
        ex = full.explode("selected").dropna(subset=["selected"])
        freq = ex.groupby(["selected", "variant"]).size().unstack("variant").fillna(0) / 5
        freq = freq[[v for v in ALL_VARIANTS if v in freq.columns]]
        freq = freq.join(meta[["block", "channel", "measure"]])
        freq = freq.sort_values(["elastic_net", "lasso_cv_min"], ascending=False)
        table(freq.rename(columns=LABEL), F, f"selection_frequency_full_{s}", f"Share of the 5 folds in which each feature was kept, full set, {SAMPLE_LABEL[s]}. Features never kept by any model are omitted.", floatfmt=2)
        top = freq.head(30)
        fig, ax = plt.subplots(figsize=(8, 11))
        y = np.arange(len(top))
        for k, v in enumerate(["elastic_net", "lasso_cv_min", "relaxed_lasso", "plugin_lasso"]):
            ax.barh(y + (k - 1.5) * 0.2, top[v], 0.19, color=MCOLOR[v], label=LABEL[v])
        ax.set_yticks(y, [f"{i}  [{BLABEL[b]}]" for i, b in zip(top.index, top["block"])], fontsize=7.5); ax.invert_yaxis()
        ax.set_xlabel("share of the 5 folds in which the feature was kept"); ax.set_xlim(0, 1.05)
        ax.set_title(f"The 30 most often kept features, full set, {SAMPLE_LABEL[s]}")
        ax.legend(frameon=False, fontsize=8, loc="lower right")
        figure(fig, F, f"selection_top30_{s}", f"Most frequently selected features (penalized models), full set, {SAMPLE_LABEL[s]}.", headline=(s == "main"))
        # channel x measure, elastic net
        net = freq[freq["block"].isin(["O", "L"])]
        allnet = D["meta"][D["meta"]["block"].isin(["O", "L"])].set_index("feature")
        grid = allnet.assign(share=net["elastic_net"].reindex(allnet.index).fillna(0)).pivot_table(index="measure", columns="channel", values="share")
        fig, ax = plt.subplots(figsize=(10, 6))
        im = heatmap(ax, grid, SEQ, fmt="{:.1f}", vmin=0, vmax=1, fontsize=7)
        ax.set_title(f"Elastic net: share of folds each channel × measure was kept, full set, {SAMPLE_LABEL[s]}")
        fig.colorbar(im, ax=ax, shrink=0.7)
        figure(fig, F, f"selection_channel_measure_{s}", f"Which channel and which network measure the elastic net keeps, {SAMPLE_LABEL[s]}.", headline=(s == "main"))
        table(grid, F, f"selection_channel_measure_{s}", f"Elastic net, share of folds each channel × measure was kept, full set, {SAMPLE_LABEL[s]}.", floatfmt=2)
        by_ch = ex[ex["variant"].isin(["elastic_net", "lasso_cv_min"])].assign(channel=lambda d: d["selected"].map(meta["channel"]), block=lambda d: d["selected"].map(meta["block"]))
        t = by_ch.groupby(["variant", "block", "channel"]).size().div(5).unstack("variant").fillna(0).rename(columns=LABEL)
        table(t, F, f"selected_per_fold_by_channel_{s}", f"Mean number of features kept per fold, by block and channel, full set, {SAMPLE_LABEL[s]}.", floatfmt=2)
    # stability across sets: elastic net, main
    for s in SAMPLES:
        e = info[(info["sample"] == s) & (info["variant"] == "elastic_net")].copy()
        e["selected"] = e["selected"].map(json.loads)
        rows = {}
        for f in D["meta"]["feature"]:
            sets = [b for b in M.BLOCKS if f in set(M.block_features(b))]
            g = e[e["block"].isin(sets)]
            rows[f] = {"sets containing it": len(sets), "share of (set, fold) runs where kept": np.mean([f in sel for sel in g["selected"]])}
        st = pd.DataFrame(rows).T.join(D["meta"].set_index("feature")[["block", "channel"]])
        st = st[st["share of (set, fold) runs where kept"] > 0].sort_values("share of (set, fold) runs where kept", ascending=False)
        table(st, F, f"selection_across_sets_elastic_net_{s}", f"Elastic net: how consistently each feature is kept across every set that contains it (and every fold), {SAMPLE_LABEL[s]}.", floatfmt=2)


# ---------------------------------------------------------------- 04 coefficients
def section_coefficients(D):
    F = "04_coefficients"
    c = D["coef"]
    if c is None:
        return
    meta = D["meta"].set_index("feature")
    for s in SAMPLES:
        for v in ["elastic_net", "lasso_cv_min", "relaxed_lasso"]:
            g = c[(c["sample"] == s) & (c["variant"] == v)].pivot_table(index="feature", columns="fold", values="coef").fillna(0)
            t = pd.DataFrame({"mean": g.mean(1), "min": g.min(1), "max": g.max(1), "folds non-zero": (g != 0).sum(1),
                              "folds positive": (g > 0).sum(1), "folds negative": (g < 0).sum(1)})
            t["sign consistent"] = ((t["folds positive"] == 0) | (t["folds negative"] == 0)) & (t["folds non-zero"] > 0)
            t = t[t["folds non-zero"] > 0].join(meta[["block", "channel", "measure"]]).sort_values("mean", key=np.abs, ascending=False)
            table(t, F, f"coefficients_{v}_{s}", f"{LABEL[v]}: standardized coefficients (per 1 SD of the feature, log-odds scale) across the 5 fold refits, full set, {SAMPLE_LABEL[s]}. Descriptive: correlated features split the weight.", floatfmt=4)
            if v != "elastic_net":
                continue
            top = t.head(30)
            fig, ax = plt.subplots(figsize=(8, 8.5))
            y = np.arange(len(top))
            ax.hlines(y, top["min"], top["max"], color=GRAY, lw=1.5)
            ax.scatter(top["mean"], y, c=[BCOLOR[b] for b in top["block"]], s=40, edgecolor="white", zorder=3)
            ax.axvline(0, color=GRAY, lw=1)
            ax.set_yticks(y, top.index, fontsize=7.5); ax.invert_yaxis()
            for p in M.PARTS:
                ax.scatter([], [], color=BCOLOR[p], label=BLABEL[p])
            ax.legend(frameon=False, fontsize=8, loc="lower right")
            ax.set_xlabel("standardized coefficient (log-odds per SD); dot = mean, line = range over folds")
            ax.set_title(f"Elastic net: the 30 largest coefficients, full set, {SAMPLE_LABEL[s]}")
            figure(fig, F, f"coefficients_top30_elastic_net_{s}", f"Direction and size of the elastic net's largest coefficients, with fold-to-fold range, {SAMPLE_LABEL[s]}.", headline=(s == "main"))
            by = t.groupby(["block", "channel"])["mean"].agg(**{"sum of |mean coefficient|": lambda x: np.abs(x).sum(),
                                                                "features kept": "size", "sum of signed mean coefficients": "sum"})
            table(by, F, f"coefficients_by_channel_elastic_net_{s}", f"Elastic net, by block and channel: sum of |mean coefficient| (size), number of features kept, and the sum of signed mean coefficients (net direction; positive = higher predicted take-up), {SAMPLE_LABEL[s]}.", floatfmt=4)


# ---------------------------------------------------------------- 05 importance
def section_importance(D):
    F = "05_importance"
    perm = D["perm"]
    if perm is not None:
        for kind in ["block", "channel", "measure"]:
            for s in SAMPLES:
                g = perm[(perm["sample"] == s) & (perm["kind"] == kind)]
                t = g.groupby(["group", "model"])["rise"].mean().unstack("model")
                t = t[[m for m in ["elastic_net", "lasso_cv_min", "random_forest", "boosting"] if m in t.columns]]
                t = t.loc[t.mean(1).sort_values(ascending=False).index].rename(columns=LABEL)
                if kind == "block":
                    t = t.rename(index=BLABEL)
                table(t, F, f"permutation_{kind}_{s}", f"Permutation importance by {kind}: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), {SAMPLE_LABEL[s]}.", floatfmt=5)
                fig, ax = plt.subplots(figsize=(8, 0.35 * len(t) + 1.5))
                y = np.arange(len(t))
                cols = list(t.columns)
                for k, m in enumerate(cols):
                    key = [kk for kk, vv in LABEL.items() if vv == m][0]
                    ax.barh(y + (k - (len(cols) - 1) / 2) * 0.2, t[m], 0.19, color=MCOLOR[key], label=m)
                ax.axvline(0, color=GRAY, lw=1)
                ax.set_yticks(y, t.index, fontsize=8); ax.invert_yaxis()
                ax.set_xlabel("rise in Brier when shuffled (higher = relied on more)")
                ax.set_title(f"Permutation importance by {kind}, full set, {SAMPLE_LABEL[s]}")
                ax.legend(frameon=False, fontsize=8, loc="lower right")
                figure(fig, F, f"permutation_{kind}_{s}", f"Which {kind}s the fitted models rely on (shuffle test on held-out villages), {SAMPLE_LABEL[s]}.", headline=(kind == "channel" and s == "main"))
    sh = D["shap"]
    if sh is not None:
        meta = D["meta"].set_index("feature")
        feats = list(meta.index)
        for s in SAMPLES:
            g = sh[sh["sample"] == s]
            absmean = g[feats].abs().mean().sort_values(ascending=False)
            t = pd.DataFrame({"mean |SHAP|": absmean, "mean SHAP": g[feats].mean()}).join(meta[["block", "channel", "measure"]]).sort_values("mean |SHAP|", ascending=False)
            t.index.name = "feature"
            CAUTION = " Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise."
            table(t, F, f"shap_by_feature_boosting_{s}", f"Boosting: mean absolute SHAP value (log-odds) per feature on held-out households, {SAMPLE_LABEL[s]}." + CAUTION, floatfmt=5)
            for by in ["block", "channel"]:
                agg = pd.DataFrame({k: g[list(v.index)].sum(1).abs().mean() for k, v in meta.groupby(by)}, index=["mean |sum of SHAP|"]).T.sort_values("mean |sum of SHAP|", ascending=False)
                if by == "block":
                    agg = agg.rename(index=BLABEL)
                else:
                    agg = agg.drop(index="(not a channel)")
                agg.index.name = by
                table(agg, F, f"shap_by_{by}_boosting_{s}", f"Boosting: mean over households of |sum of SHAP values| within each {by}" + (" (channels only; covariates and neighborhood are not channels)" if by == "channel" else "") + f", {SAMPLE_LABEL[s]}." + CAUTION, floatfmt=5)
            fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
            for ax, by in zip(axes, ["block", "channel"]):
                agg = pd.Series({k: g[list(v.index)].sum(1).abs().mean() for k, v in meta.groupby(by) if k != "(not a channel)"}).sort_values()
                colors = [BCOLOR.get(k, SERIES[0]) for k in agg.index] if by == "block" else SERIES[0]
                ax.barh([BLABEL.get(k, k) for k in agg.index], agg.values, color=colors)
                ax.set_xlabel("mean over households of |sum of SHAP in the group| (log-odds)")
                ax.set_title(f"Boosting SHAP by {by}")
            fig.suptitle(f"How much each block and channel moves the boosting predictions (full-set model, which overfits the network features), {SAMPLE_LABEL[s]}", x=0.01, ha="left")
            fig.tight_layout()
            figure(fig, F, f"shap_blocks_channels_{s}", f"Boosting SHAP summed by block and by channel, {SAMPLE_LABEL[s]}.")
            # beeswarm-style summary of the top 15 features
            top = list(absmean.index[:15])
            X = D["samples"][s].set_index("hhid").loc[g["hhid"], top]
            fig, ax = plt.subplots(figsize=(8, 6.5))
            rng = np.random.default_rng(0)
            for i, f in enumerate(top):
                x = X[f].to_numpy(float)
                q = pd.Series(x).rank(pct=True).to_numpy()
                ax.scatter(g[f], i + rng.uniform(-0.3, 0.3, len(g)), c=q, cmap=SEQ, s=5, alpha=0.6, lw=0)
            ax.axvline(0, color=GRAY, lw=1)
            ax.set_yticks(range(len(top)), top, fontsize=7.5); ax.invert_yaxis()
            ax.set_xlabel("SHAP value (log-odds; right = pushes predicted take-up up)")
            ax.set_title(f"Boosting: top 15 features; color = feature value (light low, dark high)\n{SAMPLE_LABEL[s]}")
            figure(fig, F, f"shap_summary_top15_{s}", f"Each dot is a held-out household: how each top feature moves its predicted take-up, {SAMPLE_LABEL[s]}.", headline=(s == "main"))
            # dependence plots for the top 6
            fig, axes = plt.subplots(2, 3, figsize=(11, 6))
            for ax, f in zip(axes.flat, top[:6]):
                ax.scatter(X[f], g[f], s=6, alpha=0.4, color=SERIES[0], lw=0)
                ax.axhline(0, color=GRAY, lw=1)
                ax.set_title(f, fontsize=8.5); ax.set_xlabel("feature value"); ax.set_ylabel("SHAP")
            fig.suptitle(f"Boosting SHAP dependence for the 6 most important features, {SAMPLE_LABEL[s]}", x=0.01, ha="left")
            fig.tight_layout()
            figure(fig, F, f"shap_dependence_top6_{s}", f"How the boosting contribution changes with each top feature's value, {SAMPLE_LABEL[s]}.")
    pdp = D["pdp"]
    if pdp is not None:
        for s in SAMPLES:
            g = pdp[pdp["sample"] == s]
            feats = list(dict.fromkeys(g["feature"]))
            m = g.groupby(["model", "feature", "value"])["mean_p"].agg(["mean", "min", "max", "size"]).reset_index()
            assert (m["size"] == M.N_OUTER).all()                      # one shared grid: every value in every fold
            m = m.rename(columns={"mean": "mean_p", "min": "lowest fold", "max": "highest fold"}).drop(columns="size")
            table(m.assign(model=m["model"].map(LABEL)).set_index(["feature", "model", "value"]), F, f"partial_dependence_{s}", f"Partial dependence: mean predicted take-up when the feature is set to each value for every held-out household, on one grid shared by all folds; mean and range over the 5 fold models, {SAMPLE_LABEL[s]}.", floatfmt=4)
            fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharey=True)
            for ax, f in zip(axes.flat, feats):
                for mdl in ["random_forest", "boosting"]:
                    h = m[(m["model"] == mdl) & (m["feature"] == f)]
                    ax.fill_between(h["value"], h["lowest fold"], h["highest fold"], color=MCOLOR[mdl], alpha=0.15, lw=0)
                    ax.plot(h["value"], h["mean_p"], color=MCOLOR[mdl], lw=2, marker="o", ms=4, label=LABEL[mdl])
                ax.axhline(D["samples"][s]["MF"].mean(), color=GRAY, lw=1, ls="--")
                ax.set_title(f, fontsize=8.5); ax.set_xlabel("feature value")
            for ax in axes[:, 0]: ax.set_ylabel("mean predicted take-up")
            axes[0, 0].legend(frameon=False, fontsize=8)
            fig.suptitle(f"Partial dependence (mean over the 5 fold models; band = range across folds; dashed = sample take-up), {SAMPLE_LABEL[s]}", x=0.01, ha="left")
            fig.tight_layout()
            figure(fig, F, f"partial_dependence_{s}", f"Shape of the forest and boosting relationship for the top features, {SAMPLE_LABEL[s]}.")


# ---------------------------------------------------------------- 06 tuning
def section_tuning(D):
    F = "06_tuning"
    info = D["info"]
    specs = {"random_forest": ["mtry", "min_leaf"], "boosting": ["num_leaves", "n_trees"],
             "elastic_net": ["alpha", "lam", "lam_index"], "lasso_cv_min": ["lam", "lam_index"],
             "lasso_cv_1se": ["lam", "lam_index"], "relaxed_lasso": ["lam", "lam_index", "gamma"], "plugin_lasso": ["lam"]}
    edges = {"mtry": None, "min_leaf": (1, 20), "num_leaves": (4, 32), "alpha": (0.1, 1.0), "lam_index": (0, 29), "gamma": (0.0, 1.0)}
    flag_rows = []
    for v, params in specs.items():
        g = info[info["variant"] == v]
        if g.empty:
            continue
        for s in SAMPLES:
            gs = g[g["sample"] == s]
            fmt = lambda a: (str(int(a)) if float(a).is_integer() else f"{a:.4g}") if pd.notna(a) else ""
            t = gs.sort_values("fold").groupby("block")[params].agg(lambda x: ", ".join(fmt(a) for a in x)).reindex(M.BLOCKS)
            t.index.name = "feature set"
            table(t, F, f"tuning_{v}_{s}", f"{LABEL[v]}: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), {SAMPLE_LABEL[s]}.", floatfmt=4)
            for prm in params:
                if prm == "mtry":
                    p = gs["block"].map(lambda b: len(M.block_features(b)))
                    at_edge = (gs["mtry"] == np.minimum(60, p)) | (gs["mtry"] == np.minimum(5, p))
                elif prm in edges and edges[prm]:
                    at_edge = gs[prm].isin(edges[prm])
                else:
                    continue
                flag_rows.append({"model": LABEL[v], "sample": s, "setting": prm, "runs": len(gs), "at a grid edge": int(at_edge.sum()),
                                  "share": at_edge.mean()})
    table(pd.DataFrame(flag_rows).set_index(["model", "sample", "setting"]), F, "grid_edge_flags",
          "How often a tuned setting sits at the edge of its grid (a sign the grid may be too narrow). For λ, index 0 = largest λ (nothing kept), 29 = smallest.", floatfmt=2)


# ---------------------------------------------------------------- 07 predictions
def section_predictions(D):
    F = "07_predictions"
    P = D["preds"]
    for s in SAMPLES:
        pp = P[(P["sample"] == s) & (P["block"] == M.FULL)]
        fig, axes = plt.subplots(2, 3, figsize=(10, 6.5), sharex=True, sharey=True)
        cal_rows = []
        for ax, v in zip(axes.flat, MODELS6):
            g = pp[pp["variant"] == v]
            cb = M.calibration_bins(g["MF"], g["p"])
            cal_rows.append(cb.assign(model=LABEL[v]))
            ax.plot([0, 0.6], [0, 0.6], color=GRAY, lw=1, ls="--")
            ax.plot(cb["mean_pred"], cb["obs_rate"], color=MCOLOR[v], lw=2, marker="o", ms=6, mec="white", mew=1.5)
            ax.set_title(LABEL[v])
        for ax in axes[-1]: ax.set_xlabel("mean predicted (decile)")
        for ax in axes[:, 0]: ax.set_ylabel("observed take-up")
        axes[0, 0].set_xlim(0, 0.4); axes[0, 0].set_ylim(0, 0.4)
        fig.suptitle(f"Calibration by decile of the prediction, full set, {SAMPLE_LABEL[s]}", x=0.01, ha="left")
        fig.tight_layout()
        figure(fig, F, f"calibration_{s}", f"Are predicted probabilities right on average? Deciles of the prediction, full set, {SAMPLE_LABEL[s]}.")
        table(pd.concat(cal_rows).set_index(["model", "bin"]), F, f"calibration_{s}", f"Calibration table: mean predicted vs observed take-up by decile, full set, {SAMPLE_LABEL[s]}.")
        # distributions by outcome
        fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharex=True)
        for ax, v in zip(axes.flat, MODELS6):
            g = pp[pp["variant"] == v]
            bins = np.linspace(0, 0.6, 40)
            ax.hist(g.loc[g["MF"] == 0, "p"], bins, color=SERIES[7], alpha=0.55, density=True, label="did not take up")
            ax.hist(g.loc[g["MF"] == 1, "p"], bins, color=SERIES[0], alpha=0.55, density=True, label="took up")
            ax.set_title(LABEL[v]); ax.grid(False); ax.set_xlim(0, 0.6)
        axes[0, 0].legend(frameon=False, fontsize=8)
        for ax in axes[-1]: ax.set_xlabel("predicted probability")
        fig.suptitle(f"Predicted probabilities for takers and non-takers, full set, {SAMPLE_LABEL[s]}", x=0.01, ha="left")
        fig.tight_layout()
        figure(fig, F, f"prediction_distributions_{s}", f"How well the predictions separate takers from non-takers, full set, {SAMPLE_LABEL[s]}.")
        # strip plot, elastic net
        g = pp[pp["variant"] == "elastic_net"]
        fig, ax = plt.subplots(figsize=(10, 2.6))
        rng = np.random.default_rng(1)
        for yv, color, lab in [(0, SERIES[7], "did not take up"), (1, SERIES[0], "took up")]:
            h = g[g["MF"] == yv]
            ax.scatter(h["p"], yv + rng.uniform(-0.25, 0.25, len(h)), s=5, color=color, alpha=0.5, lw=0, label=lab)
        ax.set_yticks([0, 1], ["did not take up", "took up"]); ax.set_xlim(0, 1)
        ax.set_xlabel("elastic-net predicted probability (held out)")
        ax.set_title(f"Every held-out household on a 0-1 line, elastic net, full set, {SAMPLE_LABEL[s]}")
        figure(fig, F, f"strip_elastic_net_{s}", f"Each dot a household: elastic-net prediction, split by actual take-up, {SAMPLE_LABEL[s]}.")
        # lift
        rows = []
        for blk in ["C", M.FULL]:
            for v in MODELS6:
                g = P[(P["sample"] == s) & (P["block"] == blk) & (P["variant"] == v)]
                pv, yv = g["p"].to_numpy(), g["MF"].to_numpy(float)
                for share in [0.1, 0.2, 0.3]:
                    k = int(round(share * len(g)))
                    cut = np.sort(pv)[::-1][k - 1]
                    above, tied = pv > cut, pv == cut
                    # households tied at the cutoff count fractionally, so the result does not depend on row order
                    take = (yv[above].sum() + (k - above.sum()) * yv[tied].mean()) / k
                    rows.append({"set": blk, "model": LABEL[v], "top share": f"{int(share * 100)}%", "take-up in top": take,
                                 "tied at cutoff": int(tied.sum()), "overall take-up": yv.mean(), "lift": take / yv.mean()})
        lift = pd.DataFrame(rows)
        table(lift.set_index(["set", "model", "top share"]), F, f"lift_{s}", f"Take-up among the households with the highest predictions (top 10/20/30%, pooled over held-out folds), {SAMPLE_LABEL[s]}. Lift = top take-up / overall. Households tied at the cutoff are counted fractionally.", floatfmt=3)
        fig, ax = plt.subplots(figsize=(8, 4))
        w = 0.13
        for k, v in enumerate(MODELS6):
            h = lift[(lift["set"] == M.FULL) & (lift["model"] == LABEL[v])]
            ax.bar(np.arange(3) + (k - 2.5) * w, h["take-up in top"], w * 0.9, color=MCOLOR[v], label=LABEL[v])
        ax.axhline(D["samples"][s]["MF"].mean(), color=GRAY, lw=1, ls="--")
        ax.text(1.01, D["samples"][s]["MF"].mean(), " overall take-up", va="center", ha="left", fontsize=8, color=INK2, transform=ax.get_yaxis_transform())
        ax.set_xticks(range(3), ["top 10%", "top 20%", "top 30%"])
        ax.set_ylabel("take-up among those households")
        ax.set_title(f"Take-up among the highest-predicted households, full set, {SAMPLE_LABEL[s]}")
        ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1.12, 1))
        figure(fig, F, f"lift_{s}", f"How much higher take-up is among the top-predicted households, {SAMPLE_LABEL[s]}.", headline=(s == "main"))
        # model agreement
        q = P[(P["sample"] == s) & (P["variant"].isin(MODELS6)) & (P["block"].isin(["C", M.FULL]))]
        q = q.assign(key=q["variant"].map(LABEL) + ", " + q["block"]).pivot_table(index="hhid", columns="key", values="p")
        corr = q.corr(method="spearman")
        table(corr, F, f"model_agreement_{s}", f"Rank (Spearman) correlation of held-out predictions between models and sets (C vs full), {SAMPLE_LABEL[s]}.", floatfmt=3)
        fig, ax = plt.subplots(figsize=(9, 7.5))
        im = heatmap(ax, corr, SEQ, fmt="{:.2f}", vmin=0, vmax=1, fontsize=6.5)
        ax.set_title(f"Do models agree on who is likely to take up? Rank correlation of predictions, {SAMPLE_LABEL[s]}")
        fig.colorbar(im, ax=ax, shrink=0.7)
        figure(fig, F, f"model_agreement_{s}", f"Rank correlation of predictions across models and feature sets, {SAMPLE_LABEL[s]}.")


# ---------------------------------------------------------------- 08 where and for whom
def section_where(D):
    F = "08_where_and_whom"
    P = D["preds"]
    for s in SAMPLES:
        pp = P[(P["sample"] == s) & (P["block"].isin([M.FULL, "C"])) & P["variant"].isin(MODELS6)]
        base = P[(P["sample"] == s) & (P["variant"] == "base_rate")]
        rows = []
        for (blk, v, vil), g in pp.groupby(["block", "variant", "village"]):
            b = base[base["village"] == vil]
            rows.append({"set": blk, "model": LABEL[v], "village": vil, "households": len(g), "actual take-up": g["MF"].mean(),
                         "mean predicted": g["p"].mean(), "Brier": M.brier(g["MF"], g["p"]), "base-rate Brier": M.brier(b["MF"], b["p"]),
                         "within-village AUC": M.auc(g["MF"], g["p"])})
        vt = pd.DataFrame(rows)
        table(vt.set_index(["set", "model", "village"]), F, f"by_village_{s}", f"Scores for each held-out village (each village predicted once, while its fold was held out), {SAMPLE_LABEL[s]}.", floatfmt=4)
        en = vt[(vt["set"] == M.FULL) & (vt["model"] == "Elastic net")].sort_values("actual take-up")
        fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
        ax = axes[0]
        for v in ["elastic_net", "random_forest", "boosting"]:
            h = vt[(vt["set"] == M.FULL) & (vt["model"] == LABEL[v])]
            ax.scatter(h["actual take-up"], h["mean predicted"], s=h["households"] / 3, color=MCOLOR[v], alpha=0.7, edgecolor="white", label=LABEL[v])
        lim = max(vt["actual take-up"].max(), vt["mean predicted"].max()) * 1.05
        ax.plot([0, lim], [0, lim], color=GRAY, ls="--", lw=1)
        ax.axhline(D["samples"][s]["MF"].mean(), color=GRAY, lw=1, ls=":")
        ax.set_xlabel("actual village take-up"); ax.set_ylabel("mean predicted take-up")
        ax.set_title("Predicted vs actual village take-up (dot size = households;\ndashed = perfect, dotted = sample mean)")
        ax.legend(frameon=False, fontsize=8)
        ax = axes[1]
        diff = (en["base-rate Brier"] - en["Brier"]).to_numpy()
        ax.bar(range(len(en)), diff, color=[SERIES[0] if d > 0 else SERIES[7] for d in diff])
        ax.axhline(0, color=GRAY, lw=1)
        ax.set_xticks(range(len(en)), en["village"].astype(int), rotation=90, fontsize=6.5)
        ax.set_xlabel("village (sorted by actual take-up, low to high)"); ax.set_ylabel("base-rate Brier − model Brier")
        ax.set_title("Elastic net vs base rate in each held-out village\n(blue = model better)")
        fig.suptitle(f"Where the models work: village by village, full set, {SAMPLE_LABEL[s]}", x=0.01, ha="left")
        fig.tight_layout()
        figure(fig, F, f"by_village_{s}", f"Village-level calibration and village-by-village gain over the base rate, {SAMPLE_LABEL[s]}.", headline=(s == "main"))
        # within-village AUC summary
        rows = []
        for (blk, v), g in pp.groupby(["block", "variant"]):
            w = vt[(vt["set"] == blk) & (vt["model"] == LABEL[v])].dropna(subset=["within-village AUC"])
            rows.append({"set": blk, "model": LABEL[v], "pooled AUC": M.auc(g["MF"], g["p"]),
                         "mean within-village AUC": w["within-village AUC"].mean(),
                         "household-weighted within-village AUC": np.average(w["within-village AUC"], weights=w["households"]),
                         "villages with AUC > 0.5": f"{(w['within-village AUC'] > 0.5).sum()}/{len(w)}"})
        wa = model_order(pd.DataFrame(rows).set_index(["set", "model"]), level=1)
        table(wa, F, f"within_village_auc_{s}", f"Ranking inside villages: AUC computed separately in each village, against the pooled AUC, {SAMPLE_LABEL[s]}.", floatfmt=3)
        fig, ax = plt.subplots(figsize=(9, 4))
        for k, v in enumerate(MODELS6):
            for j, blk in enumerate(["C", M.FULL]):
                h = vt[(vt["set"] == blk) & (vt["model"] == LABEL[v])].dropna(subset=["within-village AUC"])
                x = k + (j - 0.5) * 0.35
                ax.scatter(np.full(len(h), x) + np.random.default_rng(k).uniform(-0.08, 0.08, len(h)), h["within-village AUC"],
                           s=10, color=MCOLOR[v], alpha=0.5, marker="o" if blk == "C" else "D", lw=0)
                ax.scatter([x], [wa.loc[(blk, LABEL[v]), "mean within-village AUC"]], s=90, color=MCOLOR[v], edgecolor=INK, marker="_", lw=2)
        ax.axhline(0.5, color=GRAY, ls="--", lw=1)
        ax.text(1.01, 0.5, " 0.5 = no ranking", transform=ax.get_yaxis_transform(), va="center", fontsize=8, color=INK2)
        ax.set_xticks(range(len(MODELS6)), [LABEL[v] for v in MODELS6], rotation=30, ha="right")
        ax.set_ylabel("AUC within one village")
        ax.set_title(f"Ranking households inside each village (dots = villages; left = C, right = full set; bar = mean), {SAMPLE_LABEL[s]}")
        figure(fig, F, f"within_village_auc_{s}", f"Within-village AUC for every held-out village, covariates only vs full set, {SAMPLE_LABEL[s]}.")
        # subgroups
        d = D["samples"][s].set_index("hhid")
        caste = d.filter(like="hh_caste_").idxmax(1).str.replace("hh_caste_", "")
        relig = d.filter(like="hh_religion_").idxmax(1).str.replace("hh_religion_", "")
        deg = pd.qcut(d["net_comb_degree"].rank(method="first"), 3, labels=["1 low", "2 middle", "3 high"])
        ld = d[["net_comb_leader_dist_1", "net_comb_leader_dist_2", "net_comb_leader_dist_3plus", "net_comb_leader_dist_none"]].idxmax(1).str.replace("net_comb_leader_dist_", "")
        groups = {"caste": caste, "religion": relig, "degree tercile (any tie)": deg.astype(str), "steps to nearest leader (any tie)": ld}
        if s == "all_nonleaders":
            groups["surveyed"] = d["surveyed"].map({1: "surveyed", 0: "not surveyed"})
        rows = []
        for v in MODELS6:
            g = pp[(pp["block"] == M.FULL) & (pp["variant"] == v)].set_index("hhid")
            b = base.set_index("hhid").loc[g.index]
            for gname, lab in groups.items():
                lab = lab.loc[g.index]
                for level, idx in g.groupby(lab).groups.items():
                    h, hb = g.loc[idx], b.loc[idx]
                    rows.append({"grouping": gname, "group": level, "model": LABEL[v], "households": len(h), "small group (n < 30)": len(h) < 30, "actual take-up": h["MF"].mean(),
                                 "mean predicted": h["p"].mean(), "Brier": M.brier(h["MF"], h["p"]), "base-rate Brier": M.brier(hb["MF"], hb["p"]),
                                 "AUC": M.auc(h["MF"], h["p"])})
        sg = pd.DataFrame(rows)
        table(sg.set_index(["grouping", "group", "model"]), F, f"by_subgroup_{s}", f"Scores and calibration by subgroup, full set, {SAMPLE_LABEL[s]}. Groups are descriptive; small groups are noisy.", floatfmt=4)
        en = sg[sg["model"] == "Elastic net"]
        fig, axes = plt.subplots(1, len(groups), figsize=(3.2 * len(groups), 3.8), sharey=True)
        for ax, gname in zip(np.atleast_1d(axes), groups):
            h = en[(en["grouping"] == gname) & (en["households"] >= 30)]
            x = np.arange(len(h))
            ax.bar(x - 0.2, h["actual take-up"], 0.38, color=SERIES[0], label="actual")
            ax.bar(x + 0.2, h["mean predicted"], 0.38, color=SERIES[1], label="mean predicted")
            ax.set_xticks(x, [f"{g} (n={n})" for g, n in zip(h["group"], h["households"])], fontsize=7, rotation=40, ha="right")
            ax.set_title(gname, fontsize=9)
        np.atleast_1d(axes)[0].set_ylabel("take-up"); np.atleast_1d(axes)[0].legend(frameon=False, fontsize=8)
        fig.suptitle(f"Elastic net, actual vs mean predicted take-up by subgroup (groups under 30 households omitted; see table), full set, {SAMPLE_LABEL[s]}", x=0.01, ha="left")
        fig.tight_layout()
        figure(fig, F, f"by_subgroup_{s}", f"Calibration by caste, religion, degree and leader distance (elastic net), {SAMPLE_LABEL[s]}.")


# ---------------------------------------------------------------- 09 learning curve
def section_learning(D):
    F = "09_learning_curve"
    lc = D["learning_curve"]
    if lc is None:
        return
    lc = lc.assign(gain=lc["base"] - lc["brier"])
    t = lc.groupby(["sample", "block", "frac"]).agg(villages=("villages", "mean"), households=("households", "mean"),
                                                    brier=("brier", "mean"), base=("base", "mean"), **{"gain over base": ("gain", "mean"),
                                                    "lowest fold gain": ("gain", "min"), "highest fold gain": ("gain", "max")})
    t[["villages", "households"]] = t[["villages", "households"]].round(1)
    table(t, F, "learning_curve", "Elastic net trained on 25/50/75/100% of each outer fold's training villages (re-tuned each time; one random draw of villages per share), scored on the same held-out folds; mean and range over the 5 folds.", floatfmt=5)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for ax, s in zip(axes, SAMPLES):
        for k, blk in enumerate(["C", M.FULL]):
            h = t.loc[(s, blk)]
            ax.fill_between(h["households"], h["lowest fold gain"], h["highest fold gain"], color=SERIES[k], alpha=0.12, lw=0)
            ax.plot(h["households"], h["gain over base"], marker="o", color=SERIES[k], lw=2, label=f"{blk} (band = range over folds)")
        ax.axhline(0, color=GRAY, lw=1, ls="--")
        ax.set_xlabel("training households (mean over folds)"); ax.set_ylabel("base-rate Brier − model Brier")
        ax.set_title(f"Elastic net learning curve, {SAMPLE_LABEL[s]}")
        ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    figure(fig, F, "learning_curve", "Would more villages help? Gain over the base rate as the training set grows.", headline=True)


# ---------------------------------------------------------------- 10 sample
def section_sample(D):
    F = "10_sample"
    meta = D["meta"]
    chans = [c for c in meta["channel"].unique() if c != "(not a channel)"]
    for s in SAMPLES:
        d = D["samples"][s]
        rows = []
        for ch in ["comb"] + chans:
            pre = f"net_{ch}_leader_dist_"
            rows.append({"channel": "combined (any tie)" if ch == "comb" else ch, **{b: d[pre + b].mean() for b in ["1", "2", "3plus", "none"]}})
        lb = pd.DataFrame(rows).set_index("channel").sort_values("1", ascending=False)
        table(lb, F, f"leader_steps_by_channel_{s}", f"Share of households 1, 2, 3+ steps from the nearest leader, or with no path, by channel, {SAMPLE_LABEL[s]}.", floatfmt=3)
        fig, ax = plt.subplots(figsize=(9, 5))
        left = np.zeros(len(lb))
        for k, (b, lab) in enumerate([("1", "1 step"), ("2", "2 steps"), ("3plus", "3+ steps"), ("none", "no path")]):
            ax.barh(lb.index, lb[b], left=left, color=SEQ(0.85 - 0.25 * k) if b != "none" else "#d0cfca", label=lab, edgecolor="white", lw=1)
            left += lb[b].to_numpy()
        ax.invert_yaxis(); ax.set_xlim(0, 1); ax.set_xlabel("share of households")
        ax.set_title(f"Steps to the nearest leader, by type of tie, {SAMPLE_LABEL[s]}")
        ax.legend(frameon=False, fontsize=8, ncol=4, loc="lower center", bbox_to_anchor=(0.5, -0.22))
        figure(fig, F, f"leader_steps_by_channel_{s}", f"How close households are to a leader through each type of tie (the combined row shows the near-universal access), {SAMPLE_LABEL[s]}.", headline=(s == "main"))
        deg = pd.DataFrame({ch: d[f"net_{ch}_degree"].describe()[["mean", "50%", "max"]] for ch in ["comb"] + chans}).T
        deg["share with no tie"] = [(d[f"net_{ch}_degree"] == 0).mean() for ch in ["comb"] + chans]
        table(deg.rename(index={"comb": "combined (any tie)"}), F, f"degree_by_channel_{s}", f"Number of ties (degree) by channel, {SAMPLE_LABEL[s]}.", floatfmt=3)
        fig, ax = plt.subplots(figsize=(8, 4.5))
        dd = deg.drop(index="comb").sort_values("mean")
        ax.barh(dd.index, dd["mean"], color=SERIES[0])
        ax.set_xlabel("mean number of ties"); ax.set_title(f"Mean degree by type of tie, {SAMPLE_LABEL[s]} (any tie: {deg.loc['comb', 'mean']:.1f})")
        figure(fig, F, f"degree_by_channel_{s}", f"How many ties households have of each type, {SAMPLE_LABEL[s]}.")
        vt = d.groupby("village")["MF"].agg(["mean", "size"]).sort_values("mean")
        table(vt.rename(columns={"mean": "take-up", "size": "households"}), F, f"takeup_by_village_{s}", f"Take-up and size of each village, {SAMPLE_LABEL[s]}.", floatfmt=3)
        fig, ax = plt.subplots(figsize=(11, 3.6))
        ax.bar(range(len(vt)), vt["mean"], color=SERIES[0])
        ax.axhline(d["MF"].mean(), color=GRAY, ls="--", lw=1)
        ax.set_xticks(range(len(vt)), vt.index, rotation=90, fontsize=6.5)
        ax.set_ylabel("take-up"); ax.set_xlabel("village")
        ax.set_title(f"Take-up by village (dashed = sample mean {d['MF'].mean():.3f}), {SAMPLE_LABEL[s]}")
        figure(fig, F, f"takeup_by_village_{s}", f"How much take-up varies between villages, {SAMPLE_LABEL[s]}.")
        cols = M.block_features(M.FULL)
        mode_share = pd.Series({c: (d[c] == d[c].mode()[0]).mean() for c in cols})
        rare = pd.DataFrame({"households not at the most common value": ((1 - mode_share) * len(d)).round().astype(int),
                             "distinct values": d[cols].nunique()}).join(meta.set_index("feature")[["block", "channel"]])
        rare = rare[rare["households not at the most common value"] < 50].sort_values("households not at the most common value")
        table(rare, F, f"constant_and_rare_columns_{s}", f"Features that are constant or nearly so (fewer than 50 households away from the most common value), {SAMPLE_LABEL[s]}.")
    counts = pd.DataFrame({"features": {BLABEL[p]: len(M.block_features(p)) for p in M.PARTS}})
    counts.loc["full set"] = len(M.block_features(M.FULL))
    table(counts, F, "feature_counts", "Number of features in each block and the full set (combined layer left out of own position and leader ties).")
    sets = pd.DataFrame({"features": {b: len(M.block_features(b)) for b in M.BLOCKS}})
    table(sets, F, "feature_counts_by_set", "Number of features in each of the 15 feature sets.")


# ---------------------------------------------------------------- 11 old vs new
def section_old_new(D):
    F = "11_old_vs_new"
    if D["old"] is None:
        return
    rows = []
    for s in SAMPLES:
        o = D["old"][D["old"]["sample"] == s].pivot_table(index="variant", columns="block", values="brier")
        n = D["pooled"][D["pooled"]["sample"] == s].pivot_table(index="variant", columns="block", values="brier")
        for v in ALL_VARIANTS:
            if v in o.index and v in n.index:
                rows.append({"sample": s, "model": LABEL[v], "old B1 (covariates)": o.loc[v, "B1"], "new C (same 32 features)": n.loc[v, "C"],
                             "old B4 (with combined layer, 251)": o.loc[v, "B4"], "new full set (channels only, 235)": n.loc[v, M.FULL]})
    t = pd.DataFrame(rows).set_index(["sample", "model"])
    t["full: new − old"] = t["new full set (channels only, 235)"] - t["old B4 (with combined layer, 251)"]
    table(t, F, "old_vs_new", "The combined-layer run (2026-12-05, nested B1-B4) against the channels-only run (2026-12-07). C and old B1 are the same features and folds, so they should match.", floatfmt=4)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for ax, s in zip(axes, SAMPLES):
        h = t.loc[s]
        y = np.arange(len(h))
        ax.scatter(h["old B4 (with combined layer, 251)"], y, color=SERIES[1], s=40, label="old: all 251 (with combined layer)", zorder=3)
        ax.scatter(h["new full set (channels only, 235)"], y, color=SERIES[0], s=40, label="new: all 235 (channels only)", zorder=3)
        ax.scatter(h["new C (same 32 features)"], y, color=GRAY, marker="|", s=200, label="covariates only (C)", zorder=2)
        ax.set_yticks(y, h.index); ax.invert_yaxis()
        ax.axvline(D["base"][s], color=GRAY, ls="--", lw=1)
        ax.set_xlabel("pooled Brier (dashed = base rate)"); ax.set_title(SAMPLE_LABEL[s])
    fig.legend(*axes[0].get_legend_handles_labels(), frameon=False, fontsize=8, ncol=3, loc="lower center", bbox_to_anchor=(0.5, -0.06))
    fig.suptitle("Did dropping the combined layer change the full-set scores?", x=0.01, ha="left")
    fig.tight_layout()
    figure(fig, F, "old_vs_new", "Full-set Brier with and without the combined layer, per model.")




# ---------------------------------------------------------------- one figure per order
def order_label(path):
    """'C>O>L>N' style label and the list of parts in the order they are added."""
    parts = [path[0]] + [(set(M.block_parts(b)) - set(M.block_parts(a))).pop() for a, b in zip(path[:-1], path[1:])]
    return parts


def section_orders(D):
    """One figure per order of adding the blocks: Brier after each step, one line per model."""
    for s in SAMPLES:
        F = f"02_permutations/orders_{s}"
        pr = D["pooled"][D["pooled"]["sample"] == s].set_index(["variant", "block"])["brier"]
        base = D["base"][s]
        vals = [pr[(v, b)] for v in MODELS6 for b in M.BLOCKS] + [base]
        lo, hi = min(vals), max(vals)
        pad = (hi - lo) * 0.08
        rows = []
        for i, path in enumerate(M.order_paths(), start=1):
            parts = order_label(path)
            fig, ax = plt.subplots(figsize=(8, 4.4))
            xs = np.arange(5)
            for v in MODELS6:
                ys = [base] + [pr[(v, b)] for b in path]
                ax.plot(xs, ys, color=MCOLOR[v], lw=2, marker="o", ms=7, mec="white", mew=1.5, label=LABEL[v])
                rows.append({"order": f"{i:02d}: " + " > ".join(parts), "model": LABEL[v], "base rate": base,
                             **{f"step {k + 1}": f"{path[k]}: {y:.4f}" for k, y in enumerate(ys[1:])}})
            ax.axhline(base, color=GRAY, lw=1, ls="--")
            ax.text(4.15, base, "base rate", va="center", fontsize=8, color=INK2)
            ax.set_ylim(lo - pad, hi + pad)
            ax.set_xticks(xs, ["base rate\n(no features)"] + [f"+ {BLABEL[p]}\n({'+'.join(path[k].split('+'))})" for k, p in enumerate(parts)], fontsize=8)
            ax.set_ylabel("held-out Brier (lower is better)")
            ax.set_title(f"Order {i} of 24: " + " → ".join(BLABEL[p] for p in parts) + f"\n{SAMPLE_LABEL[s]}")
            ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1.12, 1))
            figure(fig, F, f"order_{i:02d}_{'-'.join(parts)}", "Brier after each step of adding blocks in the order " + " → ".join(BLABEL[p] for p in parts) + f", every model, {SAMPLE_LABEL[s]}.",
                   headline=(s == "main" and i == 1))
        t = pd.DataFrame(rows)
        table(t.set_index(["order", "model"]), F, f"orders_table_{s}", f"Pooled Brier after each step, for every order and model, {SAMPLE_LABEL[s]}. Each step cell gives the feature set reached at that step and its Brier score.", floatfmt=4)


# ---------------------------------------------------------------- by model
def section_by_model(D):
    """For each main model: the same kinds of figures, for that model only."""
    P, fs, sh = D["preds"], D["folds"], D["shares"]
    meta = D["meta"].set_index("feature")
    for v in MODELS6:
        F = f"by_model/{v}"
        color = MCOLOR[v]
        name = LABEL[v]
        for s in SAMPLES:
            base = D["base"][s]
            pr = D["pooled"][(D["pooled"]["sample"] == s) & (D["pooled"]["variant"] == v)].set_index("block")["brier"]
            fv = fs[(fs["sample"] == s) & (fs["variant"] == v)].pivot_table(index="fold", columns="block", values="brier")
            fb = fs[(fs["sample"] == s) & (fs["variant"] == "base_rate")].set_index("fold")["brier"]
            gain_f = fv.rsub(fb, axis=0)                                    # base − model, per fold
            # --- orders, one figure each: pooled Brier (left) and per-fold gain (right)
            vals = list(pr.values) + [base]
            lo, hi = min(vals), max(vals); pad = (hi - lo) * 0.1
            glo, ghi = min(gain_f.min().min(), 0), max(gain_f.max().max(), 0); gpad = (ghi - glo) * 0.08
            for i, path in enumerate(M.order_paths(), start=1):
                parts = order_label(path)
                fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2))
                xs = np.arange(5)
                labels = ["base\nrate"] + [f"+ {BLABEL[p]}\n({path[k]})" for k, p in enumerate(parts)]
                a1.plot(xs, [base] + [pr[b] for b in path], color=color, lw=2.5, marker="o", ms=8, mec="white", mew=1.5)
                a1.axhline(base, color=GRAY, lw=1, ls="--")
                a1.set_ylim(lo - pad, hi + pad); a1.set_xticks(xs, labels, fontsize=8)
                a1.set_ylabel("held-out Brier, all folds pooled (lower is better)")
                a1.set_title("Pooled Brier (dashed = base rate)")
                for f in gain_f.index:
                    a2.plot(xs, [0] + [gain_f.loc[f, b] for b in path], color=color, lw=1, alpha=0.55, marker="o", ms=4)
                a2.plot(xs, [0] + [gain_f[b].mean() for b in path], color=INK, lw=2, ls="-", label="mean of folds")
                a2.axhline(0, color=GRAY, lw=1, ls="--")
                a2.set_ylim(glo - gpad, ghi + gpad); a2.set_xticks(xs, labels, fontsize=8)
                a2.set_ylabel("gain over the base rate in each fold")
                a2.set_title("Each of the 5 held-out folds (thin lines)")
                a2.legend(frameon=False, fontsize=8)
                fig.suptitle(f"{name}, order {i} of 24: " + " → ".join(BLABEL[p] for p in parts) + f", {SAMPLE_LABEL[s]}", x=0.01, ha="left")
                fig.tight_layout()
                figure(fig, f"{F}/orders_{s}", f"order_{i:02d}_{'-'.join(parts)}", f"{name}: Brier after each step of the order " + " → ".join(BLABEL[p] for p in parts) + f", pooled and fold by fold, {SAMPLE_LABEL[s]}.")
            # --- every feature set
            order = pr.sort_values().index.tolist()
            fig, ax = plt.subplots(figsize=(8, 5.4))
            y = np.arange(len(order))
            ax.scatter(pr[order], y, color=color, s=60, edgecolor="white", zorder=3, label="pooled")
            ax.set_yticks(y, order); ax.invert_yaxis()
            ax.set_xlabel("held-out Brier (lower is better)")
            ref_lines(ax, base, D["oracle"][s], horizontal=False)
            ax.set_title(f"{name}: Brier for every feature set (sorted), {SAMPLE_LABEL[s]}")
            figure(fig, F, f"brier_by_set_{s}", f"{name}: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, {SAMPLE_LABEL[s]}.")
            tb = pd.DataFrame({"pooled Brier": pr, "gain over base": base - pr, "% gain": (base - pr) / base * 100,
                               "folds beating base": (gain_f > TOL).sum(), "lowest fold gain": gain_f.min(), "highest fold gain": gain_f.max()}).loc[M.BLOCKS]
            tb.index.name = "feature set"
            table(tb, F, f"scores_by_set_{s}", f"{name}: pooled Brier, gain over the base rate ({base:.4f}) and fold range for every feature set, {SAMPLE_LABEL[s]}.", floatfmt=4)
            # --- block shares with fold dots
            pf = D["paths"][(D["paths"]["sample"] == s) & (D["paths"]["variant"] == v)].groupby(["fold", "added"])["change_in_value"].mean().unstack("added")[M.PARTS]
            fig, ax = plt.subplots(figsize=(7, 4))
            ax.bar(range(4), pf.mean(), color=[BCOLOR[p] for p in M.PARTS], width=0.6)
            for k, p in enumerate(M.PARTS):
                ax.scatter(np.full(len(pf), k) + np.linspace(-0.15, 0.15, len(pf)), pf[p], color=INK, s=14, zorder=3)
            ax.axhline(0, color=GRAY, lw=1)
            ax.set_xticks(range(4), [BLABEL[p] for p in M.PARTS]); ax.set_ylabel("added value, drop in Brier (higher is better)")
            ax.set_title(f"{name}: each block's value averaged over the 24 orders\nbar = mean, dots = the 5 folds; {SAMPLE_LABEL[s]}")
            figure(fig, F, f"block_shares_{s}", f"{name}: each block's order-averaged added value, with each fold as a dot, {SAMPLE_LABEL[s]}.")
            # --- value by position
            pa = D["paths"][(D["paths"]["sample"] == s) & (D["paths"]["variant"] == v)]
            vp = pa.groupby(["added", "position"])["change_in_value"].mean().unstack("position")
            fig, ax = plt.subplots(figsize=(7, 4))
            for p in M.PARTS:
                ax.plot(vp.columns, vp.loc[p], color=BCOLOR[p], lw=2, marker="o", ms=7, mec="white", label=BLABEL[p])
            ax.axhline(0, color=GRAY, lw=1)
            ax.set_xticks([1, 2, 3, 4], ["added 1st", "2nd", "3rd", "4th"]); ax.set_ylabel("added value (drop in Brier)")
            ax.set_title(f"{name}: a block's value by when it is added, {SAMPLE_LABEL[s]}")
            ax.legend(frameon=False, fontsize=8)
            figure(fig, F, f"value_by_position_{s}", f"{name}: added value of each block when added 1st to 4th, {SAMPLE_LABEL[s]}.")
            # --- lattice
            lat = pd.DataFrame(index=["(none)"] + [b for b in M.BLOCKS if b != M.FULL], columns=[BLABEL[p] for p in M.PARTS], dtype=float)
            for S in [""] + [b for b in M.BLOCKS if b != M.FULL]:
                for p in M.PARTS:
                    if S and p in M.block_parts(S):
                        continue
                    T = "+".join(q for q in M.PARTS if q in (M.block_parts(S) if S else []) + [p])
                    lat.loc[S or "(none)", BLABEL[p]] = (base if not S else pr[S]) - pr[T]
            fig, ax = plt.subplots(figsize=(6.5, 6))
            im = heatmap(ax, lat, DIV, fmt="{:+.4f}", center=0.0, fontsize=7)
            ax.set_title(f"{name}: gain from adding a block to each set\nblue = helps, red = hurts; {SAMPLE_LABEL[s]}")
            fig.colorbar(im, ax=ax, shrink=0.7, label="drop in Brier")
            figure(fig, F, f"lattice_{s}", f"{name}: the gain from adding each block to every set that lacks it, {SAMPLE_LABEL[s]}.")
            # --- predictions on the full set
            g = P[(P["sample"] == s) & (P["block"] == M.FULL) & (P["variant"] == v)]
            gc = P[(P["sample"] == s) & (P["block"] == "C") & (P["variant"] == v)]
            fig, ax = plt.subplots(figsize=(5, 5))
            for gg, mk, lab in [(gc, "o", "C (covariates)"), (g, "D", "C+O+L+N (all 235)")]:
                cb = M.calibration_bins(gg["MF"], gg["p"])
                ax.plot(cb["mean_pred"], cb["obs_rate"], marker=mk, color=color, lw=1.5, ms=6, mec="white", alpha=1 if mk == "D" else 0.55, label=lab)
            ax.plot([0, 0.4], [0, 0.4], color=GRAY, ls="--", lw=1)
            ax.set_xlim(0, 0.4); ax.set_ylim(0, 0.4); ax.set_xlabel("mean predicted (decile)"); ax.set_ylabel("observed take-up")
            ax.set_title(f"{name}: calibration\n{SAMPLE_LABEL[s]}"); ax.legend(frameon=False, fontsize=8)
            figure(fig, F, f"calibration_{s}", f"{name}: calibration by decile of the prediction, C and full set, {SAMPLE_LABEL[s]}.")
            fig, ax = plt.subplots(figsize=(7, 3.8))
            bins = np.linspace(0, 0.6, 40)
            ax.hist(g.loc[g["MF"] == 0, "p"], bins, color=SERIES[7], alpha=0.55, density=True, label="did not take up")
            ax.hist(g.loc[g["MF"] == 1, "p"], bins, color=SERIES[0], alpha=0.55, density=True, label="took up")
            ax.grid(False); ax.set_xlabel("predicted probability"); ax.legend(frameon=False, fontsize=8)
            ax.set_title(f"{name}: predictions for takers and non-takers, full set, {SAMPLE_LABEL[s]}")
            figure(fig, F, f"prediction_distributions_{s}", f"{name}: histograms of predictions by actual take-up, full set, {SAMPLE_LABEL[s]}.")
            fig, ax = plt.subplots(figsize=(10, 2.6))
            rng = np.random.default_rng(1)
            for yv, c, lab in [(0, SERIES[7], "did not take up"), (1, SERIES[0], "took up")]:
                h = g[g["MF"] == yv]
                ax.scatter(h["p"], yv + rng.uniform(-0.25, 0.25, len(h)), s=5, color=c, alpha=0.5, lw=0)
            ax.set_yticks([0, 1], ["did not take up", "took up"]); ax.set_xlim(0, 1); ax.set_xlabel("predicted probability (held out)")
            ax.set_title(f"{name}: every held-out household on a 0-1 line, full set, {SAMPLE_LABEL[s]}")
            figure(fig, F, f"strip_{s}", f"{name}: each household's prediction, split by actual take-up, {SAMPLE_LABEL[s]}.")
            # lift
            rows = []
            for blk, gg in [("C", gc), (M.FULL, g)]:
                pv, yv = gg["p"].to_numpy(), gg["MF"].to_numpy(float)
                for share in [0.1, 0.2, 0.3]:
                    k = int(round(share * len(gg))); cut = np.sort(pv)[::-1][k - 1]
                    above, tied = pv > cut, pv == cut
                    take = (yv[above].sum() + (k - above.sum()) * yv[tied].mean()) / k
                    rows.append({"set": blk, "top share": f"top {int(share * 100)}%", "take-up in top": take, "lift": take / yv.mean()})
            lt = pd.DataFrame(rows)
            fig, ax = plt.subplots(figsize=(6.5, 3.8))
            for j, (blk, alpha) in enumerate([("C", 0.5), (M.FULL, 1.0)]):
                h = lt[lt["set"] == blk]
                ax.bar(np.arange(3) + (j - 0.5) * 0.38, h["take-up in top"], 0.36, color=color, alpha=alpha, label=blk)
            ax.axhline(g["MF"].mean(), color=GRAY, ls="--", lw=1)
            ax.text(1.01, g["MF"].mean(), " overall take-up", transform=ax.get_yaxis_transform(), va="center", fontsize=8, color=INK2)
            ax.set_xticks(range(3), ["top 10%", "top 20%", "top 30%"]); ax.set_ylabel("take-up among them")
            ax.set_title(f"{name}: take-up among the highest-predicted households\n{SAMPLE_LABEL[s]}"); ax.legend(frameon=False, fontsize=8, loc="lower left")
            figure(fig, F, f"lift_{s}", f"{name}: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), {SAMPLE_LABEL[s]}.")
            table(lt.set_index(["set", "top share"]), F, f"lift_{s}", f"{name}: take-up among the highest-predicted households (ties counted fractionally), {SAMPLE_LABEL[s]}.", floatfmt=3)
            # by village + within-village AUC
            b0 = P[(P["sample"] == s) & (P["variant"] == "base_rate")]
            vr = []
            for vil, h in g.groupby("village"):
                hb = b0[b0["village"] == vil]
                vr.append({"village": vil, "households": len(h), "actual": h["MF"].mean(), "predicted": h["p"].mean(),
                           "gain": M.brier(hb["MF"], hb["p"]) - M.brier(h["MF"], h["p"]), "auc": M.auc(h["MF"], h["p"])})
            vr = pd.DataFrame(vr).sort_values("actual")
            fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.3))
            a1.scatter(vr["actual"], vr["predicted"], s=vr["households"] / 3, color=color, alpha=0.75, edgecolor="white")
            lim = max(vr["actual"].max(), vr["predicted"].max()) * 1.05
            a1.plot([0, lim], [0, lim], color=GRAY, ls="--", lw=1); a1.axhline(g["MF"].mean(), color=GRAY, ls=":", lw=1)
            a1.set_xlabel("actual village take-up"); a1.set_ylabel("mean predicted"); a1.set_title("Predicted vs actual village take-up")
            a2.bar(range(len(vr)), vr["gain"], color=[SERIES[0] if x > 0 else SERIES[7] for x in vr["gain"]])
            a2.axhline(0, color=GRAY, lw=1); a2.set_xticks(range(len(vr)), vr["village"].astype(int), rotation=90, fontsize=6.5)
            a2.set_xlabel("village (sorted by actual take-up)"); a2.set_ylabel("base-rate Brier − model Brier"); a2.set_title("Gain over the base rate in each village")
            fig.suptitle(f"{name}, full set, village by village, {SAMPLE_LABEL[s]}", x=0.01, ha="left"); fig.tight_layout()
            figure(fig, F, f"by_village_{s}", f"{name}: village-level calibration and gain over the base rate in each village, {SAMPLE_LABEL[s]}.")
            table(vr.set_index("village"), F, f"by_village_{s}", f"{name}, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, {SAMPLE_LABEL[s]}.", floatfmt=4)
            vc = []
            for vil, h in gc.groupby("village"):
                vc.append(M.auc(h["MF"], h["p"]))
            fig, ax = plt.subplots(figsize=(5, 4))
            for j, (vals_, mk) in enumerate([(pd.Series(vc).dropna(), "o"), (vr["auc"].dropna(), "D")]):
                ax.scatter(np.full(len(vals_), j) + np.random.default_rng(j).uniform(-0.12, 0.12, len(vals_)), vals_, color=color, s=14, alpha=0.6, marker=mk, lw=0)
                ax.plot([j - 0.2, j + 0.2], [vals_.mean()] * 2, color=INK, lw=2)
            ax.axhline(0.5, color=GRAY, ls="--", lw=1); ax.set_xticks([0, 1], ["C (covariates)", "C+O+L+N (all)"])
            ax.set_ylabel("AUC within one village"); ax.set_title(f"{name}: ranking inside each village\n(dots = villages, bar = mean); {SAMPLE_LABEL[s]}", fontsize=9)
            figure(fig, F, f"within_village_auc_{s}", f"{name}: within-village AUC for each held-out village, C vs full set, {SAMPLE_LABEL[s]}.")
            # subgroups
            d = D["samples"][s].set_index("hhid")
            grp = {"caste": d.filter(like="hh_caste_").idxmax(1).str.replace("hh_caste_", ""),
                   "religion": d.filter(like="hh_religion_").idxmax(1).str.replace("hh_religion_", ""),
                   "degree tercile (any tie)": pd.qcut(d["net_comb_degree"].rank(method="first"), 3, labels=["1 low", "2 middle", "3 high"]).astype(str)}
            gh = g.set_index("hhid")
            fig, axes = plt.subplots(1, 3, figsize=(11, 3.8), sharey=True)
            for ax, (gname, lab) in zip(axes, grp.items()):
                t = gh.groupby(lab.loc[gh.index]).agg(n=("MF", "size"), actual=("MF", "mean"), predicted=("p", "mean"))
                t = t[t["n"] >= 30]
                x = np.arange(len(t))
                ax.bar(x - 0.2, t["actual"], 0.38, color=SERIES[0], label="actual")
                ax.bar(x + 0.2, t["predicted"], 0.38, color=color if color != SERIES[0] else SERIES[1], label="mean predicted")
                ax.set_xticks(x, [f"{i} (n={n})" for i, n in zip(t.index, t["n"])], rotation=40, ha="right", fontsize=7)
                ax.set_title(gname, fontsize=9)
            axes[0].set_ylabel("take-up"); axes[0].legend(frameon=False, fontsize=8)
            fig.suptitle(f"{name}: actual vs predicted take-up by subgroup (groups under 30 omitted), full set, {SAMPLE_LABEL[s]}", x=0.01, ha="left"); fig.tight_layout()
            figure(fig, F, f"by_subgroup_{s}", f"{name}: calibration by caste, religion and degree, full set, {SAMPLE_LABEL[s]}.")
            # --- selection and coefficients (penalized models)
            if v in ("lasso_cv_min", "relaxed_lasso", "plugin_post", "elastic_net"):
                inf = D["info"][(D["info"]["sample"] == s) & (D["info"]["variant"] == v) & (D["info"]["block"] == M.FULL)].copy()
                inf["selected"] = inf["selected"].map(json.loads)
                fr = inf.explode("selected").dropna(subset=["selected"]).groupby("selected").size() / 5
                fr = fr.sort_values(ascending=False)
                top = fr.head(30)
                fig, ax = plt.subplots(figsize=(7.5, 0.28 * len(top) + 1.4))
                ax.barh(range(len(top)), top.values, color=[BCOLOR[meta.loc[f, "block"]] for f in top.index])
                ax.set_yticks(range(len(top)), [f"{f}  [{BLABEL[meta.loc[f, 'block']]}]" for f in top.index], fontsize=7.5); ax.invert_yaxis()
                ax.set_xlim(0, 1.05); ax.set_xlabel("share of the 5 folds in which the feature was kept")
                ax.set_title(f"{name}: most often kept features, full set (color = block)\n{SAMPLE_LABEL[s]}")
                figure(fig, F, f"selection_top30_{s}", f"{name}: the most frequently kept features, full set, {SAMPLE_LABEL[s]}.")
                allnet = D["meta"][D["meta"]["block"].isin(["O", "L"])].set_index("feature")
                gridm = allnet.assign(share=fr.reindex(allnet.index).fillna(0)).pivot_table(index="measure", columns="channel", values="share")
                fig, ax = plt.subplots(figsize=(10, 6))
                im = heatmap(ax, gridm, SEQ, fmt="{:.1f}", vmin=0, vmax=1, fontsize=7)
                ax.set_title(f"{name}: share of folds each channel × measure was kept, full set, {SAMPLE_LABEL[s]}"); fig.colorbar(im, ax=ax, shrink=0.7)
                figure(fig, F, f"selection_channel_measure_{s}", f"{name}: which tie type and network measure are kept, {SAMPLE_LABEL[s]}.")
            if D["coef"] is not None and v in ("lasso_cv_min", "relaxed_lasso", "elastic_net"):
                c = D["coef"][(D["coef"]["sample"] == s) & (D["coef"]["variant"] == v)].pivot_table(index="feature", columns="fold", values="coef").fillna(0)
                c = c[(c != 0).any(axis=1)]
                t = pd.DataFrame({"mean": c.mean(1), "min": c.min(1), "max": c.max(1)}).join(meta[["block"]])
                t = t.reindex(t["mean"].abs().sort_values(ascending=False).index).head(30)
                fig, ax = plt.subplots(figsize=(8, 0.28 * len(t) + 1.6))
                yy = np.arange(len(t))
                ax.hlines(yy, t["min"], t["max"], color=GRAY, lw=1.5)
                ax.scatter(t["mean"], yy, c=[BCOLOR[b] for b in t["block"]], s=40, edgecolor="white", zorder=3)
                ax.axvline(0, color=GRAY, lw=1); ax.set_yticks(yy, t.index, fontsize=7.5); ax.invert_yaxis()
                ax.set_xlabel("standardized coefficient (log-odds per SD); dot = mean, line = fold range")
                ax.set_title(f"{name}: the largest coefficients, full set (color = block)\n{SAMPLE_LABEL[s]}")
                figure(fig, F, f"coefficients_top30_{s}", f"{name}: direction and size of the largest coefficients with fold range, {SAMPLE_LABEL[s]}.")
            # --- permutation importance
            if D["perm"] is not None and v in ("lasso_cv_min", "elastic_net", "random_forest", "boosting"):
                fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
                for ax, kind in zip(axes, ["block", "channel"]):
                    q = D["perm"][(D["perm"]["sample"] == s) & (D["perm"]["model"] == v) & (D["perm"]["kind"] == kind)]
                    m = q.groupby("group")["rise"].mean().sort_values()
                    lo_, hi_ = q.groupby(["group", "fold"])["rise"].mean().groupby("group").agg(["min", "max"]).loc[m.index].T.values
                    lab = [BLABEL.get(k, k) for k in m.index]
                    ax.barh(lab, m.values, color=[BCOLOR[k] for k in m.index] if kind == "block" else color)
                    ax.hlines(range(len(m)), lo_, hi_, color=INK2, lw=0.8)
                    ax.axvline(0, color=GRAY, lw=1); ax.set_xlabel("rise in Brier when shuffled (line = fold range)")
                    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(5))
                    ax.set_title(f"by {kind}")
                fig.suptitle(f"{name}: permutation importance (what the fitted full-set model leans on), {SAMPLE_LABEL[s]}", x=0.01, ha="left"); fig.tight_layout()
                figure(fig, F, f"permutation_{s}", f"{name}: permutation importance by block and by channel, with fold ranges, {SAMPLE_LABEL[s]}.")
        # tuning (both samples)
        par = {"random_forest": ["mtry", "min_leaf"], "boosting": ["num_leaves", "n_trees"], "elastic_net": ["alpha", "lam"],
               "lasso_cv_min": ["lam"], "relaxed_lasso": ["lam", "gamma"], "plugin_post": ["lam", "n_selected"]}[v]
        ti = D["info"][D["info"]["variant"] == v]
        fmt = lambda a: (str(int(a)) if float(a).is_integer() else f"{a:.4g}") if pd.notna(a) else ""
        tt = ti.sort_values("fold").groupby(["sample", "block"])[par].agg(lambda x: ", ".join(fmt(a) for a in x))
        table(tt, F, "tuning", f"{name}: setting chosen in each of the 5 outer folds (fold 0-4), per sample and feature set.")
    # model-specific extras: SHAP and partial dependence for the tree models, learning curve for the elastic net
    for s in SAMPLES:
        if D["shap"] is not None:
            for f in os.listdir(REPORT / "05_importance"):
                if f.startswith(("shap_",)) and f.endswith(f"{s}.png"):
                    shutil.copy(REPORT / "05_importance" / f, _folder("by_model/boosting") / f)
                    REGISTRY.append(("by_model/boosting", f, "figure", f"(copy of 05_importance/{f}) Boosting SHAP, {SAMPLE_LABEL[s]}."))
        if D["pdp"] is not None:
            for mdl in ["random_forest", "boosting"]:
                g = D["pdp"][(D["pdp"]["sample"] == s) & (D["pdp"]["model"] == mdl)]
                m = g.groupby(["feature", "value"])["mean_p"].agg(["mean", "min", "max"]).reset_index()
                feats = list(dict.fromkeys(g["feature"]))
                fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharey=True)
                for ax, f in zip(axes.flat, feats):
                    h = m[m["feature"] == f]
                    ax.fill_between(h["value"], h["min"], h["max"], color=MCOLOR[mdl], alpha=0.18, lw=0)
                    ax.plot(h["value"], h["mean"], color=MCOLOR[mdl], lw=2, marker="o", ms=4)
                    ax.axhline(D["samples"][s]["MF"].mean(), color=GRAY, lw=1, ls="--"); ax.set_title(f, fontsize=8.5); ax.set_xlabel("feature value")
                for ax in axes[:, 0]: ax.set_ylabel("mean predicted take-up")
                fig.suptitle(f"{LABEL[mdl]}: partial dependence (band = range across folds; dashed = sample take-up), {SAMPLE_LABEL[s]}", x=0.01, ha="left"); fig.tight_layout()
                figure(fig, f"by_model/{mdl}", f"partial_dependence_{s}", f"{LABEL[mdl]}: shape of the fitted relationship for the top features, {SAMPLE_LABEL[s]}.")
    if D["learning_curve"] is not None:
        shutil.copy(REPORT / "09_learning_curve" / "learning_curve.png", _folder("by_model/elastic_net") / "learning_curve.png")
        REGISTRY.append(("by_model/elastic_net", "learning_curve.png", "figure", "(copy of 09_learning_curve/learning_curve.png) Elastic-net learning curve."))

# ---------------------------------------------------------------- index
FOLDER_NOTES = {
    "00_headline": "Start here: a one-table summary per sample (Brier, % gain, AUC, folds beating the base rate, for C and the full set) and copies of the figures most likely to go in the write-up.",
    "01_scores": "How well every model and feature set predicts: Brier, log loss, AUC, improvement over the base rate, fold by fold.",
    "02_permutations": "How the score changes as blocks are added in every order: order-averaged (Shapley) values, value by position, all 24 paths, the gain from adding each block to each set, direct comparisons.",
    "03_selection": "Which features the penalized models keep: counts per set, frequency per feature, channel × measure.",
    "04_coefficients": "Direction and size of the penalized models' coefficients (fold refits), with stability across folds.",
    "05_importance": "What the fitted models rely on: permutation importance by block, channel and measure; boosting SHAP; partial dependence.",
    "06_tuning": "The tuned settings chosen in each fold, and whether they sit at a grid edge.",
    "07_predictions": "The predictions themselves: calibration, distributions by outcome, top-share lift, agreement between models.",
    "08_where_and_whom": "Where and for whom the models work: by village, within-village ranking, by subgroup.",
    "09_learning_curve": "Whether more training villages would help.",
    "10_sample": "Facts about the sample that shape the methods: leader steps by channel, degree, village take-up, rare columns, feature counts.",
    "11_old_vs_new": "The run with the combined layer against the channels-only run.",
    "by_model": "The same kinds of figures for one model only.",
}


def data_summary(D, models, samples):
    """Facts computed from the results for the model(s) and sample(s) of one folder, so the
    guide's claims are true for exactly the figures in that folder."""
    out = ["## What the numbers say for this folder", "", "Differences under about 0.001 in Brier (10 in the ×1e-4 units below) are within the noise from how villages fall into folds.", ""]
    for s in samples:
        base = D["base"][s]
        out.append(f"**{SAMPLE_LABEL[s]}** (base-rate Brier {base:.4f}; village-mean oracle {D['oracle'][s]:.4f}, a reference that knows each village's actual take-up):")
        pr = D["pooled"][D["pooled"]["sample"] == s].set_index(["variant", "block"])["brier"]
        sh = D["shares"][D["shares"]["sample"] == s].set_index(["variant", "block"])
        for v in models:
            c, full = pr[(v, "C")], pr[(v, M.FULL)]
            best = min(M.BLOCKS, key=lambda b: pr[(v, b)])
            shares = ", ".join(f"{BLABEL[p]} {sh.loc[(v, p), 'mean'] * 1e4:+.1f}" for p in M.PARTS)
            alone = ", ".join(f"{p} alone {'beats' if pr[(v, p)] < base - TOL else 'does not beat'} it ({pr[(v, p)]:.4f})" for p in ["O", "L", "N"])
            out.append(f"- **{LABEL[v]}:** C {c:.4f}, full set {full:.4f} ({'lower' if full < c - TOL else 'not lower'} than C, by {abs(c - full):.4f}{'; within noise' if abs(c - full) < 0.001 else ''}); best set {best} ({pr[(v, best)]:.4f}). "
                       f"Block values averaged over the 24 orders (×1e-4, positive = helps): {shares}. Against the base rate: {alone}.")
        out.append("")
    return "\n".join(out)


def write_guides(reg, D=None):
    """A HOW_TO_READ.md in every folder: the interpretation guide for each figure type in it,
    preceded by a data summary for that folder's model(s) and sample(s)."""
    missing = []
    for folder, g in reg[reg["kind"] == "figure"].groupby("folder"):
        keys = []
        for f in g["file"]:
            k = G.guide_for(f)
            if k is None:
                missing.append(f"{folder}/{f}")
            elif k not in keys:
                keys.append(k)
        if "orders_" in folder.split("/")[-1] and "by_model" in folder:
            keys.append("fold_gains_")
        head = [f"# How to read the figures in `{folder}`", "",
                "Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the "
                "training villages' take-up rate; a model must beat it. \"Gain\" = base-rate Brier − model Brier, so positive = better. "
                "C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. "
                "The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, "
                "which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.", ""]
        parts_ = folder.split("/")
        models = [parts_[1]] if parts_[0] == "by_model" and parts_[1] in MODELS6 else MODELS6
        samples = [x for x in SAMPLES if folder.endswith(x)] or SAMPLES
        summary = data_summary(D, models, samples) + "\n" if D is not None and (parts_[0] in ("by_model", "02_permutations", "01_scores", "00_headline")) else ""
        (REPORT / folder / "HOW_TO_READ.md").write_text("\n".join(head) + "\n" + summary + "## Guide to each figure type\n\n" + G.render(keys))
    assert not missing, missing   # every figure has a guide


def write_index(D=None):
    lines = ["# Figure and table pack: index", "",
             f"Run: `{M.RESULTS.name}` (village folds, {M.N_REPEATS} repeat, own-position and leader features on the 12 channels only). "
             "Feature sets: C = covariates + caste + survey flags, O = own network position, L = leader ties, N = neighborhood; "
             "C+O+L+N is the full set (235 features). Every score is on households in villages the model never saw. "
             "Everything is descriptive prediction; no coefficient or importance is a causal effect, and with correlated features "
             "the weight is split across near-copies (Zou and Hastie 2005; Strobl et al. 2008).",
             "", "Tables come as .csv (for Sheets) and .md (for pasting); figures as .png. Sign convention: every gain is base (or smaller set) minus model Brier, so positive = better; the one exception is `11_old_vs_new` (new minus old, negative = the new run is better). Colors: in figures by model, each model keeps one color throughout; in figures by block, color = block (covariates blue, own position orange, leader ties aqua, neighborhood yellow).", ""]
    reg = pd.DataFrame(REGISTRY, columns=["folder", "file", "kind", "note"])
    write_guides(reg, D)
    lines += ["Every folder has a `HOW_TO_READ.md` with an interpretation guide for each type of figure in it.", "",
              "**Two ways to browse.** The numbered folders compare all models in each figure. `by_model/<model>/` has the same kinds of figures for one model only "
              "(lasso_cv_min, relaxed_lasso, plugin_post, elastic_net, random_forest, boosting), including one figure per order of adding blocks with each fold shown. "
              "For the Brier score as blocks are added in each of the 24 orders, see `02_permutations/orders_main/` (all models per figure) or `by_model/<model>/orders_main/` (and the `orders_all_nonleaders/` folders for the comparison sample).", ""]
    for folder in sorted(reg["folder"].unique()):
        lines += [f"## {folder}", "", FOLDER_NOTES.get(folder, FOLDER_NOTES.get(folder.split("/")[0], "")) + " Guide: `HOW_TO_READ.md`.", ""]
        for kind in ["figure", "table"]:
            g = reg[(reg["folder"] == folder) & (reg["kind"] == kind)]
            if len(g):
                lines.append(f"**{kind.capitalize()}s**")
                lines += [f"- `{r.file}`: {r.note}" for r in g.itertuples()]
                lines.append("")
    (REPORT / "index.md").write_text("\n".join(lines))
    # every registered file exists
    for r in reg.itertuples():
        for f in r.file.replace(" / .md", "").split(", "):
            p = REPORT / r.folder / f
            assert p.exists() or (REPORT / r.folder / f.replace(".csv", ".md")).exists(), p
    return reg


def build():
    if REPORT.exists():
        shutil.rmtree(REPORT)
    REGISTRY.clear()
    D = load()
    for fn in [section_headline_table, section_scores, section_permutations, section_orders, section_selection, section_coefficients, section_importance,
               section_tuning, section_predictions, section_where, section_learning, section_sample, section_old_new, section_by_model]:
        fn(D)
        print(f"{fn.__name__}: done")
    reg = write_index(D)
    # key numbers match the source CSVs
    chk = pd.read_csv(REPORT / "01_scores" / "brier_pooled_main.csv", index_col=0)
    src = D["pooled"].query("sample == 'main' and variant == 'elastic_net' and block == @M.FULL")["brier"].iloc[0]
    assert abs(chk.loc["Elastic net", M.FULL] - src) < 1e-12
    sh = pd.read_csv(REPORT / "02_permutations" / "block_shares_main.csv", index_col=0)
    assert abs(sh.loc["Elastic net", BLABEL["C"]] - D["shares"].query("sample == 'main' and variant == 'elastic_net' and block == 'C'")["mean"].iloc[0]) < 1e-12
    return reg
