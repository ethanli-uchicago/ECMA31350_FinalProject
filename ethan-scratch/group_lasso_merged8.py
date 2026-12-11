"""Group lasso with Omodei and Arenas's 8 merged layers instead of our 12 channels.

Same model, folds and solver as group_lasso_simple.py. The only change is the grouping: the two
directions of one relationship are put into a single group.

    visits          = visitgo     + visitcome
    material goods  = keroricego  + keroricecome
    money           = borrowmoney + lendmoney
    advice          = giveadvice  + helpdecision
    single channels : medic, rel (kinship), templecompany (praying company), nonrel
"""
import numpy as np
import pandas as pd

import group_lasso_simple as S

M = S.M

MERGED = {
    "visits": ["visitgo", "visitcome"],
    "material_goods": ["keroricego", "keroricecome"],
    "money": ["borrowmoney", "lendmoney"],
    "advice": ["giveadvice", "helpdecision"],
    "medical_help": ["medic"],
    "kinship": ["rel"],
    "praying_company": ["templecompany"],
    "nonrelative_socialisation": ["nonrel"],
}

twelve = dict(S.channels)                                   # the 12 original channels
assert sorted(c for parts in MERGED.values() for c in parts) == sorted(twelve)  # each used once

# Replace the groups. The functions in group_lasso_simple look up `channels` when they run,
# so this changes the grouping everywhere without touching that file.
S.channels = {name: [f for ch in parts for f in twelve[ch]] for name, parts in MERGED.items()}

if __name__ == "__main__":
    sizes = {k: len(v) for k, v in S.channels.items()}
    print("groups and number of features in each:", sizes, flush=True)
    df = M.load_sample("primary").merge(M.load_outer_folds(), on=["village", "hhid"])
    out, kept_by_fold = [], []
    for f in sorted(df["fold"].unique()):
        train = df[df["fold"] != f].reset_index(drop=True)
        test = df[df["fold"] == f]
        p_gl, p_ctrl, kept = S.run_fold(train, test, M.SEED + f)
        out.append(pd.DataFrame({"MF": test["MF"].to_numpy(), "group_lasso_8": p_gl,
                                 "controls_only": p_ctrl}))
        kept_by_fold.append(kept)
        print(f"fold {f}: kept {len(kept)} layers: {kept}", flush=True)
    out = pd.concat(out)

    print("\nHeld-out scores (lower Brier / log loss is better)")
    for name in ["controls_only", "group_lasso_8"]:
        print(f"  {name:14s} Brier {M.brier(out['MF'], out[name]):.5f}   "
              f"log loss {M.logloss(out['MF'], out[name]):.5f}   AUC {M.auc(out['MF'], out[name]):.3f}")
    print("\nShare of folds in which each layer was kept")
    share = pd.Series({c: np.mean([c in k for k in kept_by_fold]) for c in S.channels})
    print(share.sort_values(ascending=False).round(2).to_string())
