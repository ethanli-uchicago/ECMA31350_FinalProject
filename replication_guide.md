# Replication Guide: Building the Microfinance Take-up Dataset from the Raw BCDJ Files

This guide explains, step by step, how to rebuild our modelling dataset starting from nothing but the raw replication files that Banerjee, Chandrasekhar, Duflo and Jackson (BCDJ 2013) released. For each step it says what we did and why, shows the code, explains what the code does line by line, and gives the checks we ran and the numbers they produced. If you follow it and get the same check numbers, you have rebuilt the same dataset.

The code shown here is the code in `notebooks/helpers.py` and notebooks `01`–`04`, lightly trimmed for reading. The reasons behind each choice, with the literature, are in `data_treatment_decision_log.md`; this guide refers to it as "the log".

**What you end with:**
- `main_surveyed_nonleaders`: **the main sample.** 3,800 surveyed non-leader households in BCDJ's 43 villages, the outcome `MF` (take-up rate 18.97%) and 251 features. Network positions are measured on the whole village web.
- `all_nonleaders`: all 8,441 non-leader households, surveyed or not (take-up 17.50%), the comparison file.

(Until 2026-12-05 the main file was all non-leaders, `primary_nonleaders_43`, and the surveyed file was the comparison; leader distance was a number. See the log entries "Main sample: surveyed non-leaders" and "Steps to the nearest leader as categories".)
- `features_full`: all 9,598 households in the 43 villages, leaders included.
- `feature_dictionary.csv`: one row per feature, with its group, network layer, source and treatment.

## Part 0. Setup

### Software
- Python 3 with pandas, numpy, scipy, networkx and pyarrow. scikit-learn, statsmodels, lightgbm and matplotlib are used later, in the analysis, not in the build.
- Our environment is `.venv/` at the repo root.

### The raw data
- Download the BCDJ data release ("The Diffusion of Microfinance", data version 4.0) and unzip it to `final_project/datav4.0/`. Never edit anything in this folder.
- Every path in this guide is relative to `datav4.0/`. These are the files we use:

| Folder | Files | What they hold |
|---|---|---|
| `Data/1. Network Data/Adjacency Matrices/` | `adj_{layer}_HH_vilno_{v}.csv` | One household-by-household 0/1 matrix per village and network layer. No row or column labels. |
| `Data/1. Network Data/Adjacency Matrix Keys/` | `key_HH_vilno_{v}.csv` | For each matrix row, in matrix order, the household number (`HHnum_in_village`). |
| `Data/2. Demographics and Outcomes/` | `household_characteristics.dta` | The household census: religion, caste, roof, rooms, beds, electricity, latrine, own/rent, a survey flag and a leader flag. |
| `Data/2. Demographics and Outcomes/` | `individual_characteristics.dta` | The individual survey. We use only caste from it. |
| `Matlab Replication/India Networks/` | `MF{v}.csv` | **Take-up**: one 0/1 value per line, with **no household ID**. |
| `Matlab Replication/India Networks/` | `HHhasALeader{v}.csv` | Leader flag, with an ID column. |
| `Matlab Replication/India Networks/` | `hhcovariates{v}.csv` | BCDJ's own covariate file, with no ID column. Used **only as a check**. |
| `Stata Replication/data/` | `cross_sectional.dta` | BCDJ's village-level table. It tells us which 43 villages to use, and it is used to check our results. |

**Files deliberately not used** (see the log):
- `adj_andRelationships*`: 244 ties in total across 75 villages, matrices one row too large, and not defined in the README.
- The person-level (non-`_HH`) matrices, the village panel, and every column of the individual file except caste.

### Path constants
These live at the top of `helpers.py`, which every notebook imports.

```python
from pathlib import Path
ROOT  = Path(__file__).resolve().parents[1]          # final_project/
DATA  = ROOT / "datav4.0"
ADJ   = DATA / "Data" / "1. Network Data" / "Adjacency Matrices"
KEYS  = DATA / "Data" / "1. Network Data" / "Adjacency Matrix Keys"
DEMO  = DATA / "Data" / "2. Demographics and Outcomes"
INDIA = DATA / "Matlab Replication" / "India Networks"
STATA = DATA / "Stata Replication" / "data"
OUT   = ROOT / "processed"

CHANNELS = ["borrowmoney", "lendmoney", "giveadvice", "helpdecision", "keroricego",
            "keroricecome", "visitgo", "visitcome", "medic", "templecompany",
            "rel", "nonrel"]
COMBINED = "allVillageRelationships"
LAYERS = [COMBINED] + CHANNELS        # 13 layers
UNREACHABLE = 10                       # distance used when there is no path
```

**What this sets up:**
- The folder paths used everywhere below.
- The 13 network layers: the combined layer plus 12 relationship channels.
- The no-path code. A distance of 10 means "no path"; every real distance in these villages is shorter than 10.

## Part 1. Which villages

**What we did.** We kept the 43 villages in BCDJ's analysis, the villages where the microfinance lender (BSS) operated. The release has files for 75 villages, and 6 villages (10, 28, 37, 41, 66, 77) have take-up files but are not among BCDJ's 43. We drop those too.

**Why.** Take-up only means something where the program was offered, and keeping BCDJ's set lets us check our numbers against theirs.

```python
def bcdj_villages():
    cs = pd.read_stata(STATA / "cross_sectional.dta")
    return sorted(cs["village"].astype(int))
```

**How it works:** `cross_sectional.dta` has one row per village in BCDJ's analysis, so its `village` column is the list of 43 villages.

## Part 2. The household base table, and joining take-up by row order (notebook 01)

### The joining problem
Three kinds of file have to be lined up for each village:
- **The network matrices** have no labels. Row i is "the i-th household", and the matrices don't say which household that is.
- **The household file** has IDs (`village`, `hhid`, `HHnum_in_village`), but its rows are not necessarily in matrix order.
- **The take-up file** `MF{v}.csv` has no ID at all, just one 0/1 value per line.

**What ties them together is the key file.** `key_HH_vilno_{v}.csv` lists, for each matrix row in order, the household number (`HHnum_in_village`) of the household in that row. So:
1. Sort the household file into key-file order. Row i of the household table is then row i of every matrix.
2. Attach take-up **by row order**: line i of `MF{v}.csv` belongs to row i.

Step 2 is an assumption. The take-up file can't confirm it, because it has no ID. So we ran five checks, described in 2.3, to show the assumption holds.

### 2.1 The code
```python
def load_key(v):
    """Household number of each row of village v's matrices, in matrix order."""
    return pd.read_csv(KEYS / f"key_HH_vilno_{v}.csv", header=None)[0].to_numpy()


def load_base_table():
    hh = pd.read_stata(DEMO / "household_characteristics.dta")
    # Stata categorical columns hold mixed labels (e.g. ownrent has '6.0'); store them as text.
    for c in hh.select_dtypes("category").columns:
        hh[c] = hh[c].astype(object).map(lambda x: x if pd.isna(x) else str(x))

    parts = []
    for v in bcdj_villages():
        key = load_key(v)
        h = hh[hh["village"] == v]

        # (a) the key file and the household file list exactly the same households
        assert h["HHnum_in_village"].is_unique and set(key) == set(h["HHnum_in_village"])
        # (b) put the household rows in matrix order
        h = h.set_index("HHnum_in_village").loc[key].reset_index()
        # (c) the household file's own adjmatrix_key equals the row position 1..n
        assert (h["adjmatrix_key"].to_numpy() == np.arange(1, len(h) + 1)).all()

        mf = pd.read_csv(INDIA / f"MF{v}.csv", header=None)[0].to_numpy()          # take-up, no ID
        lf = pd.read_csv(INDIA / f"HHhasALeader{v}.csv", header=None, sep=r"\s+")   # ID + leader flag

        # (d) same number of rows in all three files
        assert len(mf) == len(h) == len(lf)
        # (e) the leader file's ID column is the row position 1..n
        assert (lf[0].to_numpy() == np.arange(1, len(h) + 1)).all()
        # (f) the leader file's flag equals the household file's leader flag, row by row
        assert (lf[1].to_numpy() == h["leader"].to_numpy()).all()

        h["MF"] = mf                     # the row-order join
        parts.append(h)
    return pd.concat(parts, ignore_index=True)
```

**How the code works:**
1. It reads the household census once. Stata stores some columns as categories with mixed labels (for example, own/rent has the code `6.0`), and those break the parquet format, so they are converted to plain text.
2. For each of the 43 villages:
   - It reads the key file, which gives the household number for each matrix row.
   - Check (a) confirms the key file and the household file list exactly the same set of households, with no duplicates.
   - `.set_index("HHnum_in_village").loc[key]` reorders the household rows to follow the key file. After this line, row i of `h` is the household in row i of every matrix.
   - Check (c) is a consistency check. The household file has a column `adjmatrix_key` that is supposed to be the matrix row number, and after the reorder it must equal 1, 2, …, n.
3. It reads the take-up file and the leader file and runs checks (d)–(f). These are explained in 2.3.
4. It attaches take-up with `h["MF"] = mf`. This is the row-order join.
5. It stacks the 43 villages into one table: 9,598 households.

### 2.2 Household numbers are not row numbers
In 9 villages (1, 3, 4, 6, 20, 21, 23, 45, 71) the household numbers have gaps, so the household number differs from the row position. That's why the join has to go through the key file rather than assume that household number k sits in row k. Notebook 01 confirms that the reordered table matches the key files in all 43 villages:

```python
key_lengths = {v: len(load_key(v)) for v in bcdj_villages()}
assert all(key_lengths[v] == (base_table.village == v).sum() for v in key_lengths)
gaps = [v for v in bcdj_villages() if not (load_key(v) == np.arange(1, key_lengths[v] + 1)).all()]
# gaps == [1, 3, 4, 6, 20, 21, 23, 45, 71]
assert base_table.groupby("village").apply(
    lambda g: (g.HHnum_in_village.to_numpy() == load_key(g.name)).all()).all()
```

### 2.3 The checks that take-up lines up with the right household
**The logic.** We can't check the take-up file against an ID, because it has none. What we can show is:
- The take-up file follows the same row convention as the other files in its folder.
- That convention matches our base table.

Each check below would fail if the rows were shuffled or shifted.

**Check 1: row counts.** Every `MF{v}.csv` has exactly as many lines as the village has households. This is assertion (d) above. It passes in all 43 villages.

**Check 2: the leader file, a file from the same folder that does carry an ID.** `HHhasALeader{v}.csv` sits next to `MF{v}.csv` and has two columns, an ID and a 0/1 leader flag. If that folder's files follow matrix row order, the IDs should be 1, 2, …, n (assertion e). The flags should also equal the household file's leader flag in the same row (assertion f). Both hold in all 43 villages. About 12% of households are leaders, scattered through each village, so a reordering would break the match.

**Check 3: BCDJ's covariate file, row by row, with a shifted control.** `hhcovariates{v}.csv` also sits next to the take-up file and has no ID column. According to the README, its first two columns are rooms and beds. If those match our table's `room_no` and `bed_no` row for row, the folder's row order is our row order. As a control, we repeat the comparison with the file moved down one row, to see what a misalignment looks like.

```python
def load_hhcovariates(v):
    return pd.read_csv(INDIA / f"hhcovariates{v}.csv", header=None, sep=r"[\s,]+", engine="python")

def covariate_file_check(base_table):
    rows = []
    for v, g in base_table.groupby("village", sort=True):      # g is in matrix order
        c = load_hhcovariates(v)
        rooms, beds = g["room_no"].to_numpy(), g["bed_no"].to_numpy()
        c0, c1 = c[0].to_numpy(), c[1].to_numpy()
        rows.append({
            "village": v, "households": len(g), "file_rows": len(c),
            "rooms_match": (c0 == rooms).mean(),                 # share of rows equal
            "beds_match":  (c1 == beds).mean(),
            "rooms_match_shift1": (c0[1:] == rooms[:-1]).mean(), # control: off by one row
            "beds_match_shift1":  (c1[1:] == beds[:-1]).mean(),
            "col1_is_beds_match":  (c0 == beds).mean(),          # used for village 48
            "col1_is_beds_shift1": (c0[1:] == beds[:-1]).mean(),
        })
    return pd.DataFrame(rows)
```

**Result:**
- **Aligned:** rooms and beds match 100% of rows in **42 of 43 villages**.
- **Control (shifted by one row):** only 33.5% of rows match on rooms on average (at most 44.8%), and 45.8% on beds. So a perfect match is not a coincidence of similar houses.

**Check 3b: village 48, the one exception.** In village 48:
- The file's first column matches our rooms in only 8.8% of rows.
- But the file's first column matches our **beds** in 100% of rows, against 45.9% when shifted by one row.
- Its second column only takes the values 1–3, so it is neither rooms nor beds.

So BCDJ's village-48 file has a different column layout, and its rows are still in the right order. This doesn't affect our data, because our rooms and beds come from the household census, not from this file. The notebook asserts that 48 is the only failing village and that the layout explanation holds:

```python
v48 = chk.set_index("village").loc[48]
assert v48.col1_is_beds_match == 1 and v48.col1_is_beds_shift1 < 0.9
assert set(chk.loc[~aligned, "village"]) == {48}
```

**Check 4: BCDJ's own code uses the same convention.** `Matlab Replication/GMMDiffusion/Main_models_1_3.m` loads `MF{v}.csv`, `HHhasALeader{v}.csv`, `hhcovariates{v}.csv` and the adjacency matrices, and uses them together by row position, with no ID join. Their published estimates rest on the same alignment. This was checked by reading the code; there is no assertion for it.

**Check 5: village take-up rates and household counts match BCDJ's published table.**

```python
cs = pd.read_stata(STATA / "cross_sectional.dta").set_index("village")
prim = base_table[base_table.leader == 0]
chk = prim.groupby("village").MF.mean().to_frame("mine").join(cs[["mf"]])
assert (chk.mine - chk.mf).abs().max() < 1e-4          # observed: 4.7e-06
nh = base_table.groupby("village").size().to_frame("n").join(cs[["numHH"]])
assert (nh.n == nh.numHH).all()
```

**How it works.** BCDJ's `mf` column is the take-up rate among non-leaders in each village. We compute the same rate from our joined table and compare. The largest difference over the 43 villages is 0.0000047, which is rounding. Household counts equal BCDJ's `numHH` in every village.

**Check 6: the take-up dummy the README describes is not in our copy.** The README (§3.4) says `household_characteristics.dta` contains "a dummy that indicates whether anyone in the household became a microfinance client". That column would carry an ID and would settle the alignment directly, but our copy has no such column. The notebook lists all 19 columns and asserts that none looks like a take-up variable. If a release with that column turns up, this assertion fails and tells you to compare it with `MF{v}.csv`.

```python
raw = pd.read_stata(DEMO / "household_characteristics.dta")
looks_like_takeup = [c for c in raw.columns
                     if any(s in c.lower() for s in ("mf", "micro", "client", "bss", "takeup", "take_up", "member"))]
assert looks_like_takeup == []
```

**What the checks do not rule out:** an error that affects only the take-up files and none of their sibling files. Only the missing ID-keyed dummy could rule that out.

### 2.4 Samples and save
| Sample | Households | Take-up | Share surveyed |
|---|---|---|---|
| **Main: surveyed non-leaders** | 3,800 | 0.1897 | 1.000 |
| All non-leaders (comparison file) | 8,441 | 0.1750 | 0.450 |
| All households | 9,598 | 0.1823 | 0.460 |
| Leaders only | 1,157 | 0.2360 | 0.531 |

- Every household has a take-up value, surveyed or not. Among non-leaders, take-up is 16.3% for unsurveyed households and 19.0% for surveyed ones.
- Saved as `processed/base_table.parquet`: 9,598 rows, 20 columns.
- **Why leaders are excluded:** BSS approached leaders first, so their take-up comes about differently. This follows BCDJ's non-leader take-up rate. See the log.
- **Why the main sample is surveyed households only:** unsurveyed households appear in the network only because others named them, so their positions are measured badly (Part 5.4) and their caste is mostly unknown. The surveyed households were randomly sampled within each village, stratified by religion and sub-region (data README §3). The sample is chosen in notebook 04.

## Part 3. Network features (notebook 02)

### 3.1 Loading a matrix
```python
def load_adj(layer, v, n):
    a = np.loadtxt(ADJ / f"adj_{layer}_HH_vilno_{v}.csv", delimiter=",", ndmin=2)
    assert a.shape == (n, n)                       # one row/column per household
    assert (a == a.T).all() and np.trace(a) == 0   # symmetric, no self-ties
    return a
```

**How it works and what it checks:**
- Each file is read as an n × n array of 0s and 1s.
- It checks that the size equals the village's household count.
- It checks that the matrix is **symmetric**: if i is tied to j, then j is tied to i. The release already comes symmetrized, meaning a tie exists if either household named the other, so the direction of a nomination is lost.
- It checks that there are no self-ties.

All 13 layers pass in all 43 villages.

**Check: the combined layer is the union of the 12 channels.** BCDJ's supplement (p. 3) says the network is the union of the relationship questions. We confirmed that `allVillageRelationships` equals "tied on at least one channel" for every pair, in every village. There are 44,367 combined ties and 0 differing cells. Notebook 02 asserts this.

```python
for v, g in base_table.groupby("village"):
    n = len(g); comb = load_adj(COMBINED, v, n)
    any_channel = np.zeros((n, n))
    for ch in CHANNELS:
        any_channel = np.maximum(any_channel, load_adj(ch, v, n))
    assert (comb == any_channel).all()
```

### 3.2 Distances
```python
from scipy.sparse.csgraph import shortest_path

def dist_matrix(a):
    d = shortest_path(a, method="D", directed=False, unweighted=True)
    return np.where(np.isinf(d), UNREACHABLE, np.minimum(d, UNREACHABLE))
```

**How it works:**
- `shortest_path` counts the fewest steps between every pair of households (Dijkstra's algorithm on an unweighted graph).
- Households with no path come back as infinity, and we recode infinity as 10.
- `d[i, j]` is then the number of steps from i to j: 0 for a household itself, 1 for a direct tie, 10 if j can't be reached.

**Why 10:** every real distance in these villages is below 10. The 10 never enters the data as a number: harmonic closeness counts it as 0, the within-k counts never reach it, and the leader distance is turned into categories (3.4). Other codings were considered in the log.

### 3.3 Own network position: 8 measures per layer
```python
def leading_eigenvector(a):
    if a.sum() == 0:
        return np.zeros(len(a))
    _, vec = np.linalg.eigh(a)
    x = np.abs(vec[:, -1])
    return x / x.max()

def clustering(a):
    deg = a.sum(1)
    tri = np.einsum("ij,jk,ki->i", a, a, a) / 2.0
    denom = deg * (deg - 1) / 2.0
    return np.divide(tri, denom, out=np.zeros_like(tri), where=denom > 0)

def own_position(a, d, prefix):
    n = len(a); deg = a.sum(1)
    reachable = (d > 0) & (d < UNREACHABLE)
    g = nx.from_numpy_array(a)
    return {
        f"{prefix}_degree":             deg,
        f"{prefix}_reach2":             ((d > 0) & (d <= 2)).sum(1),
        f"{prefix}_avg_nbr_degree":     np.divide(a @ deg, deg, out=np.zeros(n), where=deg > 0),
        f"{prefix}_eigenvector":        leading_eigenvector(a),
        f"{prefix}_kcore":              pd.Series(nx.core_number(g)).reindex(range(n)).to_numpy(),
        f"{prefix}_harmonic_closeness": np.where(reachable, 1.0 / np.where(d > 0, d, 1), 0).sum(1) / (n - 1),
        f"{prefix}_betweenness":        pd.Series(nx.betweenness_centrality(g)).reindex(range(n)).to_numpy(),
        f"{prefix}_clustering":         clustering(a),
    }
```

**What each line computes, for household i:**
- **degree** = Σⱼ aᵢⱼ, the number of ties (a row sum).
- **reach2** = the number of households within 2 steps (1 ≤ dᵢⱼ ≤ 2), counting friends and friends of friends once each.
- **avg_nbr_degree** = (Σⱼ aᵢⱼ degreeⱼ) / degreeᵢ, the average number of ties one's contacts have. `a @ deg` sums the neighbors' degrees, and the division is skipped (left at 0) when degree is 0.
- **eigenvector**: the entries of the eigenvector belonging to the largest eigenvalue of the matrix.
  - A household scores high when it is tied to households that themselves score high.
  - `eigh` is used because the matrix is symmetric. It returns eigenvalues in ascending order, so `[:, -1]` is the leading one. `abs` fixes the arbitrary sign.
  - *Fill-in:* we divide by the village maximum, so the most central household in each village scores 1.
  - An empty layer gives all zeros.
- **kcore** = the largest k such that the household belongs to a group in which everyone has at least k ties within the group (networkx `core_number`). It measures how deep in the dense core the household sits.
- **harmonic_closeness** = (Σ over reachable j of 1/dᵢⱼ) / (n − 1). Each other household counts with weight 1 / distance, and unreachable households count 0, which is why harmonic closeness is used instead of ordinary closeness: it has no problem with disconnected villages. The inner `np.where(d > 0, d, 1)` only avoids dividing by zero on the diagonal, which is masked out anyway.
- **betweenness** = the share of shortest paths between other pairs of households that pass through i (networkx, normalized by the number of pairs). It measures bridging.
- **clustering** = (ties among i's contacts) / (possible ties among them).
  - The numerator comes from `einsum("ij,jk,ki->i")`, which counts closed triangles through i. Each triangle is counted twice, so it is divided by 2.
  - The denominator is degree × (degree − 1) / 2.
  - It is 0 when the household has fewer than 2 ties.

### 3.4 Relation to leaders: 8 columns per layer
```python
LEADER_DIST_BINS = ["1", "2", "3plus", "none"]

def leader_relations(a, d, leader, prefix):
    n = len(a); deg = a.sum(1)
    is_leader = leader[None, :] == 1                # column j is a leader
    dl = np.where(is_leader, d, np.inf)             # distances to leaders only
    np.fill_diagonal(dl, np.inf)                    # a leader is not its own nearest leader
    nearest = np.where(dl.min(1) < UNREACHABLE, dl.min(1), UNREACHABLE)
    return {
        f"{prefix}_leader_dist_1":       (nearest == 1).astype(int),
        f"{prefix}_leader_dist_2":       (nearest == 2).astype(int),
        f"{prefix}_leader_dist_3plus":   ((nearest >= 3) & (nearest < UNREACHABLE)).astype(int),
        f"{prefix}_leader_dist_none":    (nearest == UNREACHABLE).astype(int),
        f"{prefix}_leaders_within1":     ((d == 1) & is_leader).sum(1),
        f"{prefix}_leaders_within2":     ((d >= 1) & (d <= 2) & is_leader).sum(1),
        f"{prefix}_leaders_within3":     ((d >= 1) & (d <= 3) & is_leader).sum(1),
        f"{prefix}_leader_share_nbrs":   np.divide(a @ leader.astype(float), deg, out=np.zeros(n), where=deg > 0),
    }
```

**What each line computes:**
- **Steps to the nearest leader, as four 0/1 categories:** `leader_dist_1`, `leader_dist_2`, `leader_dist_3plus` (3 to 9 steps), `leader_dist_none` (no path). Exactly one of the four is 1 for every household.
  - First the steps are found: non-leader columns are blanked out of the distance matrix, then the row minimum is taken.
  - The diagonal is blanked so that leaders are measured to the nearest *other* leader.
  - No path gives the internal code 10, which becomes the `none` category.
  - **Why categories, not a number** (decision 2026-12-05): no arbitrary 10 enters the data, and 1 vs 2 vs 3+ steps can differ. Exact step counts would leave near-empty columns, e.g. 2, 2 and 1 surveyed households at 7, 8 and 9 steps on the temple layer. One column per category, no reference category, as for the other categorical features.
- **leaders_within1/2/3** = the number of distinct leaders within 1, 2 or 3 steps.
  - `d >= 1` excludes the household itself (*fill-in*).
  - This counts repeated exposure through several sources (Beaman et al. 2021).
- **leader_share_nbrs** = (number of leader neighbors) / degree, or 0 with no ties.

**Diffusion centrality is not built, by decision.** It is flagged in the log.

### 3.5 Unit test on a hand-checkable graph
Before running on the real data, notebook 02 runs both functions on a tiny graph: a path 0–1–2–3, plus an isolated household 4, with household 0 as the leader. The expected values were worked out by hand.

```python
a = np.zeros((5, 5))
for i, j in [(0, 1), (1, 2), (2, 3)]:
    a[i, j] = a[j, i] = 1
d = dist_matrix(a); lead = np.array([1, 0, 0, 0, 0])
f = leader_relations(a, d, lead, "x"); o = own_position(a, d, "o")
assert np.allclose(o["o_harmonic_closeness"][0], (1 + 1/2 + 1/3) / 4)   # 0.458
assert np.allclose(o["o_betweenness"][1], 1/3)       # on 2 of the 6 pairs among the others
assert np.allclose(o["o_degree"], [1, 2, 2, 1, 0])
assert np.allclose(o["o_reach2"], [2, 3, 3, 2, 0])
assert f["x_leader_dist_1"].tolist()     == [0, 1, 0, 0, 0]
assert f["x_leader_dist_2"].tolist()     == [0, 0, 1, 0, 0]
assert f["x_leader_dist_3plus"].tolist() == [0, 0, 0, 1, 0]
assert f["x_leader_dist_none"].tolist()  == [1, 0, 0, 0, 1]   # the leader has no other leader; 4 is isolated
assert [f[f"x_leaders_within{k}"][3] for k in (1, 2, 3)] == [0, 0, 1]
assert np.allclose(f["x_leader_share_nbrs"], [0, 0.5, 0, 0, 0])
```

### 3.6 The loop over villages and layers
```python
base_table = pd.read_parquet(OUT / "base_table.parquet")
hh = base_table[["village", "hhid", "adjmatrix_key", "leader"]]
frames = []
for v, g in hh.groupby("village"):
    g = g.sort_values("adjmatrix_key")              # matrix order
    n = len(g); leader = g.leader.to_numpy()
    cols = {"village": g.village.to_numpy(), "hhid": g.hhid.to_numpy()}
    for layer in LAYERS:
        a = load_adj(layer, v, n); d = dist_matrix(a)
        tag = "comb" if layer == COMBINED else layer
        cols.update(own_position(a, d, f"net_{tag}"))
        cols.update(leader_relations(a, d, leader, f"net_{tag}"))
    frames.append(pd.DataFrame(cols))
net = pd.concat(frames, ignore_index=True)       # 9,598 rows x 210 columns
```

**How it works:**
- For each village, the households are sorted into matrix order. The leader vector then lines up with the matrix rows.
- For each of the 13 layers, it loads the matrix, computes distances and adds 16 columns: 8 position measures and 8 leader columns.
- The result is 13 × 16 = 208 features, plus the 2 ID columns.
- Column names follow `net_{layer}_{measure}`, for example `net_comb_degree` or `net_visitgo_leader_dist_2`.
- The whole village web is used, including households that were only named by others and never surveyed. That is the reason for the survey flag in Part 5.
- **No feature uses anyone's take-up.**
- Run time is about 30 seconds.

**Checks:**
- No duplicate (village, hhid) pairs.
- 9,598 rows.
- No missing values.
- No diffusion-centrality columns.
- Mean combined-layer degree is 9.25.

**Saved as** `processed/network_features.parquet`.

## Part 4. Household covariates and caste (notebook 03)

### 4.1 Caste: household file first, then the individual file
**The problem:**
- Caste (`castesubcaste`) is blank for 29.8% of households in the household census.
- The blanks are concentrated in 14 villages where caste was mostly not recorded.
- The individual survey also records caste, for the people who were surveyed.

```python
CASTE_MAP = {"OBC": "OBC", "GENERAL": "GENERAL", "MINORITY": "MINORITY",
             "SCHEDULE CASTE": "SC", "SCHEDULED CASTE": "SC",
             "SCHEDULE TRIBE": "ST", "SCHEDULED TRIBE": "ST"}
hh_caste = base_table.castesubcaste.fillna("").str.strip().str.upper().map(CASTE_MAP)

ind = pd.read_stata(DEMO / "individual_characteristics.dta")
ind = ind[ind.village.isin(base_table.village.unique())].copy()
for c in ["resp_status", "caste"]:
    ind[c] = ind[c].astype(object).map(lambda x: x if pd.isna(x) else str(x))
ind["caste_std"] = ind.caste.fillna("").str.strip().str.upper().map(CASTE_MAP)
ind["is_head"] = (ind.resp_status == "Head of Household").astype(int)

known = (ind.dropna(subset=["caste_std"])
            .sort_values(["village", "hhid", "is_head", "resp_id"], ascending=[True, True, False, True]))
from_ind = known.drop_duplicates(["village", "hhid"]).set_index(["village", "hhid"]).caste_std

key = pd.MultiIndex.from_frame(base_table[["village", "hhid"]])
fill = pd.Series(from_ind.reindex(key).to_numpy(), index=base_table.index)
caste = hh_caste.copy()
from_individual = (hh_caste.isna() & fill.notna()).astype(int)
caste[hh_caste.isna()] = fill[hh_caste.isna()]
caste = caste.fillna("UNKNOWN")
```

**How it works:**
1. **Standardize the labels.** Trim and upper-case the text, then map spelling variants to 5 categories (General, OBC, SC, ST, Minority). Anything else becomes missing.
   - All household-file values are recognized.
   - In the individual file, the only unrecognized value is "DO NOT KNOW", which is treated as missing.
2. **Keep one caste per household from the individual file.** Of the surveyed people with a known caste, the head of household comes first, then the lowest respondent ID. `drop_duplicates` keeps the first.
   - This keys on `(village, hhid)`. It is an ID join, not a row-order join.
3. **Fill blanks only.** Where the household file is blank and the individual file has a value, use it and set `caste_from_individual = 1`. Where neither file has caste, use UNKNOWN.

**Result** (all 9,598 households):

| Caste source | Households |
|---|---|
| Household file | 6,734 |
| Individual file | 1,243 |
| Still UNKNOWN | 1,621 |

- The UNKNOWN share falls from 29.8% to 16.9%.
- In the 14 villages that mostly did not record caste, a median of 56.5% stay UNKNOWN.

### 4.2 Cleaning the other covariates
```python
def clean(s, bad=()):
    s = s.astype(object).where(s.notna(), "UNKNOWN").astype(str).str.strip().str.upper()
    return s.replace({b: "UNKNOWN" for b in bad})

own  = clean(base_table.ownrent,     bad=("6.0", "0.0", ""))   # invalid codes
elec = clean(base_table.electricity, bad=("",))
lat  = clean(base_table.latrine,     bad=("",))
rel  = clean(base_table.hohreligion, bad=("",))

cap = lambda s: s.clip(upper=s.quantile(0.995))
cov = base_table[["village", "hhid"]].copy()
cov["caste_from_individual"] = from_individual.to_numpy()
cov["hh_rooms"] = cap(base_table.room_no.astype(float))       # cap = 8   (max was 20)
cov["hh_beds"]  = cap(base_table.bed_no.astype(float))        # cap = 7   (max was 50)
for i in range(1, 6):
    cov[f"hh_roof{i}"] = base_table[f"rooftype{i}"].astype(int)   # already 0/1 in the census
for name, s in [("caste", caste), ("religion", rel), ("ownrent", own),
                ("electricity", elec), ("latrine", lat)]:
    cov = cov.join(pd.get_dummies(s, prefix=f"hh_{name}", dtype=int))
cov.columns = [c.replace(" ", "_").replace(",", "") for c in cov.columns]
assert not cov.isna().any().any()
```

**How it works:**
- `clean` turns missing values into the text "UNKNOWN", trims and upper-cases, and maps the listed invalid codes to UNKNOWN.

| Variable | Change | Resulting counts |
|---|---|---|
| Own/rent | Codes `6.0` and `0.0` are not real categories, so they become UNKNOWN | Owned 8,618; Rented 519; Given by government 352; Owned but shared 88; Leased 16; Unknown 5 |
| Electricity | Blanks become UNKNOWN | Private 5,974; Government 2,932; None 689; Unknown 3 |
| Latrine | Blanks become UNKNOWN | None 6,959; Owned 2,580; Common 58; Unknown 1 |
| Religion | Blanks become UNKNOWN | No blanks, so no UNKNOWN column appears |

- **Rooms and beds** are capped at the 99.5th percentile of all 9,598 households: 8 rooms and 7 beds. That only changes a few extreme values (the largest were 20 rooms and 50 beds).
- **The five roof types** are already 0/1 columns in the census and are kept as they are.
- **Every category gets its own 0/1 column**, with no reference category left out (`get_dummies`). Spaces and commas are removed from the column names, so "YES, PRIVATE" becomes `hh_electricity_YES_PRIVATE`.
- **Nothing is standardized here.** Scaling is done inside each training fold at the modelling stage.

**Result:** 31 columns plus the IDs:
- 24 household covariates
- 6 caste columns
- `caste_from_individual`

**Caste counts:** OBC 4,071; SC 2,234; General 993; ST 415; Minority 264; Unknown 1,621.

**Saved as** `processed/covariates.parquet` and `processed/caste_source.parquet`. The second records where each household's caste came from.

## Part 5. Assembly, neighborhood features, samples and checks (notebook 04)

### 5.1 Merge
```python
key = ["village", "hhid"]
base = base_table[key + ["adjmatrix_key", "MF", "leader", "hhSurveyed"]].rename(columns={"hhSurveyed": "surveyed"})
df = base.merge(net, on=key).merge(cov, on=key)
assert len(df) == len(base_table) and not df[key].duplicated().any()
```

**How it works:**
- The three tables are joined on `(village, hhid)`. This is an ID join; all the row-order work happened in Part 2.
- The census survey flag `hhSurveyed` becomes the feature `surveyed`.
- **Why `surveyed` is a feature:** unsurveyed households only appear because others named them, so their degree is mechanically low (4.1 against 14.4 among all non-leaders). The flag lets models tell a "named only" household apart from one that is genuinely poorly connected. It matters in the comparison file; in the main sample it is constant.

### 5.2 Neighborhood composition: 11 features, combined layer
**What these measure:** what a household's network contacts look like, and how similar the contacts are to the household. These are network neighbors, not geographic ones; GPS is not in the release. *Fill-in:* we use the combined layer only.

```python
caste_cols = [c for c in cov.columns if c.startswith("hh_caste_") and c != "hh_caste_UNKNOWN"]
rel_cols   = [c for c in cov.columns if c.startswith("hh_religion_")]
elec_cols  = [c for c in cov.columns if c.startswith("hh_electricity_")]
roof_cols  = [f"hh_roof{i}" for i in range(1, 6)]
rows = []
for v, g in df.groupby("village"):
    g = g.sort_values("adjmatrix_key"); n = len(g)
    a = load_adj(COMBINED, v, n); deg = a.sum(1)
    safe = np.where(deg > 0, deg, 1); has = deg > 0
    share = lambda m: np.where(has, (a * m).sum(1) / safe, 0.0)   # share of neighbors j with m[i, j] true

    out = {"village": g.village.to_numpy(), "hhid": g.hhid.to_numpy(), "nbr_has_ties": has.astype(int)}
    out["nbr_mean_rooms"] = np.where(has, a @ g.hh_rooms.to_numpy(float) / safe, 0.0)
    out["nbr_mean_beds"]  = np.where(has, a @ g.hh_beds.to_numpy(float) / safe, 0.0)
    out["nbr_share_private_elec"] = np.where(has, a @ g["hh_electricity_YES_PRIVATE"].to_numpy(float) / safe, 0.0)

    code = lambda cols: g[cols].to_numpy().argmax(1)              # dummies back to one category code
    out["nbr_same_religion"]    = share(code(rel_cols)[:, None]  == code(rel_cols)[None, :])
    out["nbr_same_electricity"] = share(code(elec_cols)[:, None] == code(elec_cols)[None, :])
    roofs = g[roof_cols].to_numpy()
    out["nbr_same_roof"] = share((roofs[:, None, :] == roofs[None, :, :]).all(2))
    r, b = g.hh_rooms.to_numpy(), g.hh_beds.to_numpy()
    out["nbr_mean_abs_rooms_diff"] = np.where(has, (a * np.abs(r[:, None] - r[None, :])).sum(1) / safe, 0.0)
    out["nbr_mean_abs_beds_diff"]  = np.where(has, (a * np.abs(b[:, None] - b[None, :])).sum(1) / safe, 0.0)

    known = g[caste_cols].to_numpy().sum(1) == 1                  # household's caste is known
    ccode = g[caste_cols].to_numpy().argmax(1)
    both = known[:, None] & known[None, :]
    nk = (a * both).sum(1)                                        # neighbors with known caste
    same = (a * both * (ccode[:, None] == ccode[None, :])).sum(1)
    out["nbr_caste_defined"] = (nk > 0).astype(int)
    out["nbr_same_caste"] = np.where(nk > 0, same / np.where(nk > 0, nk, 1), 0.0)
    rows.append(pd.DataFrame(out))
nbr = pd.concat(rows, ignore_index=True)
df = df.merge(nbr, on=key)
```

**How it works.** The matrix `a` is the combined layer, in matrix order. For household i with degree dᵢ > 0:

| Feature | Formula, in words |
|---|---|
| `nbr_has_ties` | 1 if dᵢ > 0. Households with no ties get 0 on every other neighborhood feature. |
| `nbr_mean_rooms`, `nbr_mean_beds` | (Σⱼ aᵢⱼ × rooms or bedsⱼ) / dᵢ, the contacts' average. |
| `nbr_share_private_elec` | The share of contacts with private electricity. |
| `nbr_same_religion`, `nbr_same_electricity` | The share of contacts in the same category. The 0/1 dummies are turned back into a single category code with `argmax`, a pair matrix "same category?" is built, and its row is averaged over neighbors. |
| `nbr_same_roof` | The share of contacts whose five roof dummies are all equal to the household's. |
| `nbr_mean_abs_rooms_diff`, `nbr_mean_abs_beds_diff` | The average over contacts of the absolute difference in rooms or beds. |
| `nbr_caste_defined` | 1 if the household's caste is known and at least one contact's caste is known. |
| `nbr_same_caste` | Among contacts with known caste, the share in the same caste. Counted only when the household's own caste is known; 0 otherwise. |

**Why these rules:**
- UNKNOWN caste is mostly a sign of the village, not a caste, so it is never counted as "same" (*fill-in*).
- Similarity on survey status is deliberately not built; it reflects the survey design rather than social similarity.
- The three neighbor-average attributes (rooms, beds, private electricity) are a *fill-in*.

### 5.3 Feature dictionary
```python
ids = ["village", "hhid", "adjmatrix_key", "MF", "leader"]
feat = [c for c in df.columns if c not in ids]            # 251 features
LEADER_STATS = ("leader_dist_", "leaders_within", "leader_share_nbrs")
def describe(c):
    if c.startswith("net_"):
        _, layer, stat = c.split("_", 2)
        grp = "leader_relation" if stat.startswith(LEADER_STATS) else "own_position"
        return grp, ("combined" if layer == "comb" else layer), "network adjacency (household version)", \
               "whole village web; steps to nearest leader as 0/1 categories 1 / 2 / 3plus / none"
    if c.startswith("nbr_"):     return "neighborhood", "combined", "network + household covariates", "..."
    if c == "surveyed":          return "survey_flag", "", "household_characteristics.dta", "hhSurveyed"
    if c == "caste_from_individual": return "survey_flag", "", "individual_characteristics.dta", "..."
    if c.startswith("hh_caste_"): return "caste", "", "household file, filled from individual file", "..."
    if c.startswith("hh_"):      return "hh_covariates", "", "household_characteristics.dta", "..."
fd = pd.DataFrame([(c, *describe(c)) for c in feat], columns=["feature", "group", "layer", "source", "treatment"])
```

**How it works:** each feature's group and layer are read off its name prefix. The resulting counts:

| Group | Features |
|---|---|
| own_position | 104 (8 × 13 layers) |
| leader_relation | 104 (8 × 13) |
| hh_covariates | 24 |
| neighborhood | 11 |
| caste | 6 |
| survey_flag | 2 |
| **Total** | **251** |

The analysis builds its feature blocks from this file's `group` column.

### 5.4 Final checks
```python
allnl = df[df.leader == 0].copy()               # comparison file: all non-leaders
main = allnl[allnl.surveyed == 1].copy()         # main sample: surveyed non-leaders
assert main.village.nunique() == 43 and allnl.village.nunique() == 43
assert not df[feat].isna().any().any()                                    # no missing values anywhere
banned = ("ind_", "vil_", "peer_")
assert not any(c.startswith(banned) or "diffcent" in c for c in feat)     # excluded groups really excluded
assert not any(c.endswith(("_nearest_leader_dist", "_leader_reachable")) for c in feat)  # old coding gone
const = [c for c in feat if main[c].nunique() <= 1]                        # constant in the main sample
fd["constant_in_main"] = fd.feature.isin(const).astype(int)
fd["n_nonzero_main"]  = fd.feature.map(lambda c: int((main[c] != 0).sum()))
fd.to_csv(OUT / "feature_dictionary.csv", index=False)
```

**What is checked:**
- Both samples cover all 43 villages.
- No feature has a missing value.
- No excluded group slipped in: individual covariates (`ind_`), village summaries (`vil_`), peer take-up (`peer_`) or diffusion centrality. Neither did the old numeric leader distance.
- Four columns are constant in the main sample: `surveyed`, `net_comb_leader_dist_none` (every surveyed household reaches a leader), `hh_latrine_UNKNOWN` and `nbr_has_ties`. They stay in the file, flagged in the dictionary; the models drop constant columns inside each training fold.

The notebook also prints facts that are recorded in the log:

| Fact | Value |
|---|---|
| Main sample | 3,800 rows, take-up 0.1897, 251 features (p/n = 0.066), villages of 34–143 households |
| Comparison file | 8,441 rows, take-up 0.1750 |
| Combined-layer steps to a leader, main sample | 1 step 3,287; 2 steps 508; 3+ steps 5; no path 0 |
| Feature pairs with \|correlation\| > 0.99, main sample | 1 of 30,381: `net_comb_leader_dist_1` and `net_comb_leader_dist_2` (0.994), near-complements because only 5 households are 3+ steps away. Next are latrine none/owned (0.989) and religion Hindu/Islam (0.981). |
| Survey artifact (all non-leaders) | Mean combined degree is 4.12 if unsurveyed and 14.44 if surveyed. Eigenvector is 0.101 against 0.307. |
| Households with no ties (all non-leaders) | 455. **None of them was surveyed.** The same 455 have no path to any leader. |
| Caste source | Main sample: household file 2,743; individual file 1,047; UNKNOWN 10. All non-leaders: 5,922 / 1,047 / 1,472. |

### 5.5 Save
```python
for name, d in [("features_full", df),                    # 9,598 x 256
                ("main_surveyed_nonleaders", main),       # 3,800 x 256
                ("all_nonleaders", allnl)]:               # 8,441 x 256
    d.to_parquet(OUT / f"{name}.parquet", index=False)
    d.to_csv(OUT / f"{name}.csv", index=False)
```

**The 256 columns** are 251 features plus 5 non-feature columns: `village`, `hhid`, `adjmatrix_key`, the outcome `MF`, and `leader`.

**What the models use (decision 2026-12-07).** The data files keep all 251 features, but the models use 235 of them. `analysis/models.py` (`block_features`, switch `MF_LAYERS=channels`) leaves out the 16 combined-layer own-position and leader columns, those with `layer == "combined"` in groups `own_position` and `leader_relation`. The 11 neighborhood features stay on the combined layer. Nothing in the data build changes, and `MF_LAYERS=all` restores the 251.

## Part 6. Running it, and how to know you've replicated it

From `final_project/notebooks/`:

```
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 01_load_base_table.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 02_network_features.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 03_covariates.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 04_assemble_and_checks.ipynb
```

- Run them in order. Each reads the previous one's output from `processed/`.
- The whole build takes about a minute.
- Every check above is an `assert`, so a clean run means they all passed.

**Numbers to compare against:**

| Check | Expected |
|---|---|
| Households, 43 villages | 9,598 |
| Main sample (surveyed non-leaders) | 3,800, take-up 0.1897 |
| Comparison (all non-leaders) | 8,441, take-up 0.1750 |
| Villages with household-number gaps | 1, 3, 4, 6, 20, 21, 23, 45, 71 |
| BCDJ covariate file match (rooms and beds, 100%) | 42 of 43 villages; village 48 explained by its column layout |
| Largest difference from BCDJ's village take-up `mf` | about 4.7e-06 |
| Combined ties; cells differing from the union of channels | 44,367; 0 |
| Network table | 9,598 × 210; mean combined degree 9.25 |
| Combined-layer leader steps, main sample (1 / 2 / 3+ / none) | 3,287 / 508 / 5 / 0 |
| Caste: from household file / individual file / UNKNOWN | 6,734 / 1,243 / 1,621 (UNKNOWN 29.8% → 16.9%) |
| Caps | rooms 8, beds 7 |
| Features | 251 (104 / 104 / 24 / 11 / 6 / 2) |
| No-tie households | 455, none surveyed |

## Part 7. What is in the data and what we computed

| Group | Count | Origin | What we did |
|---|---|---|---|
| Outcome `MF` | 1 | `MF{v}.csv` | Joined by row order, after the checks in Part 2 |
| `leader` (a filter) | 1 | household file; matches `HHhasALeader{v}.csv` | Used to define the samples and the leader features |
| `surveyed` | 1 | household file `hhSurveyed` | Renamed |
| Household covariates | 24 | household census | Invalid codes and blanks set to UNKNOWN; rooms and beds capped; one 0/1 column per category |
| Caste | 6 | household census, filled from the individual file | Labels standardized; blanks filled by ID join (head first); 0/1 columns |
| `caste_from_individual` | 1 | created | Marks the filled caste values |
| Own network position | 104 | **computed** from the matrices | 8 measures × 13 layers |
| Relation to leaders | 104 | **computed** from the matrices and leader flags | 8 columns × 13 layers (4 distance categories, 3 counts, 1 share) |
| Neighborhood | 11 | **computed** from the combined matrix and the covariates | Contact averages and similarity shares |

**In total, 31 features come from the data (cleaned or recoded) and 220 were computed by us.**

**Left out on purpose** (reasons in the log):
- neighbors' take-up (flagged)
- diffusion centrality (flagged)
- village summary columns
- individual-level covariates other than caste (deferred)
- geographic neighbors (no GPS in the release)

## Known caveats
- **Direction is lost.** The networks come symmetrized: a tie exists if either household named the other.
- **Take-up is binary.** It means "ever took up", with no timing.
- **The take-up join rests on row order.** It is backed by the five checks in Part 2 but not proven, because the ID-keyed dummy described in the README is missing from our copy.
- **Survey coverage shapes the network.** Only about 46% of households were surveyed, so the positions of unsurveyed households are measured only through others' answers. Hence the main sample of surveyed households, with the `surveyed` flag kept for the comparison file.
- **Caste UNKNOWN:** about 17% of all households, concentrated in villages that did not record it, but only 10 households in the main sample.
