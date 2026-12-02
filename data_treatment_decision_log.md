# Decision Log

Project: Microfinance Diffusion: Network Features and Household Take-up (ML in Econ final project). Data: Banerjee, Chandrasekhar, Duflo and Jackson (BCDJ 2013), `final_project/datav4.0/`. Built by notebooks 01 to 04 in `final_project/notebooks/`.

This log replaces an earlier version that recorded choices you had not made. Every "What I decided" line below is your decision. Anything I filled in myself is listed at the end, under "Small details I filled in, for your review". All numbers come from the notebooks as last run.

How literature is cited: each entry names the exact paper and says how it was used. Each paper is marked with how much of it was actually read. "Paper PDF in the folder" means the file `final_project/diffusion_microfinance.pdf`, whose text I extracted with a script and searched, not read page by page. "Search summary only" means I saw a web-search summary, not the paper, so the claim must be verified before you cite it.

### Which households are the rows (the sample)

**The problem.** The data has 9,598 households in the 43 villages. 1,157 of them (12.1%) are "leaders": people the microfinance bank (BSS) chose to inform first, such as teachers and self-help-group leaders. Leaders took up microfinance at 23.6%, against 17.5% for everyone else. Leaders were told about the program directly, while other households mostly heard through the network. So the question "which network features predict take-up?" has a different answer for the two groups.

**Options.**
- Non-leaders only (8,441 households, take-up 17.5%). Pros: matches the sample BCDJ analyze, so results are comparable with the paper; answers "who takes up after hearing through the network"; leader-based features stay well defined for every row. Cons: drops 12% of households.
- All households (9,598, take-up 18.2%). Pros: more rows; lets a model learn the leader effect. Cons: the leader flag would likely dominate a penalized model and crowd out the network features; distance-to-leader features are degenerate for leaders (distance 0); direct contact and diffusion get blended.

**What I decided.** Non-leader households in the 43 villages are the primary sample (8,441 rows). All households stays available as a filter on the `leader` column in `features_full.parquet`.

**Basis.** BCDJ paper (PDF in the folder, text extracted): BSS identifies "leaders" (teachers, self-help-group leaders and so on) and informs them first; about 12% of households have leaders; leaders take up at about 25% against an overall 18.5%. No other literature was used for this choice.

### Which villages

**The problem.** Take-up files exist for 49 villages, but the BCDJ paper analyzes 43. The paper says the 43 are the villages where BSS actually started operating (the other 32 villages in the survey got no program in the study window). Six villages have take-up files but are not in the 43: villages 10, 28, 37, 41, 66 and 77. Their take-up is 7% to 13%, below the 17.5% average. Neither the README nor the paper explains these six. My unverified guess is that BSS entered them later, so they had less time for take-up.

**Options.**
- 43 villages only. Pros: matches the paper; avoids villages whose outcomes may not be comparable. Cons: loses six villages (about 1,020 households).
- 49 villages with the six flagged. Pros: more villages, which helps because the village is the unit of dependence. Cons: their take-up may reflect shorter exposure, so mixing them in could mislead.
- Leave unresolved. Pros: no work. Cons: the files stay unused with no explanation.

**What I decided.** Exclude the six villages and log it as open (see Open questions).

**Basis.** BCDJ paper (PDF in the folder, text extracted): "Our analyses below focus on the 43 villages in which BSS introduced the program"; the data release README (`datav4.0/README.pdf`) lists an `MF##` file per village but does not say which villages these are. No other literature.

### What the analysis is for (prediction first)

**The problem.** The original project plan had a causal-flavored track: use double lasso to estimate how much take-up moves with leader proximity. You said leader centrality is not the main goal. You want to see which network features predict take-up in general.

**Options.**
- Prediction first, causal methods later. Pros: no need to pick one focal variable now; the dataset can serve lasso, elastic net and random forest equally; avoids causal claims the data cannot support (leaders were picked by the bank, and a one-time network snapshot cannot separate influence from similarity). Cons: no valid confidence intervals for individual features.
- Build a focal variable for double lasso now. Pros: keeps the inference track alive. Cons: forces choices (which measure of leader proximity, which parameters) you did not want to make yet.

**What I decided.** Prediction first. Double lasso, any focal leader variable, and causal methods are deferred.

**Basis.** Your reasoning. Shalizi and Thomas (2011), "Homophily and Contagion Are Generically Confounded in Observational Social Network Studies", Sociological Methods & Research 40(2) (search summary only), was used as a caution: household traits can predict adoption through homophily without any influence, so good prediction is not evidence of influence.

### Where network position is measured (the survey problem)

**The problem.** A household's network position means things like how many ties it has and how many steps it is from everyone else. Only about 46% of the 9,598 households were surveyed about their ties. The others appear in the network only because a surveyed household named them. In the primary sample, surveyed households have on average 14.4 ties and unsurveyed ones 4.1. Part of that gap is mechanical, not real. 455 households (5.4%) have no ties at all, and all 455 are unsurveyed. Every household has a take-up value, and every household gets a computed position.

**Options.**
- Measure positions on the whole village web (all households, surveyed or not). Pros: all 8,441 households keep a position. Cons: unsurveyed households look less connected because nobody surveyed them, so position partly proxies for "was surveyed".
- Measure positions only on the web among surveyed households. Pros: ties are measured consistently, with no survey artifact. Cons: unsurveyed households would have no position, so usable rows fall to about 3,800, and the graph is much thinner.
- Both. Pros: shows how much the artifact matters. Cons: more files to track.

**What I decided.** Whole village web, plus a survey-status flag (`surveyed`) as a feature, plus a surveyed-only comparison file. The comparison file contains the 3,800 surveyed households among the primary rows, with their positions still measured on the whole web (you chose this version over building a second network).

**Basis.** Chandrasekhar and Lewis, "Econometrics of Sampled Networks" (working paper, Stanford; search summary only): partly observed networks bias network statistics such as degree even when sampling is random; samples where nominated neighbors are observed push the degree distribution down; their corrections assume random sampling, which does not hold here. BCDJ paper (PDF in the folder, text extracted): only about half of households were surveyed, and the authors applied Chandrasekhar and Lewis's analytic corrections under random sampling. That correction was not applied here (see Open questions). The literature shows the bias exists whichever way positions are measured and offers no clear winner.

### Which network layers (and why one is excluded)

**The problem.** The data has 12 separate relationship networks ("channels": borrow money, lend money, give advice, help with a decision, kerosene or rice go and come, visit go and come, medical help, temple company, relatives, non-relatives), a combined network that merges them, and a layer called `andRelationships`. The paper mentions 13 dimensions of relationships, which does not match 12 channels plus the combined layer plus `andRelationships`. `andRelationships` has 244 ties in total across all 75 villages, and its matrices are not the size of the household list (183 by 183 for a village with 182 households).

**Options.**
- Combined layer only (14 network columns). Pros: fast to build and read. Cons: hides which kind of tie matters.
- Combined layer plus all 12 channels. Pros: lets you ask which kind of tie predicts take-up. Cons: 182 network columns, many correlated.
- Also include `andRelationships`. Pros: uses all the data. Cons: nearly empty and misaligned, so rows could be silently wrong.

**What I decided.** Combined layer plus all 12 channels. `andRelationships` is excluded.

**Basis.** The data release README (`datav4.0/README.pdf`) lists `adj_andRelationships` files but does not define them. The BCDJ paper (PDF in the folder, text extracted) says the network data cover "thirteen dimensions" without naming a layer that matches. Jackson, Rodriguez-Barraquer and Tan (2012), "Social Capital and Social Quilts: Network Patterns of Favor Exchange", American Economic Review 102(5) (search summary only), argues that favor exchange depends on shared friends; it was considered as a reason to keep channels separate and to add a "share of ties backed by a mutual friend" feature, but you did not select that feature.

### Which feature groups

**The problem.** The Notion plan listed several groups of features. You said you were unsure and asked for a literature check, then picked a subset.

**Options.** Own network position; relation to leaders; neighborhood composition; village-level summaries (size, density and so on). Village summaries have only 43 distinct values with 43 villages, so a flexible model can use them to recognize villages. Peer take-up is a separate decision below.

**What I decided.** Own position, relation to leaders, and neighborhood composition. No village-summary columns.

**Basis.** BCDJ paper (from a web-search summary, not checked in the extracted PDF text): take-up is higher when the first-informed households are more central. Beaman, BenYishay, Magruder and Mobarak (2021), "Can Network Theory-Based Targeting Increase Technology Adoption?", American Economic Review 111(6) (search summary only): central seeds raise diffusion and adoption often needs several sources. Chandrasekhar and Lewis (search summary only) say pooling villages as if they were draws from one distribution can mislead, which supports not using village summaries.

### Which measures of own network position

**The problem.** "Position" can be measured many ways, and they overlap.

**Options (you could pick any bundle).**
- Number of ties and reach: degree (number of ties), 2-step reach (people within two ties), average degree of neighbors. Pro: simple. Con: correlated with each other.
- Importance in the web: eigenvector centrality (being tied to well-connected people) and k-core (membership in a densely connected core). Pro: captures being near the center. Con: eigenvector centrality concentrates on the largest connected group in a village.
- Closeness and brokerage: harmonic closeness (how few steps to everyone, defined even when parts of the village are unconnected) and betweenness (how often a household lies on shortest paths between others). Pro: access and bridging. Con: betweenness is expensive to compute and small for most households.
- Local clustering: share of a household's contacts who are also tied to each other. Pro: closed friend groups versus spread-out ties. Con: set to 0 for households with fewer than two ties.

**What I decided.** All four bundles: degree, 2-step reach, average neighbor degree, eigenvector, k-core, harmonic closeness, betweenness and clustering, for the combined layer and each of the 12 channels (104 columns).

**Basis.** No literature settled which measures to include; the choice follows the list in your Notion plan and the summary above.

### Which features relate a household to leaders

**The problem.** Leaders are the bank's starting points, so distance to leaders is the natural link between the network and take-up. BCDJ's own headline measure is "diffusion centrality", which needs a chosen spread rate and a number of steps. I could not find those two choices in the paper text.

**Options.**
- Simple counts and distances only. Pros: no unverifiable parameters; easy to explain; the counts speak to the repeated-exposure idea (several sources matter). Cons: leaves out BCDJ's own measure.
- Add diffusion centrality at several step counts. Pros: closest to the paper. Cons: the spread rate is my guess until the paper's details are checked; the copies for different step counts are almost perfectly correlated.

**What I decided.** Simple counts and distances only: nearest-leader distance, a 0/1 flag for whether any leader can be reached, the number of leaders within 1, 2 and 3 steps (the number of distinct leader sources), and the share of a household's neighbors who are leaders. No diffusion centrality (78 columns across the 13 layers).

**Basis.** Beaman et al. (2021) (search summary only): diffusion appears to follow complex contagion, meaning many farmers need to learn from several people before adopting; this motivated counting several leader sources within 1 to 3 steps instead of using only the nearest. BCDJ paper (PDF in the folder): diffusion centrality is the paper's own measure; its exact parameters were not found in the extracted text.

### What neighbors look like, and similarity to neighbors

**The problem.** Households tied to similar households might adopt alike, and neighbors' circumstances might matter. The literature warns that this can predict adoption through similarity alone, without any influence.

**Options.** Neighbors' average characteristics; the share of neighbors similar to the household on religion, on wealth proxies (roof type, rooms, beds, electricity), on caste, or on survey status. Caste is blank for many households (see the caste entry). Survey status is a survey-design variable, not a social similarity.

**What I decided.** Neighbors' average rooms, beds and private-electricity share, plus the share of neighbors similar on religion, wealth proxies and caste (11 columns, measured on the combined layer). Not similarity on survey status.

**Basis.** Shalizi and Thomas (2011) (search summary only): traits can predict an outcome that diffuses through a network through homophily, with zero influence, so these features should be read as predictive and not as evidence of influence.

### How to code a household with no ties or no path to a leader

**The problem.** In the primary sample, 455 households (5.4%) have no ties in the combined layer, and no path to any leader. In the combined layer these are the same 455 households. A distance cannot be computed for them.

**Options.**
- Fixed large distance (10) plus a 0/1 reachable flag. Pros: simple; keeps every row; lets the penalty decide. Cons: 10 is arbitrary and distance becomes a jump.
- Village maximum distance plus 1, plus a flag. Pros: scale adapts to village size. Cons: the coded value differs across villages.
- Treat as missing, then impute plus flag. Pros: consistent with other missing data. Cons: "no path" is information, not missingness.

**What I decided.** Fixed distance of 10 plus a reachability flag.

**Basis.** No literature found on this. Every finite distance in the data is below 10.

### How to handle village identity

**The problem.** Households in the same village share a network and village conditions. The 43 villages differ in size and density. If a model is tested on households from villages it also trained on, it looks better than it will on a new village.

**Options.**
- Use the village ID only to group train/test splits. Pros: models cannot memorize village; all features stay household-level. Cons: raw degree is not comparable across villages of different size; village differences stay unmodeled.
- Also add within-village rank versions of key features. Pros: adds "central relative to your village". Cons: more correlated columns; no literature source recommending it.
- Also add village summary columns. Pros: lets models use village size and density. Cons: only 43 distinct values, so models can fit village identity.

**What I decided.** Village ID is used only to group train/test splits.

**Basis.** Roberts et al. (2017), "Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure", Ecography 40(8): 913-929 (search summary only): random cross-validation on structured data is over-optimistic; blocked splitting is recommended. Chandrasekhar and Lewis (search summary only): pooling villages as if they were draws from the same distribution can mislead; a separate working paper (also summary only) notes that networks with the same average degree can differ greatly in density and clustering. No source was found recommending within-village normalization.

### How to handle missing covariates

**The problem.** Some covariate information is missing, and most of it is about which households were surveyed. This decision is the general strategy; caste, individual-level covariates and the household-file cleaning have their own entries.

**Options.**
- Fill in plus a missing-flag column, and keep a surveyed-only comparison. Pros: keeps all rows; the flag lets a model use the fact of missingness; works with lasso, elastic net and forests. Cons: filled values are guesses; covariate coefficients are not interpretable.
- Drop households with missing values. Pros: clean data. Cons: loses about half the rows and may select the sample.
- Multiple imputation. Pros: standard for inference. Cons: more complex and not needed for prediction.

**What I decided.** Fill in plus flag, and the surveyed-only comparison file.

**Basis.** Josse, Chen, Prost, Varoquaux and Scornet, "On the consistency of supervised learning with missing values" (arXiv 1902.06931; Statistical Papers, 2024) (search summary only): filling with a constant is consistent for prediction when missingness is uninformative, and adding a missing-indicator helps when it is informative. Groenwold, White, Donders, Carpenter, Altman and Moons (2012), "Missing covariate data in clinical research: when and when not to use the missing-indicator method for analysis", CMAJ 184(11) (search summary only): the indicator method is fine for randomized settings and prediction but can bias coefficients in observational studies, so covariate coefficients here should not be read causally.

With the individual-level covariates deferred, almost nothing needs numeric filling: the household file has no missing numbers. The fill-in-plus-flag logic is used for caste (filled from the individual file, flagged) and for the few unknown categories.

### What to do about blank caste

**The problem.** Caste is blank for 29.8% of households in the household file. It is not random: in 14 of the 43 villages it is blank for essentially every household, and in 27 villages it is under 5%. So an "UNKNOWN" category would mostly mean "this village did not record caste". In the primary sample, take-up is 19.9% for households with blank caste and 16.5% for the rest, partly because of village differences. The individual survey file does record caste for surveyed people in those villages.

**Options.**
- UNKNOWN category from the household file only. Pros: simplest; keeps all rows. Cons: the UNKNOWN column is mostly a village marker; caste similarity is undefined in the blank villages.
- Fill from the individual file where possible, UNKNOWN otherwise. Pros: recovers caste for surveyed households. Cons: unsurveyed households in the blank villages stay unknown; uses the individual file you asked to defer.
- Drop caste and caste similarity. Pros: no village-batch artifact. Cons: loses a variable the literature treats as central.
- Keep caste and add a "village did not record" flag. Pros: separates two meanings of blank. Cons: a village-constant flag conflicts with using village ID only for splitting.

**What I decided.** Fill from the individual file where possible (head of household first, then another respondent with a known caste), UNKNOWN otherwise, and a flag `caste_from_individual` marks filled households. After filling, blank caste falls from 29.8% to 16.9% of households. In the primary sample, 5,922 households have caste from the household file, 1,047 from the individual file, and 1,472 are UNKNOWN. In the 14 blank villages, the median share still UNKNOWN is 56.5%, so the village artifact is reduced, not removed. Caste similarity is defined for 79% of primary households.

**Basis.** The data itself (blank share by village). No literature found on handling a village-level gap in caste.

### Individual-level covariates (age, education, savings, self-help groups, work)

**The problem.** These exist only for surveyed households (about 2.5 respondents each). To use them, respondents must be turned into one household row, for example by taking the head of household's values, the household average, or both. Education also needs an approximate years-of-schooling scale.

**Options.** Head-of-household values plus household averages; household averages only; head only. Pros and cons: head plus averages captures the decision-maker and the household but adds about 20 overlapping columns, and some surveyed households have no head record; averages only is smaller but loses who the head is; head only is smallest but ignores the others.

**What I decided.** Deferred. Only caste is taken from the individual file for now. You asked me to come back to this if no literature settled it.

**Basis.** I searched for studies of microfinance participation determinants comparing household-head and household-average characteristics (education, age, gender). I found no study that settles head versus household average, only studies that use one or the other (for example a Thai microfinance participation study treating household-head traits as one determinant group; search summary only). So no literature supports either choice.

### Cleaning the household file: own or rent

**The problem.** The own/rent column has real categories and two invalid codes (`6.0`, `0.0`). Across all 14,904 households: owned 13,369, rented 735, given by government 615, owned but shared 143, leased 23, invalid 13. In the 43 villages, 5 households end up as UNKNOWN own/rent.

**Options.** Invalid codes to UNKNOWN and keep real categories; invalid codes plus leased and shared merged into OTHER; drop the column. Pros and cons: keeping real categories preserves meaning but leased and shared are tiny, so their columns are noisy; merging gives more stable estimates but mixes different situations; dropping loses the rented versus government-given distinction (about 9% of households).

**What I decided.** Invalid codes to UNKNOWN; keep the real categories as they are.

**Basis.** No literature found; a data-cleaning choice.

### Cleaning the household file: electricity

**The problem.** Electricity is private (9,195 households), government (4,565), none (1,141) and blank for 3 households (of 14,904; in the 43 villages also 3). Earlier in this session I told you 2; the correct count is 3.

**Options.** UNKNOWN category; fill with the village's most common value; drop those households. Pros and cons: UNKNOWN keeps rows and invents nothing but gives a nearly empty column; filling gives no extra column but invents a value; dropping changes the row count slightly.

**What I decided.** UNKNOWN category (3 households in the 43 villages).

**Basis.** No literature found; a data-cleaning choice.

### Cleaning the household file: rooms and beds

**The problem.** Most households have 2 rooms and 0 or 1 beds, but a few have up to 20 rooms and 50 beds. Penalized models are sensitive to scale.

**Options.** Cap at the 99.5th percentile; leave raw; log transform. Pros and cons: capping is a standard fix but changes a few real values; raw leaves the data untouched but a few extremes can dominate; a log transform compresses smoothly but changes how the coefficient reads.

**What I decided.** Cap at the 99.5th percentile: 8 rooms and 7 beds. This changes the values for a few dozen households (40 primary households are at the room cap, 38 at the bed cap).

**Basis.** No literature found; a data-cleaning choice.

### Encoding category variables

**The problem.** Caste, religion, own/rent, electricity and latrine are categories and must become numbers.

**Options.** One 0/1 column per category (all of them); one column per category minus a reference; ordinal numbers where an order exists. Pros and cons: all categories is standard for lasso, elastic net and forests but adds exact redundancy for plain logit; minus a reference removes redundancy but the choice of reference changes how penalized coefficients read; ordinal needs fewer columns but assumes equal spacing and fits only some variables.

**What I decided.** One 0/1 column per category (all of them). You asked for a literature basis, otherwise this option.

**Basis.** I found one study comparing dummy, contrast and Helmert coding in lasso ("Lasso with categorical predictors", escholarship.org/content/qt40b200z6; authors and year not verified; search summary only). It reports that lasso fits differ across codings while group lasso selection was stable. So no literature supports this choice over the alternatives; it is a default. Plain lasso and elastic-net results depend on the coding. Revisit with group lasso (one group per variable) at the modelling stage.

### When to standardize features

**The problem.** Lasso and elastic net penalize all coefficients alike, so features must be on a common scale. If the scaling is fitted on all the data before splitting, held-out villages influence it.

**Options.** Inside each training fold at modelling time; once on the whole dataset before modelling; provide both. Pros and cons: inside each fold avoids leakage but needs scaling in the modelling code; once on everything gives a ready file but leaks mildly; both is convenient but invites using the wrong one.

**What I decided.** Inside each training fold, at modelling time. The saved data is unscaled.

**Basis.** Standard practice; no specific paper used.

### Features built from neighbors' take-up (peer take-up)

**The problem.** The share of a household's neighbors who took up microfinance uses other households' outcomes. It almost certainly predicts take-up, but you are interested in which network features predict take-up in the first place.

**Options.** Separate file, off in the main models; leave out entirely; include in the main matrix. Pros and cons: a separate file keeps the main set structural and can be switched on later, but adds a file; leaving out is simplest but gives no benchmark; including it likely gives the best raw accuracy but would swamp the structural features.

**What I decided.** Left out entirely. Flagged for later: this decision needs more thinking.

**Basis.** Your reasoning ("obviously peer take-up predicts take-up, but we are interested in the network features that predict this take-up in the first place"). BCDJ paper (from a web-search summary of the paper, not checked in the extracted PDF text): once information passing is accounted for, an informed household's participation does not depend significantly on how many of its neighbors participated; this is relevant when you return to this decision. The PDF text does confirm the paper separates an "information effect" from an "endorsement effect".

### Tools and format

**The problem.** The dataset has to be reproducible and the log has to move easily to Google Docs.

**Options.** Python scripts versus Jupyter notebooks; a table-based log versus headed sections.

**What I decided.** Four Jupyter notebooks run in order, a README, and a log with only headings, bullets and bold text (no tables).

**Basis.** Your instructions. The notebooks use pandas, numpy, scipy, networkx and pyarrow; networkx, pyarrow, nbformat, nbconvert and ipykernel were installed into the project's `.venv` for this build.

### How the tables are joined (adjacency matrices, characteristics, take-up)

**The problem.** The data comes in separate files that must be lined up household by household. The adjacency matrices are grids of 0s and 1s with no labels, so nothing in them says which household a row is. The household file has several identifiers: `hhid`, `HHnum_in_village` (the household number) and `adjmatrix_key` (a position from 1 to n). In 9 of the 43 villages (1, 3, 4, 6, 20, 21, 23, 45, 71) household numbers have gaps, for example household number 11 does not exist in village 1, so `HHnum_in_village` and the matrix row position are different numbers there. The take-up file (`MF{v}.csv`) has no ID column at all, only one value per line. The key files (`key_HH_vilno_{v}.csv`, one per village) list, in matrix order, the household number of each matrix row. My first build never read them; it relied on `adjmatrix_key` and I only checked afterward that this agreed with the key files.

**Options.**

- Rely on `adjmatrix_key` alone. Pros: simple. Cons: an unchecked assumption, and wrong if the household file and the matrices ever disagree.
- Read the key files and treat them as the authority, with assertions. Pros: the matrix-to-household link is explicit and checked in every village; costs almost nothing. Cons: slightly more code.
- Join the take-up file on an ID. Not possible: the file has no ID column, so it must be matched by row order, supported by indirect checks.

**What I decided.** Read the key files and use them as the authority. For each village, `load_base_table` orders the household file by the key file, so row i of every matrix is row i of the base table. It asserts that the key file and the household file contain exactly the same households and that `adjmatrix_key` equals the row position. The household file joins to the individual file on `(village, hhid)`. The take-up file is matched by row order. The leader file has an ID column, asserted equal to the row position, and a flag, asserted equal to the household file's `leader`.

**The 9 villages with gaps in household numbers, in detail.** Each village numbers its households (`HHnum_in_village`), and `hhid` is built from that number: `hhid` = 1000 × village + household number, in every row of the data. In 9 villages a few numbers were never used. No household is missing: the skipped numbers appear in none of the files (not the household file, not the key files, not the matrices), so they are gaps in BCDJ's numbering, for a reason that is not documented. The skipped numbers are:

- Village 1: 182 households, numbered 1 to 183; number 11 is skipped.
- Village 3: 292 households, numbered 1 to 294; numbers 126 and 293 are skipped.
- Village 4: 239 households, numbered 1 to 241; numbers 40 and 177 are skipped.
- Village 6: 114 households, numbered 1 to 115; number 102 is skipped.
- Village 20: 156 households, numbered 1 to 158; numbers 130 and 131 are skipped.
- Village 21: 202 households, numbered 1 to 205; numbers 198, 199 and 201 are skipped.
- Village 23: 254 households, numbered 1 to 256; numbers 203 and 227 are skipped.
- Village 45: 221 households, numbered 1 to 223; numbers 122 and 126 are skipped.
- Village 71: 298 households, numbered 1 to 299; number 22 is skipped.

Why it matters: the matrices, the take-up file and the leader file count rows 1 to n with no gaps. So after a skipped number, a household's number and its row position differ. In village 1:

- Matrix row 10 is household number 10 (`hhid` 1010).
- Matrix row 11 is household number 12 (`hhid` 1012), because number 11 does not exist.
- Matrix row 12 is household number 13 (`hhid` 1013), and so on to the end of the village.

If the household number had been used as the row position, every household after a gap would have been given the next household's ties, leader status and take-up. In village 1 that is about 170 of 182 households, and the last household (number 183) would point past the 182 rows.

How it is handled: nothing is dropped or filled in; the household number is simply never used as a row position. (1) `load_base_table` reads the key file, which lists the household number of each matrix row in order (for village 1: ..., 10, 12, 13, ...), and orders the household file by that list, so row 11 of the base table is household number 12. (2) It asserts that `adjmatrix_key` equals the row position, 1 to n. `adjmatrix_key` is the row position, which is why the first build, which sorted by `adjmatrix_key`, was also correct. (3) Take-up is matched by row order, and the leader file's ID column is asserted to equal the row position, so both use the gap-free numbering the matrices use. (4) All other joins use `hhid`, which is unique, so the gaps do not affect them. In all 9 villages, the leader file's IDs and flags match and BCDJ's covariate file matches rooms and beds in 100% of rows, which confirms the rows line up there too.

**Basis.** The data release README (`datav4.0/README.pdf`) lists the key files without explaining them. Checks run: the key files equal `HHnum_in_village` in all 43 villages; the leader file's ID column equals `adjmatrix_key` in all 43, including the 9 gap villages; take-up row counts equal household counts; and the non-leader take-up rate matches BCDJ's village table to about 5e-6 in all 43 villages. That last check supports, but does not prove, that take-up lines up row by row; the full evidence for the take-up match is in the next entry. After the change, the rebuilt data is identical to the earlier build. No literature used.

### Checking that take-up lines up with the right household (the outcome has no ID)

**The problem.** Take-up is the outcome, so it matters more than any other join. If even part of it were attached to the wrong households, every result would be wrong, and nothing downstream would show it. The take-up file for each village (`MF{v}.csv`, in `Matlab Replication/India Networks/`) is one 0/1 value per line, with no household ID. It can only be matched by row order: line i is assumed to belong to the household in row i of that village's network matrices, which is row i of the base table. This cannot be proven from the take-up file itself. The question is how much evidence supports the row-order match, and what to do about the rest.

**Options.**

- Accept the row-order match with no further checks. Pros: no work. Cons: the outcome would rest on an untested assumption.
- Accept the row-order match, but test it against every related file that does carry information we can compare, and record what remains unprovable. Pros: turns an assumption into a well-supported, documented match; the checks run every time the notebooks run. Cons: still not a proof; a little more code.
- Find a take-up variable keyed by household ID. Pros: would prove the match row by row. Cons: the README describes one, but it is not in our copy of the data (see below), so this means finding another release of the data.

**What I decided.** Keep the row-order match, and add the checks to the notebooks (notebook 01, section "Does take-up line up with the right household?") and to this log, in detail. The village-48 file quirk and the missing take-up dummy are recorded as open questions.

**The evidence, and what each check shows.**

1. Row counts. Every take-up file has exactly as many lines as its village has households, in all 43 villages. Asserted in `load_base_table`. This rules out missing or extra lines, but not a reshuffled order.
2. The leader file. `HHhasALeader{v}.csv` sits in the same folder, follows the same row convention, and does have an ID column. In all 43 villages, its IDs equal the row positions (1 to n) and its leader flags equal the `leader` flag in `household_characteristics.dta`, row by row. Asserted in `load_base_table`. Leaders are 12% of households and scattered through each village, so a reshuffled order would almost certainly break this. It shows the files in this folder follow the base table's order.
3. BCDJ's covariate file. `hhcovariates{v}.csv` also sits in the same folder, has no ID column, and follows the same row convention as the take-up file. According to the data README, its first two columns are rooms and beds. Notebook 01 compares them with the base table's `room_no` and `bed_no` in every row of every village (function `covariate_file_check` in `helpers.py`). In 42 of the 43 villages, rooms and beds match in 100% of rows. As a control, the same comparison with the file shifted down one row matches only 33.5% of rows on average for rooms (at most 44.8% in any village) and 45.8% for beds (at most 69.5%). So a 100% match is not something an unrelated or misaligned order would produce. The one exception is village 48; see the next entry.
4. BCDJ's own code. `Matlab Replication/GMMDiffusion/Main_models_1_3.m` loads `MF{v}.csv`, `HHhasALeader{v}.csv`, `inGiant{v}.csv`, `hhcovariates{v}.csv` and the adjacency matrices, and uses them together by row position, with no ID join. For example, it computes each village's take-up rate as the mean of take-up over non-leaders using the leader file's flags. So the authors' own published estimates rely on the same row-order convention used here.
5. Village take-up rates. Non-leader take-up computed from our base table matches BCDJ's published village rates (`cross_sectional.dta`, column `mf`) to within 5e-6 in all 43 villages. This checks the outcome against the leader flags at the village level. It would fail if take-up and leader status were misaligned in a way that changes the non-leader rate, but it cannot detect a reshuffle among non-leaders.

**What remains unprovable.** Checks 2 to 4 show that the files in BCDJ's Matlab folder follow one row convention, and that this convention matches our base table. They do not rule out an error that affects only the take-up files and none of their sibling files. That is unlikely, because the take-up files were produced alongside the leader and covariate files and used together with them by the authors, but it cannot be excluded without a take-up variable keyed by household ID.

**Basis.** The data release README (`datav4.0/README.pdf`), BCDJ's replication code (`Main_models_1_3.m`), and the checks above, all run in notebook 01. No literature used.

### BCDJ's covariate file for village 48 has a different column layout

**The problem.** In the cross-check above, village 48 is the only village whose covariate file (`hhcovariates48.csv`) does not match the base table on rooms: rooms match in only 8.8% of rows and the second column matches beds in only 18.1%. At first this looked like village 48's rows might be misaligned, which would also put its take-up in doubt.

**What the inspection showed.** The file's columns are laid out differently from every other village's. Its first column equals the base table's beds in 100% of rows (45.9% when shifted by one row, so the match is not chance). Its second column only takes values 1 to 3, so it is neither rooms nor beds. The base table's rooms match none of the file's six columns (8.8%, 22.0%, 14.8%, 25.3%, 1.6% and 3.3% of rows). So the problem is the column layout of BCDJ's village-48 covariate file, not the row order. Village 48's rows line up like every other village's, and its take-up can be trusted on the same evidence as the other 42.

**Options.**

- Treat village 48 as aligned, based on the 100% beds match, and record the quirk. Pros: consistent with the evidence; keeps the village. Cons: the match rests on one variable instead of two.
- Drop village 48. Pros: removes any doubt. Cons: loses 182 households and a village (cluster) when the evidence says its rows are aligned.

**What I decided.** Record the quirk in detail, and keep village 48 (your instruction was to add the check and the quirk to the notebooks and the log; no change to the sample was asked for). Notebook 01 asserts that village 48 is the only village failing the rooms-and-beds check, and that its first column still matches beds 100% while the shifted comparison does not. If either stops holding, the notebook stops with an error.

**Does it affect our dataset?** No. Our rooms and beds come from `household_characteristics.dta`, not from `hhcovariates{v}.csv`, and we do not use BCDJ's covariate files for anything except this check. It may matter to anyone who uses BCDJ's covariate files directly, which BCDJ's own model code does.

**Basis.** The checks in notebook 01, section "Check B". No literature used.

### The take-up variable described in the README is missing

**The problem.** The data release README (`datav4.0/README.pdf`, section 3.4) says `household_characteristics.dta` "has demographic information about a household's home (roof type, number of rooms, latrine type, etc.) and a dummy that indicates whether anyone in the household became a microfinance client". A dummy in that file would be keyed by `hhid`, so it would prove the take-up match household by household. Our copy of the file has 19 columns (village, adjmatrix_key, HHnum_in_village, hhid, hohreligion, castesubcaste, rooftype1 to rooftype5, rooftypeoth, room_no, bed_no, electricity, latrine, ownrent, hhSurveyed, leader), and none of them is a take-up dummy.

**Options.**

- Use the take-up files with the row-order checks above. Pros: possible now; well supported. Cons: not a proof.
- Look for a release of the data that contains the dummy (the paper says the data are public on the Social Networks and Microfinance project page; the J-PAL Dataverse also hosts the data), then compare it with `MF{v}.csv` row by row. Pros: would settle the question. Cons: not yet done; the other release may differ in other ways.

**What I decided.** Record it as an open question and keep using the take-up files with the checks. Notebook 01 lists every column of the household file and asserts that none looks like a take-up variable, so the notebook flags it if a file with the dummy is ever dropped in, and the comparison can then be added.

**Basis.** The data release README and the column list of `household_characteristics.dta`. No literature used.

### File format for the saved data, and the base table

**The problem.** The notebooks pass data to each other and to the modelling stage through saved files. A starting table is also needed with exactly one row per household (keys, take-up outcome, leader and survey flags) that every other table is joined onto and checked against. I first called that table the "spine" and saved everything as parquet without asking you.

**Options.**

- Parquet only. Pros: keeps column types, small and fast, exact numbers. Cons: needs pandas or similar to open; cannot be inspected in Excel or Sheets.
- CSV only. Pros: opens anywhere (Excel, Sheets, Stata, a text editor); easy to share. Cons: loses column types, larger and slower, numbers stored as text.
- Both for the modelling files. Pros: convenient for sharing and fast for Python. Cons: two copies to keep in sync (the notebooks write both together, and a check confirmed they match exactly).

**What I decided.** Each modelling file (`primary_nonleaders_43`, `primary_surveyed_only`, `features_full`) is saved as both parquet and CSV. The intermediate files stay parquet only. The starting table is called the "base table" (`base_table.parquet`, notebook `01_load_base_table`), not "spine".

**Basis.** Your instructions. No literature used.

## Small details I filled in, for your review

I made these choices inside your decisions; you have not confirmed them.

- Households with no ties get 0 for all neighbor-based features, with a flag `nbr_has_ties`. This flag is identical to the combined-layer reachability flag in the primary sample (correlation 1.0), because the same 455 households have no ties and no path to a leader.
- One household has a blank latrine value; it was set to UNKNOWN (1 household).
- "Similar" on wealth proxies means the same roof type, the same electricity category, and the mean absolute difference in rooms and beds between a household and its neighbors.
- Caste similarity is the share of neighbors with the same caste among neighbors whose caste is known, and is defined only when the household and at least one neighbor have a known caste (`nbr_caste_defined`).
- Roof type uses the five 0/1 roof columns as they come in the file.
- The leaders-within-k counts exclude the household itself.
- Eigenvector centrality is the leading eigenvector scaled to a maximum of 1; in a village with unconnected parts it concentrates on the largest connected part.
- The survey flag `surveyed` is a feature (part of your network-basis choice).
- Religion is one 0/1 column per category.
- The primary sample contains no column that is constant. The rarest are the UNKNOWN columns for latrine (1 household), electricity (3) and own/rent (5), and Christianity (8). They are kept, not dropped.
- Final matrix: 225 feature columns for 8,441 rows (p/n about 0.027). Own position 104, relation to leaders 78, household covariates 24, neighborhood composition 11, caste 6, survey flags 2.

## Deferred for later

- Peer take-up features (decision needs more thinking).
- Individual-level covariates beyond caste (age, education, savings, self-help groups, work), and how to aggregate respondents to a household.
- Double lasso, any focal leader variable, and causal methods.
- Diffusion centrality, which needs the paper's spread rate and number of steps.
- Group lasso (one group per categorical variable), and group-level importance.
- Placebo tests with fake leader sets; conditional logit on household pairs; group lasso over channels.

## Open questions

- Why 6 villages (10, 28, 37, 41, 66, 77) have take-up files but are not in BCDJ's 43; whether they entered later.
- What the `andRelationships` layer is, and why it is nearly empty and the wrong size.
- Whether a release of the data exists with the take-up dummy that the README describes in `household_characteristics.dta`. It would be keyed by `hhid` and would prove the take-up match household by household (see "The take-up variable described in the README is missing").
- Why BCDJ's covariate file for village 48 (`hhcovariates48.csv`) has a different column layout from the other 42 villages (first column is beds, rooms appear in no column). It does not affect our data, but it may affect BCDJ's own model code (see "BCDJ's covariate file for village 48 has a different column layout").
- How survey eligibility worked. The BCDJ supplement was summarized by a search snippet as saying a household was eligible for the individual survey if it had a woman aged 18 to 50 (unverified; the paper PDF in the folder says program eligibility is women aged 18 to 57). If eligibility depended on that, "surveyed" is not random, and the standard sampled-network corrections would not apply.
- Whether to apply Chandrasekhar and Lewis's analytic degree correction, as BCDJ did, or to compare against the surveyed-only file only.
- The paper's diffusion-centrality parameters, if diffusion centrality is added later.
- How sensitive results are to the fixed distance of 10.
- Which of the literature claims here, marked as search-summary only, hold up when the papers are read in full.
- How the paper text was obtained: I extracted text from `diffusion_microfinance.pdf` with a script that drops spacing, so exact wording and page references are not verified.

## What I learned from the paper (BCDJ PDF in the folder, text extracted by script)

- Ties were symmetrized: two households are neighbors if at least one mentions the other in response to any network question. Direction is lost.
- Only about 50% of households answered the network questions. A census covered all households, including roofing and amenities (and GPS coordinates, which are not in the files used here).
- The 43 villages are those where BSS introduced the program; 32 other villages in the survey had no program in the study window.
- Leaders are chosen by BSS (teachers, self-help-group leaders and so on), about 12% of households, taking up at about 25% against 18.5% overall.
- The authors applied Chandrasekhar and Lewis's analytic corrections for key network statistics under random sampling.
- The network data cover thirteen dimensions of relationship.

## References

Papers read in part (text extracted by script):
- Banerjee, A., Chandrasekhar, A. G., Duflo, E., Jackson, M. O. (2013). The Diffusion of Microfinance. Science 341. File: `final_project/diffusion_microfinance.pdf` (working-paper version). Also `datav4.0/README.pdf`.

Papers known only from search summaries (verify before citing):
- Roberts et al. (2017), first author's initials not verified. Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography 40(8): 913-929.
- Josse, J., Chen, J. M., Prost, N., Varoquaux, G., Scornet, E. On the consistency of supervised learning with missing values. arXiv 1902.06931; Statistical Papers (2024).
- Groenwold, R. H. H., White, I. R., Donders, A. R. T., Carpenter, J. R., Altman, D. G., Moons, K. G. M. (2012). Missing covariate data in clinical research: when and when not to use the missing-indicator method for analysis. CMAJ 184(11). https://www.cmaj.ca/content/184/11/1265
- Chandrasekhar, A. G., Lewis, R. Econometrics of Sampled Networks. Working paper. https://stanford.edu/~arungc/CL.pdf
- Beaman, L., BenYishay, A., Magruder, J., Mobarak, A. M. (2021). Can Network Theory-Based Targeting Increase Technology Adoption? American Economic Review 111(6).
- Shalizi, C. R., Thomas, A. C. (2011). Homophily and Contagion Are Generically Confounded in Observational Social Network Studies. Sociological Methods & Research 40(2).
- Jackson, M. O., Rodriguez-Barraquer, T., Tan, X. (2012). Social Capital and Social Quilts: Network Patterns of Favor Exchange. American Economic Review 102(5).
- "Lasso with categorical predictors", escholarship.org/content/qt40b200z6 (authors and year not verified).
