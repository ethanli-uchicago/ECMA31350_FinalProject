# Write-up outline: the data and the key data decisions (2–3 pages)

**Rule for this outline:** whenever literature bears on including or excluding a feature, say so, even if the link is tangential. Each "Lit" bullet gives:
- the paper
- what it found, with the page, section or table
- how it bears on the decision:
  - **supports**
  - **qualifies** (supports with a caveat)
  - **contradicts**
  - **tangential** (related, but not about this decision)

When no paper was used, the bullet says so.

**Sources:**
- BCDJ Science (2013): article pages 1236498-1/-2; supplement cited by its printed page numbers ("supp.").
- Our numbers: `processed/features_full.parquet`, as last built.
- Full quotes: `literature_notes.md` and `data_treatment_decision_log.md`.

The section order is my suggestion.

---

## 1. Where the data come from
- **The study:** Banerjee, Chandrasekhar, Duflo and Jackson (2013), "The Diffusion of Microfinance," *Science* 341. The lender is Bharatha Swamukti Samsthe (BSS).
- **The villages:** 75 villages BSS planned to enter, in five districts of Karnataka (p. 1236498-1).
  - They are a median 46 km apart, "far enough from each other that we can regard them as independent systems" (p. 1236498-1).
  - Before BSS they had "almost no exposure to microfinance institutions" (p. 1236498-1).
- **2006 baseline, six months before entry** (p. 1236498-1):
  - a village questionnaire
  - a **full census of every household** (demographics, GPS, roof, latrine, electricity)
  - a detailed **individual survey of a subsample**
- **How the subsample was drawn:** "Respondents were randomly selected, and we stratified sampling by religion and geographic sublocation" (p. 1236498-2).
  - It covered "about 46% of all households per village."
  - Eligibility: households with women aged 18–57 (article p. 1236498-2) or 18–50 (supp. p. 2). The versions differ; note it.
  - Small non-Hindu groups were fully sampled. Hindu households were grouped by GPS location, with 50% drawn from each group (supp. p. 2).
- **Network module:** 12 dimensions (p. 1236498-2; supp. p. 3):
  - visits to the respondent's home, and homes the respondent visits
  - kin
  - non-relatives they socialize with
  - medical advice
  - borrowing and lending money
  - borrowing and lending goods (kerosene, rice)
  - getting and giving advice
  - going to temple together
- **BCDJ's network:** the union of the 12 dimensions, collapsed to households. Two households are linked if any members are linked on any dimension; the network is undirected and self-loops are removed (supp. p. 3).
- **Entry and take-up:** BSS started in 2007 and had entered 43 villages by early 2011. "Our analyses focus on the 43 villages in which BSS introduced its program." BSS administrative data on who joined was matched to the survey (p. 1236498-2).
- **Leaders:** BSS's entry points, invited to an information meeting and asked to spread the word (p. 1236498-1/-2).
  - They are teachers, self-help-group leaders and shopkeepers (74% of leaders), plus doctors, pujaris/elders and political leaders (supp. p. 3).
  - "Network distance to these leaders therefore offers a proxy for access to information" (p. 1236498-1).
- **What BCDJ study:** a village-level question, the village non-leader take-up rate against leaders' centrality (supp. p. 4). They never predict a single household's take-up. That is our gap.

## 2. What we have, the question, headline numbers
- **The release:** `datav4.0`. Per village it has:
  - 12 channel matrices
  - a combined layer
  - an `andRelationships` file
  - a household file, an individual file, leader flags and take-up files
- **Our question:** which network features predict *household* take-up, judged by accuracy in villages the model never saw.
  - Lit: Shalizi and Thomas (2011), abstract and §1, p. 3. Homophily and contagion are "generically confounded," and a trait "can still act as a strong predictor" with zero causal effect.
  - Bearing: **supports** framing the project as prediction, not causation.
- **Numbers, 43 villages:**
  - **9,598 households.** Villages have 114–356 households, mean 223.2. BCDJ: "average of 223," supp. p. 4.
  - **Surveyed:** 4,414 (46.0%; 36.5%–54.0% by village). BCDJ: "about 46%."
  - **Leaders:** 1,157 (12.1%). BCDJ: "12%," supp. p. 4.
  - **Take-up:** 18.2% overall, 23.6% for leaders and 17.5% for non-leaders.
  - **Village take-up among non-leaders:** 6.8%–43.8%, SD 8.4 pp. BCDJ: "18.5% … standard deviation of 8.4%," supp. p. 4.
  - **Surveyed households' mean degree:** 14.97. BCDJ: "almost 15," supp. p. 5.
  - **Combined network:** 44,367 ties.
- **Point to make:** the rebuilt data reproduce BCDJ's published descriptive statistics.

## 3. Decision 1: the sampling problem
- **The problem:** 46% of households were surveyed. Unsurveyed households appear only when a surveyed household names them.
  - Lit: BCDJ supp. p. 5 calls this "star subgraph sampling." Chandrasekhar and Lewis (C&L, 2016), §2.1.1, p. 7 give the definition.
- **Evidence (non-leaders):**
  - Mean degree is 14.4 for surveyed households and 4.1 for unsurveyed ones.
  - All 455 households with no ties are unsurveyed.
  - 1,462 of the 1,472 unknown castes are unsurveyed households.
  - Take-up is 19.0% for surveyed and 16.3% for unsurveyed non-leaders.
- **Lit, C&L:**
  - Bias exists even under random sampling, "of unclear sign and magnitude" (p. 40). The mean bias is 63% at one-third sampling (p. 2).
  - Surveyed degree is exact: "no mismeasurement for d_i with i ∈ S" (fn. 38, p. 33). One fix is to "use only i ∈ S" (p. 14). **Supports** surveyed rows.
  - "Better off using the full sample … rather than restricting to just the sampled nodes" (p. 14). **Supports** measuring positions on the whole graph.
  - Sampling makes paths look longer and can "shatter" the network into islands (p. 16). This explains the 455 isolates.
  - In these villages, correction moves household eigenvector centrality from 5.5 to 6.6 pp (pp. 36–37).
- **Lit, BCDJ:** degree "only using surveyed households" (supp. p. 5), and C&L corrections applied (NBER draft §2.3, p. 9). **Supports.**
- **Lit, data README §3:** households were "randomly sampled and stratified by religion and geographic sub-region." **Supports** treating surveyed households as representative.
- **Options:**
  - All non-leaders (8,441).
  - Surveyed non-leaders, with positions on the whole network.
  - Surveyed-only subgraph, which loses about half the ties.
- **Decided:** the main sample is surveyed non-leaders, with positions on the whole village network. All non-leaders are the comparison.
- **Effect on the sample:**
  - **3,800 households**, 45% of non-leaders.
  - **Take-up 18.97%.**
  - 34–143 households per village, median 85.
  - Village take-up 7.1%–42.9%.
  - Everyone has ties and a path to a leader.
  - Unknown caste drops to 10 households.
  - Base-rate Brier score is 0.1538, against 0.1444 for the comparison sample.
- **Excluded: the C&L corrections.**
  - Lit: C&L say the corrections are "typically limited to network-level regressions" (p. 3), and that eigenvector and betweenness "do not permit easy … corrections" (p. 21).
  - Bearing: **qualifies** our choice. Skipping the corrections is defensible for prediction, but the paper does not endorse it.
- **Excluded: a `surveyed` flag in the main sample.** It is constant there.
  - Lit: C&L never propose a flag. A flag can shift the level for unsurveyed households but can't change their slopes.
  - Bearing: **tangential.** It is a reason the old all-non-leader design was weaker.

## 4. Decision 2: leaders excluded as rows
- **Numbers:** leaders are 12.1% of households and take up at 23.6%, against 17.5% for non-leaders.
- **Decided:** drop leaders as rows, and keep them as reference points for the leader features.
- Lit: BCDJ supp. p. 4, fn. 1: "Participation is measured as a percentage of non-leader households." Leaders are the injection points (p. 1236498-2). **Supports.**
- Distance to a leader is 0 for leaders themselves, so the feature is degenerate for them. This is our reasoning.

## 5. Decision 3: 43 villages, not 49
- **The problem:** take-up files exist for 49 villages.
  - The extra six are villages 10, 28, 37, 41, 66 and 77.
  - Their take-up is 7%–13%.
  - Nothing documents them.
- **Decided:** use the 43 villages.
  - Lit: BCDJ p. 1236498-2, "focus on the 43 villages in which BSS introduced its program." **Supports.** The paper says nothing about the six.

## 6. Decision 4: network layers
- **Check:** the combined layer equals the union of the 12 channels, 44,367 ties with no differences.
  - Lit: BCDJ supp. p. 3, the union construction. **Supports** reading the combined layer as BCDJ's network.
- **Before 2026-12-07: all 12 channels alongside the combined layer.** (Superseded by the decision below.)
  - Lit: Chandrasekhar, Chaudhary, Golub and Jackson, "Multiplexing" (2025), Table 1. Advice-layer seed centrality gives 6.410 (p = 0.010), against 1.110 (p = 0.529) for the union. The union adds nothing after the layers (Table 3, p = 0.884). **Strongly supports** channels and suggests the combined layer is redundant. It is village-level, with a different sample and outcome.
  - Lit: DeFord and Pauls (2017), §2.1, p. 6: aggregation "can obscure" layer effects. But §4, p. 25: single layers miss that the aggregate has far fewer components. This supported keeping both; for the 2026-12-07 decision to drop the combined layer it **partly contradicts** (see below).
  - Lit: DeFord and Pauls §1, p. 3: the 12 layers are "all … quite sparse." **Tangential.** It explains the many zeros.
- **Redundancy caveat:** combined features are partly predictable from their 12 channel versions. R² is 0.89 for degree, 0.52 for leader distance and 0.24 for clustering.
  - Lit: Zou and Hastie (2005), §1: lasso picks one of a correlated group "and does not care which." **Qualifies.** Don't read lasso zeros as "irrelevant"; prefer elastic net.
  - Lit: Strobl et al. (2008), §3: forest importance of correlated predictors is "highly overestimated." **Qualifies** how we read importance.
- **Excluded: `andRelationships`.** It has 244 ties in 75 villages, the wrong matrix size (183 × 183 for 182 households), and no definition in the README.
  - Lit: BCDJ lists 12 dimensions (p. 1236498-2). The NBER draft says "thirteen." Neither describes this file. **Supports** excluding it.
- **Not built: a household multiplexing score.**
  - Lit: Multiplexing Table 4: overlap across layers impedes diffusion (−0.039, p = 0.022). **Suggests** a possible feature; not decided.
- **Caveat:** the file names don't match BCDJ's list one-to-one. There is no "help decision" on BCDJ's list, and kerosene/rice is probably "borrow/lend goods."
- **Decided 2026-12-07: the models use the 12 channels only for own position and leader ties.** The combined layer is dropped from those two blocks.
  - **Why:**
    - The question is which *type* of tie, and which type of tie to a leader, predicts take-up. A combined-layer column can't answer that.
    - The combined leader bins barely vary in the main sample (86.5% at 1 step; see section 10b).
  - **Neighborhood features stay on "tied on any channel."** They describe who a household's contacts are, not a type of tie.
  - **The combined columns stay in the data files,** and the old run with them is kept for comparison.
  - Lit: Multiplexing, Table 3. The union adds nothing once the layers are in (marginal p = 0.884). **Supports.**
  - Lit: DeFord and Pauls (2017), §4, p. 25: "the aggregate network has many fewer components." **Partly contradicts.** Single channels miss overall connectivity, and the channels explain combined clustering and leader distance only partly (R² 0.24 and 0.52). Keeping the neighborhood features on the any-channel network retains some of what the union captures.
  - Lit: Zou and Hastie (2005), §1. Removing a partly redundant union-based copy (combined features have R² 0.24–0.89 on their channel versions) makes lasso selections easier to read. **Supports.**
  - Lit: BCDJ supp. p. 3: BCDJ use only the union. **Tangential.** Our position features are no longer BCDJ's network, so comparisons with their numbers are looser.

## 7. Decision 5: lining up the files
- **The problem:** the matrices have no labels, and the take-up files have no IDs.
- **Matrix rows:** matched to households via BCDJ's key files and `adjmatrix_key` (README §3), with checks.
  - 9 villages have gaps in household numbering. Matching on the household number would misassign about 170 of 182 households in village 1.
- **Take-up:** matched by row order. Checks:
  - Row counts match in all 43 villages.
  - Leader-file IDs and flags match row by row.
  - BCDJ's covariate file matches rooms and beds in 100% of rows in 42 villages. Shifted one row, about 34%–46% match. Village 48 matches beds 100%; its column layout differs.
  - BCDJ's Matlab code uses the same row order.
  - Village non-leader take-up matches BCDJ's published rates to within 5e-6.
- **Lit:** none. These are data checks.
- **Caveat:** the README's household take-up dummy is missing from our copy, so the match is well supported, not proven.

## 8. Decision 6: the features, with literature for each inclusion and exclusion
**Raw vs. computed:**
- **Raw:** religion, caste, roof type, rooms, beds, electricity, latrine, own/rent. These give 24 household and 6 caste columns.
- **Computed:** everything network-based, built for 13 layers (combined plus 12 channels).
- **Used by the models (since 2026-12-07):** 235 features for 3,800 rows. The 16 combined-layer own-position and leader columns are left out (section 6). The built file has 251.

**8a. Feature groups**
- **Included: own position and relation to leaders.**
  - Lit: BCDJ Science Table 3 (43 villages). Leaders' diffusion centrality is 0.022 (s.e. 0.007) and communication centrality 0.766 (0.335). Going from the 10th to the 90th percentile of diffusion centrality adds 10.7 pp of take-up. **Supports**, but it is village-level and about leaders; household prediction goes beyond it.
  - Lit: Beaman et al. (2021), p. 5: complex-contagion seeding gives a "56% greater likelihood" that someone else adopts. **Supports** relating households to the first-informed (Malawi, randomized seeds).
- **Included: neighborhood composition.** See 8d.
- **Excluded: village summaries** (size, density). There are only 43 distinct values, so a model could recognize villages.
  - Lit: C&L fn. 5, p. 4: treating villages as draws from one distribution "can lead to misleading results." C&L p. 35: "allowing for heterogeneity is essential." **Tangential/indirect support.** It is about network formation, not prediction.
  - Lit: Roberts et al. (2017), abstract: ignoring structure in CV gives "serious underestimation of predictive error." **Supports** using village ID only to group folds.

**8b. Own-position measures (8 measures × 12 channels = 96 columns in the models; 104 built, including the combined layer)**
- **Degree:**
  - Lit: BCDJ Table 3: leaders' degree is −0.005 (0.006), not significant. **Tangential**, leaders and village-level.
  - Lit: Banerjee et al. (2019), Table 7, p. 32: "Degree is insignificant" for predicting who is nominated as a spreader. **Tangential**, a different outcome.
  - Lit: C&L fn. 38, p. 33: degree is exact for surveyed households. **Supports** its reliability in our main sample.
- **Eigenvector centrality:**
  - Lit: BCDJ supp. Table S3: 1.721 (0.954) when entered alone. NBER draft Table 3: 1.634 (0.904). **Supports.**
  - Lit: Banerjee et al. (2019), p. 32: eigenvector is "hard to distinguish" from diffusion centrality. **Supports** it as a stand-in for diffusion centrality.
  - Lit: C&L p. 21: no easy correction for sampling; correction raises the effect from 5.5 to 6.6 pp (p. 37). **Qualifies**: measured with bias.
- **Betweenness:**
  - Lit: BCDJ Table S3: 3.824 (1.086) when entered alone; with all measures together, only diffusion or communication centrality stays significant. **Supports, with an overlap warning.**
  - Lit: C&L p. 21: no easy correction. **Qualifies.**
- **Clustering:**
  - Lit: Centola (2010), p. 1196: with the same degree, behavior reached 53.77% of clustered networks against 38.26% of random ones. **Supports** clustering alongside degree. The setting is an online experiment.
  - Lit: BCDJ supp. p. 5: village clustering is 26%. **Tangential**, descriptive.
- **Harmonic closeness and 2-step reach:**
  - Lit: no paper tests these at the household level. BCDJ supp. p. 5: "small worlds," average path length 2.8. **Tangential**: most households are close, so variation is small.
  - Lit: C&L p. 16: sampling makes paths look longer. **Qualifies**: these measures are biased by sampling.
- **k-core and average neighbor degree:**
  - Lit: no paper used. Say so.

**8c. Relation to leaders (8 columns × 12 channels = 96 in the models; 104 built)**
- **Steps to the nearest leader:**
  - Lit: BCDJ p. 1236498-1: "Network distance to these leaders … proxy for access to information." **Supports.**
  - Lit: BCDJ NBER draft §5.4.1 uses "minimum distance to leader" as a model moment. Table A-3: households farther from leaders have lower degree and centrality. **Supports and warns of overlap** with own position.
  - Lit: C&L p. 37: household regressions use inverse distance to the first-informed, moving from 1.6 to 3.4 when corrected. **Supports** the feature and suggests inverse distance as a robustness check.
- **Leaders within 1, 2 and 3 steps** (counting sources):
  - Lit: Beaman et al. (2021), pp. 26–27. Tied to two seeds instead of one: +8.4 pp heard of the technique (p = 0.02). Adoption was 3.9 against 1.2 pp, not significant (p = 0.16). The authors call it "suggestive – but not conclusive." **Supports**; their seeds were randomized.
  - Lit: Centola (2010), Fig. 3: a second signal raises adoption (P < 0.001), a third less, further signals none. **Supports.**
  - Lit: BCDJ Table 1. The information model, with exposure through many paths, beats the distance model. **Indirect support.**
- **Share of neighbors who are leaders:**
  - Lit: Beaman et al. use the number of seeds a farmer is tied to. **Supports** (the closest analogue).
- **Excluded: diffusion centrality.**
  - Lit: BCDJ Eq. 5 and Table 3. DC = Σ_{t≤T}(qg)^t·1, with q = 1/first eigenvalue and T ≈ 6.6 trimesters. It is their headline predictor. **Contradicts** leaving it out, for their village-level question.
  - Lit: Banerjee et al. (2019), §3.1.2, p. 22. DC is proportional to degree at T = 1 and approaches eigenvector centrality as T → ∞. **Qualifies**: we include both endpoints. The leader-based DC is not covered.

**8d. Neighborhood composition (11 columns; neighbor = tied on any channel, kept when the combined layer was dropped elsewhere)**
- **Included: similarity on religion and caste.**
  - Lit: McPherson et al. (2001), p. 415. Homophily is strongest on race/ethnicity, then age, religion, and so on. p. 425: religious homophily appears "in all societies with religious diversity." **Supports.** Caste is the closest analogue to ethnicity; the review is US-based and never mentions caste.
  - Lit: McPherson p. 419 on baseline homophily. **Qualifies**: "share same caste" partly reflects caste group sizes in the village.
- **Included: similarity on wealth proxies** (roof, electricity, rooms, beds).
  - Lit: McPherson. **Weaker support.**
  - Lit: BCDJ NBER draft placebo uses tile roofs, a wealth proxy correlated across neighbors. **Supports** that wealth is patterned across ties.
- **Included: neighbors' average rooms, beds and electricity.**
  - Lit: none chosen for these. I picked them; say so. The tile-roof placebo above is **tangential** support.
- **Reading all similarity features:**
  - Lit: Shalizi and Thomas (2011), §3.1, p. 15: "Social type is an indirect cue to network neighborhood, and accordingly predicts choices." **Qualifies**: they predict, but are not causal.
  - Lit: BCDJ Science names homophily as the main threat to identification. **Tangential.**
- **Excluded: similarity on survey status.** It reflects survey design, not social ties. No paper.
- **Excluded: geographic neighbors.** No GPS is in the files.
  - Lit: Beaman et al. fn. 4, p. 6: physical proximity is "not a good proxy for social connections."
  - Lit: Multiplexing p. 3: geography is "nearly orthogonal" to the layers.
  - Lit: Banerjee et al. (2019), p. 32: geographic centrality does not predict nomination.
  - Bearing: **supports** using network neighbors. None of them says geography is useless as an extra predictor.
- **Neighborhood stays on "tied on any channel," not per channel.** Built that way as my choice; kept as is by your decision on 2026-12-07. The Multiplexing paper would argue for per-channel versions (**tangential**).

**8e. Excluded: neighbors' take-up (peer take-up)**
- Lit: BCDJ Table 1: "An informed household is not more likely to participate if its informed friends participate" (λ = −0.200, s.e. 0.146). **Supports** exclusion.
- Lit: Manski (1993; 1991 WP §2, p. 6): with the group-average outcome as a regressor, inference "remains problematic." **Supports** if read causally; silent on prediction.
- Lit: Shalizi and Thomas (2011): contagion is confounded with homophily. **Supports.**
- Lit: Centola (2010), Fig. 3: reinforcement from adopting contacts. **Contradicts.** Peer take-up could predict well.
- Also: it uses other households' outcomes, measured at the same time. Flagged as needing more thought.

**8f. Excluded for now: individual-level covariates** (age, education, savings, self-help groups)
- Lit: searched; no study settles head-of-household versus household-average values. Say "no literature found."
- Lit: BCDJ asked no explicit financial questions, "so as to not prime the villagers" (p. 1236498-2). **Tangential**: it explains why there is no income or credit variable.

## 9. Decision 7: steps to the nearest leader as categories
- **The problem:** distance was coded as a number, with no path = 10, an arbitrary value, and equal effect per step.
- **Decided:** bins for 1 step, 2 steps, 3+ steps and no path, as one 0/1 column each, per layer.
- **Counts (main sample, combined layer):** 3,287 at 1 step, 508 at 2, 5 at 3+, and 0 with no path.
  - Channels have real no-path mass: temple company 3,257 (86%) and medical 167.
  - Exact-step dummies would be near-empty: temple company has 2, 2 and 1 households at 7, 8 and 9 steps.
- **Per channel (what the models now use), share of main-sample households at 1 step / with no path:**
  - visit-go 66% / 0.1%; visit-come 65% / 0.1%; non-relatives 67% / 0.3%
  - borrow money 61% / 0.5%; lend money 53% / 1.2%; kerosene/rice go 54% / 0.7%; kerosene/rice come 52% / 0.8%
  - medical help 52% / 4.4%
  - help decision 51% / 6.1%; give advice 43% / 10.4%
  - relatives 37% / 17.4%
  - temple company 8% / 85.7%
  - So the per-channel bins vary far more than the combined ones. That is part of why the combined layer was dropped (section 6).
- **Lit:**
  - C&L p. 14 code no path as ∞, and p. 37 uses inverse distance, so no path = 0. **Tangential**: a different coding. It confirms "no path" needs special handling, and inverse distance is an alternative.
  - C&L p. 16: no-path cases can be sampling artifacts. **Tangential.** In the main sample the combined layer has none.
  - No paper chose the bins. Say they follow the counts.

## 10. Decision 8: missing values, caste, cleaning, encoding
- **Caste:**
  - **The problem:** caste is blank for 29.8% of households. In 14 villages almost no one has it, so "unknown" mostly marks a village.
  - **Decided:**
    - fill from the individual survey, head first
    - mark the rest UNKNOWN
    - add the flag `caste_from_individual`
  - Lit: Josse et al. (2024), Thm. 3, §4.2: constant or UNKNOWN filling plus a mask is consistent for prediction. §5.4: for linear models, adding indicators "changes almost nothing." **Qualifies**: strong support for trees, weak for lasso. Filling from a second source is not imputation, which the paper doesn't cover.
  - Lit: Groenwold et al. (2012): the missing-indicator method gives biased effects in non-randomized studies. **Tangential**: don't read coefficients on filled variables as effects.
  - Lit: McPherson (2001). **Supports keeping caste** rather than dropping it.
- **Cleaning:**
  - own/rent invalid codes → UNKNOWN
  - 3 blank electricity values → UNKNOWN
  - 1 blank latrine → UNKNOWN (my choice)
  - rooms and beds capped at the 99.5th percentile (8 and 7)
  - Lit: none. These are data-cleaning choices.
- **Encoding:** one 0/1 column for every category.
  - Lit: Huang and Montoya (2020), p. 16: lasso "heavily depend[s]" on the coding. pp. 14–15: all-k dummies don't fix this. p. 26: trees are unaffected. **Qualifies.** It is an undergraduate paper.
  - Lit: Yuan and Lin (2006), p. 51: the lasso solution "depends on how the factors are orthonormalized." Group lasso fixes it. **Qualifies.**
  - Lit: Zou and Hastie (2005), Lemma 2: lasso may not be unique with exactly dependent columns; elastic net is. **Qualifies.**
- **Standardization:** inside each training fold. No paper; standard practice.

## 10b. Features of the sample that shape the methods
Each point is a fact about the main sample (3,800 surveyed non-leaders) and the method or feature choice it drove.

- **Almost everyone is very close to a leader.**
  - Facts:
    - In the combined network, 86.5% of households are 1 step from a leader, 13.4% are 2 steps, 5 households are 3+, and none has no path.
    - The median household has 2 leaders as direct contacts, and 64% have 2 or more.
    - The median household has 14 leaders within 2 steps, out of about 27 leaders in a typical village (1,157 leaders across 43 villages).
    - All non-leaders, surveyed or not, look different: 61.6% at 1 step and 5.4% with no path. The difference comes from the unsurveyed households.
  - Consequences:
    - A combined-layer distance to a leader can't separate takers from non-takers: almost nobody lacks access.
    - This drove dropping the combined layer from the leader features (section 6).
    - It also explains why leader ties may add little, and is a substantive point in itself: in small-world villages (BCDJ supp. p. 5, average path length 2.8), access to the information source is close to universal.
  - Lit: BCDJ p. 1236498-1, distance to leaders as "a proxy for access to information." **Supports** reading saturation as near-universal access.
  - Lit: C&L p. 16: sampling makes paths look longer. **Tangential.** For surveyed households, distances are measured with their own ties, so they are less inflated.
- **No isolates, and several constant columns.**
  - Facts: every household in the main sample has ties. `surveyed`, `hh_latrine_UNKNOWN` and `nbr_has_ties` are constant, and 10 more columns differ from their most common value in fewer than 20 households.
  - Consequence: constant columns are dropped inside each training fold. The `surveyed` flag, which was needed in the all-non-leader sample, plays no role here.
  - Lit: none; mechanical.
- **Small villages, so the scores are noisy.**
  - Facts: 34–143 sampled households per village (median 85), and 5 folds of about 8–9 villages each (666–897 households per fold).
  - Consequences:
    - Scores move about 0.001 with the fold assignment alone.
    - Comparisons are made fold by fold on the same villages, and no p-values are reported.
  - Lit: Bengio and Grandvalet (2004), p. 1094: paired differences on the same splits. **Supports.**
- **Much of the predictable variation is between villages.**
  - Facts: village take-up ranges from 7.1% to 42.9%. Predicting each household's own village rate (an oracle, not a model) gives Brier 0.1453, against 0.1538 for the base rate.
  - Consequences:
    - Folds hold out whole villages, and no village-level features are used, so the models can't use village identity. They can use only the part of village differences that household features carry (see the next point).
    - The oracle is shown as a reference line, and results are read as within-village prediction.
  - Lit: Roberts et al. (2017), abstract. **Supports** village-grouped folds.
  - Lit: BCDJ Table 3: their network results are village-level. **Supports** reading our results as a different, within-village question.
- **Leader counts partly encode the village.**
  - Fact: villages have about 27 leaders on average (1,157 across 43), and the number varies, so "leaders within k steps" rises with how many leaders a village has, not only with the household's position.
  - Consequence: leader-tie features can carry some village-level information into held-out villages. That is legitimate for prediction, but it means a gain from leader ties is not purely about the household's own position.
  - Lit: BCDJ supp. Table S2: leaders' average centrality is explained by village characteristics such as the number of households. **Tangential.**
- **How the survey sample was drawn.**
  - Facts: only households with an eligible woman were surveyed (women 18–57 in the article, 18–50 in the supplement). Small non-Hindu groups were fully sampled, while Hindu households were sampled at 50% within GPS groups (supp. p. 2).
  - Consequences: the main sample's religion mix differs from the census, which bears on the religion and caste features. Results generalize to eligible households, not to all households.
  - Lit: BCDJ p. 1236498-2 and supp. p. 2. **Qualifies** how far the results generalize.
- **Take-up is uncommon (18.97%).**
  - Fact: predicting "no one takes up" is already 81% accurate.
  - Consequence: models are scored on the Brier score and log loss, not accuracy.
  - Lit: Gneiting and Raftery (2007), p. 363: accuracy is "neither differentiable nor strictly convex." **Supports.**
- **Many features for the rows: p/n = 235/3,800 ≈ 0.06,** many of them correlated (e.g. visit-go and visit-come).
  - Consequence: penalized models (lasso, elastic net) and trees, not plain logit.
  - Lit: Zou and Hastie (2005): use elastic net with correlated features. **Supports.**
- **Sparse channels.**
  - Facts: in the temple-company channel, 66% of households have no tie and 86% have no path to a leader. Relatives: 17% no path.
  - Consequences: the "no path" bin is informative in some channels and empty in others. Sparse-channel features are often near-constant.
  - Lit: DeFord and Pauls (2017), §1, p. 3: the layers are "all … quite sparse." **Supports.**
- **Unsurveyed households still count as contacts and paths.**
  - Fact: positions are measured on the whole village network, which includes the 54% of households never surveyed.
  - Consequence: own degree is exact for main-sample households (C&L fn. 38, p. 33), but paths and centralities still run through under-measured households.
  - Lit: C&L p. 14 and p. 40. **Qualifies** every path-based feature.
- **Caste is now nearly complete:** only 10 households are UNKNOWN. The caste-filling decision matters much less in the main sample.

## 11. Closing paragraph (optional)
- **Final data:**
  - 3,800 surveyed non-leader households in 43 villages
  - take-up 18.97%
- **235 features used by the models:**
  - 192 network (96 own position and 96 leader ties, over 12 channels)
  - 11 neighborhood
  - 30 household and caste
  - 2 flags
- **Folds:** grouped by village, so accuracy means predicting take-up in a new village (Roberts et al. 2017).
- **Comparison sample:** 8,441 non-leaders.
