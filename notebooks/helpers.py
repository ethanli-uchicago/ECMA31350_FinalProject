"""Shared helpers for the microfinance take-up data build.

Notebooks call these so the notebook cells stay short. Only `load_base_table` reads
the take-up outcome; nothing else here uses it.
"""
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from scipy.sparse.csgraph import shortest_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datav4.0"
ADJ = DATA / "Data" / "1. Network Data" / "Adjacency Matrices"
KEYS = DATA / "Data" / "1. Network Data" / "Adjacency Matrix Keys"
DEMO = DATA / "Data" / "2. Demographics and Outcomes"
INDIA = DATA / "Matlab Replication" / "India Networks"
STATA = DATA / "Stata Replication" / "data"
OUT = ROOT / "processed"

# `andRelationships` is excluded (see the decision log): 244 ties in 75 villages and
# matrices that are not the size of the household list.
CHANNELS = ["borrowmoney", "lendmoney", "giveadvice", "helpdecision", "keroricego",
            "keroricecome", "visitgo", "visitcome", "medic", "templecompany",
            "rel", "nonrel"]
COMBINED = "allVillageRelationships"
LAYERS = [COMBINED] + CHANNELS

UNREACHABLE = 10  # distance used when there is no path (every finite distance is below this)


# ---------------------------------------------------------------- base_table
def bcdj_villages():
    """The 43 villages where BSS operated and BCDJ's analysis is run."""
    cs = pd.read_stata(STATA / "cross_sectional.dta")
    return sorted(cs["village"].astype(int))


def load_base_table():
    """One row per household in the 43 villages, keyed by (village, hhid), with the take-up outcome MF."""
    hh = pd.read_stata(DEMO / "household_characteristics.dta")
    for c in hh.select_dtypes("category").columns:  # mixed str/float labels (e.g. ownrent) break parquet
        hh[c] = hh[c].astype(object).map(lambda x: x if pd.isna(x) else str(x))
    parts = []
    for v in bcdj_villages():
        # The key file says which household each matrix row is (by household number).
        # Order the household file by it, so row i of every matrix is row i of the base table.
        key = load_key(v)
        h = hh[hh["village"] == v]
        assert h["HHnum_in_village"].is_unique and set(key) == set(h["HHnum_in_village"]), f"key file does not match households, village {v}"
        h = h.set_index("HHnum_in_village").loc[key].reset_index()
        assert (h["adjmatrix_key"].to_numpy() == np.arange(1, len(h) + 1)).all(), f"adjmatrix_key is not the key-file row position, village {v}"
        # Take-up has no ID column (rows follow the same order); the leader file has an ID column and a flag.
        mf = pd.read_csv(INDIA / f"MF{v}.csv", header=None)[0].to_numpy()
        lf = pd.read_csv(INDIA / f"HHhasALeader{v}.csv", header=None, sep=r"\s+")
        assert len(mf) == len(h) == len(lf), f"row mismatch village {v}"
        assert (lf[0].to_numpy() == np.arange(1, len(h) + 1)).all(), f"leader-file IDs are not row positions, village {v}"
        assert (lf[1].to_numpy() == h["leader"].to_numpy()).all(), f"leader flag mismatch village {v}"
        h["MF"] = mf
        parts.append(h)
    return pd.concat(parts, ignore_index=True)


def load_key(v):
    """Household number (HHnum_in_village) of each row of village v's adjacency matrices, in matrix order."""
    return pd.read_csv(KEYS / f"key_HH_vilno_{v}.csv", header=None)[0].to_numpy()


def load_hhcovariates(v):
    """BCDJ's own covariate file for village v (no ID column; rows follow the matrix order, like MF{v}.csv)."""
    return pd.read_csv(INDIA / f"hhcovariates{v}.csv", header=None, sep=r"[\s,]+", engine="python")


def covariate_file_check(base_table):
    """Row-by-row comparison of BCDJ's hhcovariates{v}.csv with the base table, per village.

    hhcovariates{v}.csv sits next to MF{v}.csv, has no ID column and uses the same row order, and BCDJ's
    code (GMMDiffusion/Main_models_1_3.m) uses both by row position. If its rooms and beds match the base
    table row for row, the take-up file's row order is the base table's order too. The 'shift1' columns
    are a control: the same comparison with the file moved down one row, i.e. what a misalignment looks like.
    """
    rows = []
    for v, g in base_table.groupby("village", sort=True):   # within a village, base-table order = matrix order
        c = load_hhcovariates(v)
        rooms, beds = g["room_no"].to_numpy(), g["bed_no"].to_numpy()
        c0, c1 = c[0].to_numpy(), c[1].to_numpy()
        rows.append({
            "village": v,
            "households": len(g),
            "file_rows": len(c),
            "file_columns": c.shape[1],
            "rooms_match": (c0 == rooms).mean(),            # file column 1 = rooms (per README)
            "beds_match": (c1 == beds).mean(),              # file column 2 = beds (per README)
            "rooms_match_shift1": (c0[1:] == rooms[:-1]).mean(),
            "beds_match_shift1": (c1[1:] == beds[:-1]).mean(),
            "col1_is_beds_match": (c0 == beds).mean(),      # layout check used for village 48
            "col1_is_beds_shift1": (c0[1:] == beds[:-1]).mean(),
        })
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- networks
def load_adj(layer, v, n):
    a = np.loadtxt(ADJ / f"adj_{layer}_HH_vilno_{v}.csv", delimiter=",", ndmin=2)
    assert a.shape == (n, n), f"{layer} village {v}: {a.shape} vs {n}"
    assert (a == a.T).all() and np.trace(a) == 0
    return a


def dist_matrix(a):
    """Shortest-path steps between all households; no path -> UNREACHABLE."""
    d = shortest_path(a, method="D", directed=False, unweighted=True)
    return np.where(np.isinf(d), UNREACHABLE, np.minimum(d, UNREACHABLE))


def leading_eigenvector(a):
    """Eigenvector centrality, scaled to a maximum of 1 (all zeros for an empty graph)."""
    if a.sum() == 0:
        return np.zeros(len(a))
    _, vec = np.linalg.eigh(a)
    x = np.abs(vec[:, -1])
    return x / x.max()


def clustering(a):
    """Share of a household's contacts who are also tied to each other (0 if fewer than 2 contacts)."""
    deg = a.sum(1)
    tri = np.einsum("ij,jk,ki->i", a, a, a) / 2.0
    denom = deg * (deg - 1) / 2.0
    return np.divide(tri, denom, out=np.zeros_like(tri), where=denom > 0)


def own_position(a, d, prefix):
    """Own network position, in the four bundles the user chose."""
    n = len(a)
    deg = a.sum(1)
    reachable = (d > 0) & (d < UNREACHABLE)
    g = nx.from_numpy_array(a)
    return {
        # number of ties and reach
        f"{prefix}_degree": deg,
        f"{prefix}_reach2": ((d > 0) & (d <= 2)).sum(1),
        f"{prefix}_avg_nbr_degree": np.divide(a @ deg, deg, out=np.zeros(n), where=deg > 0),
        # importance in the web
        f"{prefix}_eigenvector": leading_eigenvector(a),
        f"{prefix}_kcore": pd.Series(nx.core_number(g)).reindex(range(n)).to_numpy(),
        # closeness and brokerage
        f"{prefix}_harmonic_closeness": np.where(reachable, 1.0 / np.where(d > 0, d, 1), 0).sum(1) / (n - 1),
        f"{prefix}_betweenness": pd.Series(nx.betweenness_centrality(g)).reindex(range(n)).to_numpy(),
        # local clustering
        f"{prefix}_clustering": clustering(a),
    }


LEADER_DIST_BINS = ["1", "2", "3plus", "none"]


def leader_relations(a, d, leader, prefix):
    """Simple counts and distances relative to leaders (no diffusion centrality, by decision).

    Steps to the nearest leader enter as four 0/1 categories (1, 2, 3 or more, no path),
    not as a number (decision 2026-12-05: leader distance as categories)."""
    n = len(a)
    deg = a.sum(1)
    is_leader = leader[None, :] == 1
    dl = np.where(is_leader, d, np.inf)
    np.fill_diagonal(dl, np.inf)  # a household is not its own nearest leader
    nearest = np.where(dl.min(1) < UNREACHABLE, dl.min(1), UNREACHABLE)
    return {
        f"{prefix}_leader_dist_1": (nearest == 1).astype(int),
        f"{prefix}_leader_dist_2": (nearest == 2).astype(int),
        f"{prefix}_leader_dist_3plus": ((nearest >= 3) & (nearest < UNREACHABLE)).astype(int),
        f"{prefix}_leader_dist_none": (nearest == UNREACHABLE).astype(int),
        f"{prefix}_leaders_within1": ((d == 1) & is_leader).sum(1),
        f"{prefix}_leaders_within2": ((d >= 1) & (d <= 2) & is_leader).sum(1),
        f"{prefix}_leaders_within3": ((d >= 1) & (d <= 3) & is_leader).sum(1),
        f"{prefix}_leader_share_nbrs": np.divide(a @ leader.astype(float), deg, out=np.zeros(n), where=deg > 0),
    }
