# Decision Log

Project: Microfinance Diffusion: Network Features and Household Take-up (ML in Econ final project). Data: Banerjee, Chandrasekhar, Duflo and Jackson (BCDJ 2013), `final_project/datav4.0/`. Built by notebooks 01 to 04 in `final_project/notebooks/`.

This log replaces an earlier version that recorded choices you had not made. Every "What I decided" line below is your decision. Anything I filled in myself is listed at the end, under "Small details I filled in, for your review". All numbers come from the notebooks as last run.

How literature is cited. Each Basis section names the exact paper and quotes what it found, with page, section or table numbers. It then says how that bears on the decision: it **supports** it, **qualifies** it (supports it with a condition), **contradicts** it, or is **silent** on it. It also says where the paper's setting differs from ours. The papers were read in full in December 2026 unless marked otherwise. The fuller notes, with every quote, are in `literature_notes.md` (Notion: "Part 5c. Literature notes").

Two BCDJ versions are cited:
- **BCDJ NBER draft:** the PDF in the folder, `final_project/diffusion_microfinance.pdf`. It is NBER Working Paper 17743 (January 2012), an earlier draft, not the published article.
- **BCDJ Science (2013):** the published article and its supplement, read online.

An earlier version of this log called the folder PDF the 2013 paper and relied on search summaries for several papers. Those claims have been checked against the papers and corrected here.

### Which households are the rows (the sample)

**The problem.** The data has 9,598 households in the 43 villages. 1,157 of them (12.1%) are "leaders": people the microfinance bank (BSS) chose to inform first, such as teachers and self-help-group leaders. Leaders took up microfinance at 23.6%, against 17.5% for everyone else. Leaders were told about the program directly, while other households mostly heard through the network. So the question "which network features predict take-up?" has a different answer for the two groups.

**Options.**
- Non-leaders only (8,441 households, take-up 17.5%). Pros: matches the sample BCDJ analyze, so results are comparable with the paper; answers "who takes up after hearing through the network"; leader-based features stay well defined for every row. Cons: drops 12% of households.
- All households (9,598, take-up 18.2%). Pros: more rows; lets a model learn the leader effect. Cons: the leader flag would likely dominate a penalized model and crowd out the network features; distance-to-leader features are degenerate for leaders (distance 0); direct contact and diffusion get blended.

**What I decided.** Non-leader households in the 43 villages (8,441 rows). All households stays available as a filter on the `leader` column in `features_full.parquet`.

**Revised 2026-12-05.** Leaders are still excluded, but the main sample is now the *surveyed* non-leaders (3,800 rows), and all 8,441 non-leaders become the comparison file. See the next entry.

**Basis.** BCDJ Science (2013) and its supplement.
- **What it found:** leaders are "teachers, leaders of self-help groups, and shopkeepers," plus "doctors, pujaris/elders, or political/community/organization leaders" (supplement p. 3). "12% of households have a member designated as a leader" and "One quarter of leaders participate" (supplement p. 4). BCDJ's model treats leaders as the households that were informed first and studies how take-up spreads from them to everyone else.
- **How this bears on the decision:** it supports it. Leaders are a different kind of household: chosen by the bank, told directly, and taking up at a different rate. So "which network features predict take-up after hearing through the network" is a question about non-leaders. Our numbers match: 12.1% of households are leaders, and leaders take up at 23.6%.
- **No other literature was used.**

### Main sample: surveyed non-leaders (decided 2026-12-05)

**The problem.** All 8,441 non-leaders used to be the main sample. Unsurveyed households (55% of them) appear in the network only because surveyed households named them, so their positions are measured badly. Their mean combined degree is 4.1, against 14.4 for surveyed households, and all 455 households with no ties are unsurveyed. The `surveyed` flag can shift the level for these households, but in linear models it can't change how degree or centrality relate to take-up for them (see "Where network position is measured"). Their caste is also mostly unknown: 1,462 of the 1,472 UNKNOWN castes among non-leaders belong to unsurveyed households.

**Options.**
- **Keep all non-leaders as the main sample (8,441).** Pros: twice the rows; every household has an outcome. Cons: features for half the rows are artifacts of who was surveyed; results blend real network effects with survey design.
- **Surveyed non-leaders as the main sample (3,800), all non-leaders as the comparison.** Pros: own ties, covariates and caste are measured for every row (caste UNKNOWN falls to 10 households); no household lacks a path to a leader in the combined layer. Cons: fewer than half the rows, and fewer than 100 households in some villages (34–143 per village), so held-out scores are noisier.
- **Surveyed only, with positions recomputed on the surveyed-only subgraph.** Pros: no unsurveyed households anywhere. Cons: drops about half the ties and paths, so positions are distorted the other way.

**What I decided.** Your decision: surveyed non-leaders are the main sample (`main_surveyed_nonleaders`, 3,800 rows, take-up 18.97%). Network positions are still measured on the whole village web, so unsurveyed households still count as contacts and paths. All non-leaders (`all_nonleaders`, 8,441) are the comparison file.

**Basis.**
- **Chandrasekhar and Lewis (2016 version):**
  - Surveyed households' degree is measured without error ("there is no mismeasurement for d_i with i ∈ S", footnote 38, p. 33), and one fix for sampling bias is to "use only i ∈ S" (p. 14). That supports restricting the rows to surveyed households.
  - "One is better off using the full sample … rather than restricting to just the sampled nodes" (p. 14). That supports keeping the whole web for measuring positions, which is what you chose.
- **BCDJ Science supplement (p. 5):** "the average degree estimates are computed only using surveyed households." Supports using surveyed households where ties matter.
- **Data README §3:** households for the detailed survey "were randomly sampled and stratified by religion and geographic sub-region." So surveyed households are a designed random sample within each village, not a self-selected group. This supports reading results on them as representative of non-leaders, up to the stratification.
- **Note:** `surveyed` is now constant in the main sample. It stays in the file and is flagged in the dictionary; the models drop constant columns automatically.

### Which villages

**The problem.** Take-up files exist for 49 villages, but the BCDJ paper analyzes 43. The paper says the 43 are the villages where BSS actually started operating (the other 32 villages in the survey got no program in the study window). Six villages have take-up files but are not in the 43: villages 10, 28, 37, 41, 66 and 77. Their take-up is 7% to 13%, below the 17.5% average. Neither the README nor the paper explains these six. My unverified guess is that BSS entered them later, so they had less time for take-up.

**Options.**
- 43 villages only. Pros: matches the paper; avoids villages whose outcomes may not be comparable. Cons: loses six villages (about 1,020 households).
- 49 villages with the six flagged. Pros: more villages, which helps because the village is the unit of dependence. Cons: their take-up may reflect shorter exposure, so mixing them in could mislead.
- Leave unresolved. Pros: no work. Cons: the files stay unused with no explanation.

**What I decided.** Exclude the six villages and log it as open (see Open questions).

**Basis.** BCDJ NBER draft (folder PDF; text extracted by script, so the wording is not checked page by page).
- **What it says:** "Our analyses below focus on the 43 villages in which BSS introduced the program." Science Table 3 also has n = 43 villages.
- **How this bears on the decision:** it supports restricting to the 43. It is silent on the six extra villages.
- **The data README** (`datav4.0/README.pdf`) lists an `MF##` file per village but does not say which villages these are.
- **No other literature.**

### What the analysis is for (prediction first)

**The problem.** The original project plan had a causal-flavored track: use double lasso to estimate how much take-up moves with leader proximity. You said leader centrality is not the main goal. You want to see which network features predict take-up in general.

**Options.**
- Prediction first, causal methods later. Pros: no need to pick one focal variable now; the dataset can serve lasso, elastic net and random forest equally; avoids causal claims the data cannot support (leaders were picked by the bank, and a one-time network snapshot cannot separate influence from similarity). Cons: no valid confidence intervals for individual features.
- Build a focal variable for double lasso now. Pros: keeps the inference track alive. Cons: forces choices (which measure of leader proximity, which parameters) you did not want to make yet.

**What I decided.** Prediction first. Double lasso, any focal leader variable, and causal methods are deferred.

**Basis.** Your reasoning, plus one paper used as a caution: Shalizi and Thomas (2011), "Homophily and Contagion Are Generically Confounded in Observational Social Network Studies", Sociological Methods & Research 40(2): 211–239 (full text, arXiv version 3).
- **What it found:** homophily, contagion and covariate effects are "generically … confounded with each other. Distinguishing them from one another requires strong assumptions" (abstract). Also: "even when the true causal effect of the homophilous trait is zero, the trait can still act as a strong predictor of the outcome" (§1, p. 3).
- **How this bears on the decision:** it supports putting prediction first. From one snapshot of a network, influence cannot be separated from similarity without strong assumptions. A prediction exercise does not need that separation, but its results cannot be read as influence.

### Where network position is measured (the survey problem)

**The problem.** A household's network position means things like how many ties it has and how many steps it is from everyone else. Only about 46% of the 9,598 households were surveyed about their ties. The others appear in the network only because a surveyed household named them. In the primary sample, surveyed households have on average 14.4 ties and unsurveyed ones 4.1. Part of that gap is mechanical, not real. 455 households (5.4%) have no ties at all, and all 455 are unsurveyed. Every household has a take-up value, and every household gets a computed position.

**Options.**
- Measure positions on the whole village web (all households, surveyed or not). Pros: all 8,441 households keep a position. Cons: unsurveyed households look less connected because nobody surveyed them, so position partly proxies for "was surveyed".
- Measure positions only on the web among surveyed households. Pros: ties are measured consistently, with no survey artifact. Cons: unsurveyed households would have no position, so usable rows fall to about 3,800, and the graph is much thinner.
- Both. Pros: shows how much the artifact matters. Cons: more files to track.

**What I decided.** Whole village web, plus a survey-status flag (`surveyed`) as a feature, plus a surveyed-only comparison file. The comparison file contains the 3,800 surveyed households among the non-leader rows, with their positions still measured on the whole web (you chose this version over building a second network).

**Revised 2026-12-05.** The surveyed-only file is now the main sample, and all non-leaders are the comparison (see "Main sample: surveyed non-leaders"). Positions are still measured on the whole web.

**Basis.** Chandrasekhar and Lewis, "Econometrics of Sampled Networks" (working paper, version of 21 November 2016, full text).

What it found:
- **Our design is their "star subgraph":** surveyed households "can name their social connections, not only to other m−1 surveyed nodes, but connections to anyone from the list of n nodes" (§2.1.1, p. 7).
- **Its analysis assumes surveyed households are randomly chosen** (p. 7), extended to missing-at-random samples (footnote 9).
- **Bias exists even then:** "Even when nodes are selected randomly, the partial sampling induces non-classical measurement error … of unclear sign and magnitude" (p. 40). At a one-third sampling rate the mean bias in household-level regressions is 63% (p. 2).
- **Degree:** surveyed households' degree is measured correctly ("there is no mismeasurement for d_i with i ∈ S", footnote 38, p. 33). The fix is to "use only i ∈ S or with the full sample transform the estimate by 1−(1−ψ)²" (p. 14).
- **Whole web over surveyed-only:** "one is better off using the full sample and estimating and eliminating bias, rather than restricting to just the sampled nodes" (p. 14).
- **Limits of the corrections:** they are "typically limited to network-level regressions" (p. 3). Eigenvector centrality and betweenness "do not permit easy analytical examination nor corrections" (p. 21).
- **Applied to these same 43 villages (≈46% sampled):** correcting moves household eigenvector centrality from 5.5 to 6.6 percentage points, and inverse distance to the first-informed from 1.6 to 3.4 (pp. 36–37).

How this bears on the decision: it **qualifies** it.
- It supports measuring on the whole web rather than restricting to surveyed households.
- It also says unsurveyed households' measures are biased, and it never proposes a "surveyed" flag. In lasso, elastic net or ridge, a 0/1 flag can shift the level for unsurveyed households but cannot change the slope of degree for them. That would need flag-by-feature interactions (flagged below). A random forest can learn those interactions itself.
- Its corrections aim at correct coefficients, not prediction, and mostly at village-level regressions. So not applying them is defensible for prediction, but that is a choice, not something the paper endorses.
- The sign flip it reports for a peer effect (p. 37) shows that answers can change with how the sample is handled. That is a reason to report the surveyed-only comparison.

BCDJ:
- **NBER draft:** "We apply analytic corrections proposed in [Chandrasekhar and Lewis]" (§2.3, p. 9).
- **Science supplement (p. 5):** "the average degree estimates are computed only using surveyed households."
- **Bearing:** BCDJ handled the problem by correcting and by using surveyed households only for degree. They did not use a flag.

### Which network layers (and why one is excluded)

**The problem.** The data has 12 separate relationship networks ("channels": borrow money, lend money, give advice, help with a decision, kerosene or rice go and come, visit go and come, medical help, temple company, relatives, non-relatives), a combined network that merges them, and a layer called `andRelationships`. The BCDJ NBER draft mentions 13 dimensions of relationships and the Science article lists 12 questions; neither matches 12 channels plus the combined layer plus `andRelationships`. `andRelationships` has 244 ties in total across all 75 villages, and its matrices are not the size of the household list (183 by 183 for a village with 182 households).

**Options.**
- Combined layer only (14 network columns). Pros: fast to build and read. Cons: hides which kind of tie matters.
- Combined layer plus all 12 channels. Pros: lets you ask which kind of tie predicts take-up. Cons: 182 network columns, many correlated.
- Also include `andRelationships`. Pros: uses all the data. Cons: nearly empty and misaligned, so rows could be silently wrong.

**What I decided.** Combined layer plus all 12 channels. `andRelationships` is excluded.

**Basis.** The data README (`datav4.0/README.pdf`) lists `adj_andRelationships` files but does not define them.

BCDJ:
- **NBER draft:** speaks of "thirteen dimensions."
- **Science article (p. 1236498-2):** lists 12: visit-come, visit-go, kin, nonrelatives socialized with, medical advice, borrow money, lend money, borrow goods, lend goods, gets advice, gives advice, temple. Its supplement says the network is the union of these, at the household level (supplement p. 3).
- **How this bears on the decision:** neither version describes anything that matches `andRelationships`, which supports excluding it. The Science list also does not line up exactly with the public file names: it has no "help decision", and it has "borrow goods" and "lend goods", which may correspond to the kerosene/rice files. Which file is which question is not documented (see Open questions).

Considered but not used: Jackson, Rodriguez-Barraquer and Tan (2012), "Social Capital and Social Quilts: Network Patterns of Favor Exchange", American Economic Review 102(5). Not read; known from a search summary only. It suggested a "share of ties backed by a mutual friend" feature, which you did not select. It played no part in the decision.

### Which feature groups

**The problem.** The Notion plan listed several groups of features. You said you were unsure and asked for a literature check, then picked a subset.

**Options.** Own network position; relation to leaders; neighborhood composition; village-level summaries (size, density and so on). Village summaries have only 43 distinct values with 43 villages, so a flexible model can use them to recognize villages. Peer take-up is a separate decision below.

**What I decided.** Own position, relation to leaders, and neighborhood composition. No village-summary columns.

**Basis.**

BCDJ Science (2013).
- **What it found:** village take-up is higher when the leaders are more central. In Table 3 (43 villages), leaders' diffusion centrality is 0.022 (s.e. 0.007) and communication centrality 0.766 (0.335). Leaders' degree is –0.005 (0.006), not significant. In supplement Table S3, eigenvector centrality alone is 1.721 (0.954) and betweenness alone 3.824 (1.086). Moving leaders' diffusion centrality from the 10th to the 90th percentile raises participation by 10.7 percentage points.
- **How this bears on the decision:** it supports including network position and relation to leaders. The setting differs, though: BCDJ ask which *leader sets* make a *village* take up more. They never predict an individual household's take-up from its own position, so our household-level groups go beyond what they test.

Beaman, BenYishay, Magruder and Mobarak (2021), "Can Network Theory-Based Targeting Increase Technology Adoption?", American Economic Review 111(6) (full text of the authors' January 2021 version).
- **What it found:** in 200 Malawi villages, seeding chosen for complex contagion (people need ties to at least two informed farmers) gives "a 56% greater likelihood (p < 0.01) that at least one person other than the seeds adopts" (p. 5).
- **How this bears on the decision:** it supports a group that relates each household to the first-informed households. The setting is an agricultural technique with randomized seeds.

Chandrasekhar and Lewis (2016 version, full text).
- **What it found:** "Treating them as draws from the same distribution can lead to misleading results" (footnote 5, p. 4). This is said about estimating a network-formation model across villages, not about prediction.
- **How this bears on the decision:** it indirectly supports not adding village summaries, because villages differ in ways a few summaries do not capture.
- **Leaving out village summaries:** with 43 villages there are only 43 distinct values, which a flexible model can use to recognize villages. That is our own reasoning, not the paper's.

### Which measures of own network position

**The problem.** "Position" can be measured many ways, and they overlap.

**Options (you could pick any bundle).**
- Number of ties and reach: degree (number of ties), 2-step reach (people within two ties), average degree of neighbors. Pro: simple. Con: correlated with each other.
- Importance in the web: eigenvector centrality (being tied to well-connected people) and k-core (membership in a densely connected core). Pro: captures being near the center. Con: eigenvector centrality concentrates on the largest connected group in a village.
- Closeness and brokerage: harmonic closeness (how few steps to everyone, defined even when parts of the village are unconnected) and betweenness (how often a household lies on shortest paths between others). Pro: access and bridging. Con: betweenness is expensive to compute and small for most households.
- Local clustering: share of a household's contacts who are also tied to each other. Pro: closed friend groups versus spread-out ties. Con: set to 0 for households with fewer than two ties.

**What I decided.** All four bundles: degree, 2-step reach, average neighbor degree, eigenvector, k-core, harmonic closeness, betweenness and clustering, for the combined layer and each of the 12 channels (104 columns).

**Basis.** No paper says which household measures to include for predicting take-up. Three papers bear on parts of the choice.

Banerjee, Chandrasekhar, Duflo and Jackson (2019), "Using Gossips to Spread Information", Review of Economic Studies (full text).
- **What it found:** they use degree and eigenvector centrality as individual-level predictors of who is nominated as a good spreader. "Degree is insignificant," and "Eigenvector centrality is quite correlated with diffusion centrality … and hard to distinguish from it" (Table 7, p. 32). Diffusion centrality "approaches eigenvector centrality" as the number of steps grows (§3.1.2, p. 22).
- **How this bears on the decision:** it supports including eigenvector centrality, which also stands in for diffusion centrality (see the leader entry). It does not test k-core, harmonic closeness or betweenness.

BCDJ Science supplement.
- **What it found:** taken one at a time, leaders' eigenvector centrality and betweenness both predict village take-up (Table S3, Panel C). Once all measures enter together, only diffusion or communication centrality stays significant.
- **How this bears on the decision:** it supports including these measures, and warns that they overlap.
- **Setting:** village level, leaders only.

Centola (2010), "The Spread of Behavior in an Online Social Network Experiment", Science 329 (full text).
- **What it found:** with "the exact same number of neighbors," behavior "reached 53.77% of the clustered networks, whereas only 38.26% … in the random networks" (p. 1196).
- **How this bears on the decision:** it supports including clustering alongside degree, because spread differs with clustering when degree is held fixed.
- **Setting:** an online, anonymous, low-cost behavior.

### Which features relate a household to leaders

**The problem.** Leaders are the bank's starting points, so distance to leaders is the natural link between the network and take-up. BCDJ's own headline measure is "diffusion centrality", which needs a chosen spread rate and a number of steps. I could not find those two choices in the paper text.

**Options.**
- Simple counts and distances only. Pros: no unverifiable parameters; easy to explain; the counts speak to the repeated-exposure idea (several sources matter). Cons: leaves out BCDJ's own measure.
- Add diffusion centrality at several step counts. Pros: closest to the paper. Cons: the spread rate is my guess until the paper's details are checked; the copies for different step counts are almost perfectly correlated.

**What I decided.** Simple counts and distances only: nearest-leader distance, a 0/1 flag for whether any leader can be reached, the number of leaders within 1, 2 and 3 steps (the number of distinct leader sources), and the share of a household's neighbors who are leaders. No diffusion centrality (78 columns across the 13 layers).

**Revised 2026-12-05.** The nearest-leader distance and the reachable flag are replaced by four 0/1 categories (1 step, 2 steps, 3 or more steps, no path). That makes 8 columns per layer, 104 in total. See "Steps to the nearest leader as categories" below.

**Basis.**

Beaman et al. (2021) (full text, authors' version). Counting leader sources.
- **What it found:** "Complex contagion is a diffusion process in which technology only diffuses when individuals are connected to at least two knowledgeable farmers" (p. 4). The data "are more consistent with the patterns generated by a complex (rather than simple) learning environment" (§5.2, p. 24).
- **Their key individual-level variable is the number of seeds a farmer is tied to (one versus two):** farmers tied to two seeds are 8.4 percentage points more likely to have heard of the technique (p = 0.02). Adoption is 3.9 against 1.2 percentage points, but "we cannot statistically reject" the difference (p = 0.16) (§5.4, pp. 26–27). The authors call the evidence "suggestive – but not conclusive" (p. 6).
- **How this bears on the decision:** it supports counting leaders within 1, 2 and 3 steps rather than only the distance to the nearest leader. Their regressor is essentially our "leaders within 1 step", and they also use "within path length 2 of at least one seed."
- **Caveats:** their seeds were randomized, while BSS leaders were chosen by a rule. The adoption result is not significant.

Centola (2010) (full text). Counting sources.
- **What it found:** people were "significantly more likely to adopt after receiving a second signal than after receiving only one (P < 0.001)" (Fig. 3).
- **How this bears on the decision:** it supports counting sources of exposure.
- **Setting:** an online experiment.

BCDJ Science (2013). Diffusion centrality.
- **What it found:** diffusion centrality is defined as DC(g; q, T) = Σ_{t=1..T} (qg)^t · 1 (Eq. 5), with "q: the inverse of the first eigenvalue" and "T to the number of trimesters … (6.6 on average)." It is their headline predictor (Table 3).
- **How this bears on the decision:** it **contradicts** leaving diffusion centrality out, as far as BCDJ's own question goes. Their question is which leader sets make a village take up more, while ours is household-level prediction.
- **Correction:** an earlier version of this log said the parameters could not be found. They were missing only from the NBER draft in the folder, which has no diffusion centrality at all. With the Science parameters it could now be computed (flagged for discussion).

Banerjee et al. (2019) (full text). Diffusion centrality.
- **What it found:** "if T = 1, then diffusion centrality is proportional to (out) degree centrality … if T tends to ∞ … [it] approaches eigenvector centrality" (§3.1.2, p. 22). "Eigenvector centrality is quite correlated with diffusion centrality … and hard to distinguish from it" (p. 32).
- **How this bears on the decision:** it **qualifies** leaving diffusion centrality out. Our features already include degree and eigenvector centrality, the two ends of DC, so much of what DC measures is covered. The leader-based version of DC is not.

### What neighbors look like, and similarity to neighbors

**The problem.** Households tied to similar households might adopt alike, and neighbors' circumstances might matter. The literature warns that this can predict adoption through similarity alone, without any influence.

**Options.** Neighbors' average characteristics; the share of neighbors similar to the household on religion, on wealth proxies (roof type, rooms, beds, electricity), on caste, or on survey status. Caste is blank for many households (see the caste entry). Survey status is a survey-design variable, not a social similarity.

**What I decided.** Similarity to neighbors on religion, wealth proxies and caste. Not similarity on survey status. (Correction: an earlier version of this entry also listed, as your decision, the neighbor averages and the use of the combined layer. You did not choose those; they are now under "Small details I filled in". Which network defines a neighbor is part of the entry "Combined layer versus separate channels".)

**Neighbors are network neighbors, not geographic ones.** A household's neighbors are the households it is tied to in the combined layer (tied on any of the 12 relationship questions). The census collected GPS coordinates (BCDJ paper), but no coordinates are in the files we have (the 19 columns of `household_characteristics.dta`, and no file in `datav4.0` mentions GPS or latitude), so geographic neighbors cannot be built.

**Basis.**

McPherson, Smith-Lovin and Cook (2001), "Birds of a Feather: Homophily in Social Networks", Annual Review of Sociology 27: 415–444 (full text).
- **What it found:** "Homophily in race and ethnicity creates the strongest divides in our personal environments, with age, religion, education, occupation, and gender following in roughly that order" (p. 415). Religious homophily appears "in all societies with religious diversity" (p. 425). They separate baseline homophily, which comes from how large each group is, from homophily beyond that (p. 419).
- **How this bears on the decision:** it supports similarity on religion and on caste, the closest analogue to ethnicity and ascribed status. It gives weaker support to wealth proxies.
- **Caveats:** the review is mostly about the United States, and caste is not mentioned. Because of baseline homophily, "share of neighbors of the same caste" partly reflects the caste mix of the village (flagged).

Shalizi and Thomas (2011) (full text).
- **What it found:** "Social type is an indirect cue to network neighborhood, and accordingly predicts choices" (§3.1, p. 15). A trait "can still act as a strong predictor of the outcome" even when its causal effect is zero (§1, p. 3).
- **How this bears on the decision:** it **qualifies** it. Similarity features are legitimate predictors, but a high importance for, say, same-caste share cannot be read as caste causing take-up. It may stand in for network position plus diffusion.

BCDJ Science (2013).
- **What it says:** homophily is named as the main threat to identifying diffusion ("homophily … or correlated unobserved stimuli"). The NBER draft's placebo test uses tile roofs, a wealth proxy correlated across neighbors.
- **How this bears on the decision:** it supports that similarity on wealth proxies is a real pattern in these villages.

The neighbor averages (rooms, beds, private electricity) were chosen by me, and no paper was used for them.

### Combined layer versus separate channels (redundancy)

**The problem.** The combined layer (`allVillageRelationships`) is exactly the union of the 12 channels: two households are tied in it if they are tied on at least one channel. I checked this in all 43 villages: the combined matrix equals "tied on at least one channel" for every pair (44,367 combined ties, no differences). The position and leader features exist for the combined layer and for each channel, so the question is whether keeping both is redundant. The 11 neighbor features use only the combined layer, which I chose without asking you.

The redundancy is not perfect collinearity. Combined degree is not the sum of channel degrees: a pair tied on four channels adds 4 to the summed channel degrees but 1 to combined degree (the summed channel degrees average about 4 times combined degree). The other measures are not additive across layers at all. How much of each combined feature a linear fit on its 12 channel versions explains, in the primary sample (R-squared): degree 0.89, betweenness 0.77, leaders within 2 steps 0.72, eigenvector 0.71, harmonic closeness 0.71, nearest-leader distance 0.52, clustering 0.24.

What the overlap does to each model: plain logit would be unstable (not the main model). Lasso tends to keep one feature from a highly correlated group and drop the rest, more or less arbitrarily, so a lasso choosing combined degree over advice degree would say little and could change across folds; this hurts interpretation, not prediction. Elastic net tends to keep or drop correlated features together. Ridge and random forests predict fine, but importance is split across the correlated copies.

**Options.**
- Combined plus channels everywhere, and extend the neighbor features to each channel. Pros: best for prediction; consistent across feature groups; fits the multiplexing paper below. Cons: redundant columns (11 times 13 = 143 neighbor columns); lasso selections must be read with care; sparse channels give many zeros.
- Channels only, everywhere. Pros: no union-of-channels redundancy; every column names one relationship. Cons: loses the BCDJ-style network and the parts of the combined features the channels do not explain (clustering, leader distance).
- Channels plus a multiplexity measure (how many channels a household's ties span). Pros: captures what the combined layer adds. Cons: a new feature you have not reviewed.
- Keep as built: combined plus channels for position and leader features, combined only for neighbor features, and decide later.

**What I decided.** Keep as built and decide later. Flagged for discussion.

**Basis.**

Chandrasekhar, Chaudhary, Golub and Jackson, "Multiplexing in Networks and Diffusion" (arXiv 2412.11957, version 2 of October 2025; also PNAS) (full text).
- **What it did:** the data are not ours. Layer statistics come from a 2012 wave of the microfinance villages (75 villages, 89% of households sampled, 7 merged layers). The diffusion results come from the 68 villages of the 2019 cell-phone experiment, where the outcome is calls received, not microfinance.
- **Single layers against the union:** in Table 1, seeds' diffusion centrality in the advice layer predicts spread with coefficient 6.410 (p = 0.010, R² = 0.313). Kerosene/rice gives 5.466 (p = 0.022) and social 4.266 (p = 0.022). The union gives 1.110 (p = 0.529, R² = 0.110). The aggregates "all perform worse than the individual layers."
- **Combining the layers:** "a combination of the layers still provides significantly more prediction than just the advice layer" (Table 3, p. 14). Added after the layers, the union's marginal p-value is 0.884. The layers "are not simply noisy observations of a latent one-dimensional network" (p. 3).
- **Overlap hurts:** more overlap across layers impedes spread from central seeds (–0.039, p = 0.022, Table 4).

How this bears on the decision:
- It strongly supports keeping the separate channels.
- It suggests the combined layer adds little once the channels are in, without saying it does harm.
- It offers a household multiplexing score (average share of layers shared with each neighbor) as a possible extra feature, which is flagged.
- Caveats: village level, seeds' diffusion centrality, n = 68, another sample and outcome.

DeFord and Pauls (2017), "A new framework for dynamical models on multiplex networks", arXiv 1507.00695 (full text). The second author is Scott D. Pauls; an earlier version of this log wrongly said Rockmore.
- **What it found:** in the Karnataka villages there are "12 types of interaction, yielding 12 layers, all of which are quite sparse" (§1, p. 3). It says that BCDJ (2013) "aggregated the layer data into a single-layer network," and that "the dynamical effects of these layers can be obscured by either partial or complete aggregation" (§2.1, p. 6). It also says "analysis of the layers individually misses a fundamental property … the aggregate network has many fewer components" (§4, p. 25).
- **How this bears on the decision:** it supports keeping both. Merging hides channel-specific signal, while single sparse channels miss how connected the village is overall. That is why combined clustering and leader distance are poorly explained by the channels (R² 0.24 and 0.52).

BCDJ Science supplement (p. 3).
- **What it found:** "We then took the union of this, indicating that a node is linked to another node if it has any single one of these relationships."
- **How this bears on the decision:** this confirms our combined layer is BCDJ's network. They never use separate channels.

Zou and Hastie (2005), "Regularization and variable selection via the elastic net", Journal of the Royal Statistical Society Series B 67(2): 301–320 (full text of the authors' revised preprint).
- **What it found:** "If there is a group of variables among which the pairwise correlations are very high, then the lasso tends to select only one variable from the group and does not care which one is selected" (§1). Also, with highly correlated predictors, "the prediction performance of the lasso is dominated by ridge regression" (§1). The elastic net's grouping effect is that "the regression coefficients of a group of highly correlated variables tend to be equal" (§2.3, Theorem 1), and "the lasso doesn't possess the grouping effect." The theorem is for squared-error loss.
- **How this bears on the decision:** it **qualifies** keeping both. Prediction is fine, but which of combined degree and the channel degrees a lasso keeps is close to arbitrary, so a lasso zero does not mean "irrelevant." It supports preferring elastic net or ridge when the redundant block is kept.

Strobl, Boulesteix, Kneib, Augustin and Zeileis (2008), "Conditional variable importance for random forests", BMC Bioinformatics 9: 307 (full text).
- **What it found:** forest importance measures "show a bias towards correlated predictor variables." With ordinary permutation, "importance scores of the correlated predictor variables are highly overestimated," especially for small mtry (§3). The conditional version reduces this but "cannot entirely eliminate" it (§5).
- **How this bears on the decision:** keeping both does not hurt forest prediction. But the importance of every degree version will be inflated, so use conditional importance or permute each block together (flagged).

No paper says never to include both.

**Revised 2026-12-07.** Decided: the models no longer use the combined layer for own-position and leader features (see the next entry). The neighborhood features stay on the combined layer.

### Model features use the 12 channels, not the combined layer (decided 2026-12-07)

**The problem.** With both the combined layer and the 12 channels, the combined copy repeats information the channels already carry (combined degree R² 0.89 on its channel versions). The lasso then picks between copies more or less arbitrarily. More importantly for the question, a combined-layer feature can't say which *type* of tie predicts take-up, and the combined leader-distance bins are nearly constant in the main sample. The per-channel bins vary far more. Main sample, 3,800 households:

- **Combined:** 86.5% at 1 step from a leader, 13.4% at 2, 5 households at 3+, none with no path.
- **Visiting and socializing** (visit-go, visit-come, non-relatives): 65–67% at 1 step, under 0.3% no path.
- **Money and goods** (borrow, lend, kerosene/rice): 52–61% at 1 step, 0.5–1.2% no path.
- **Medical help:** 52% at 1 step, 4.4% no path.
- **Advice and decisions** (give advice, help decision): 43–51% at 1 step, 6–10% no path.
- **Relatives:** 37% at 1 step, 17% no path.
- **Temple company:** 8% at 1 step, 86% no path. 66% of households name no temple tie at all.

**Options.**
- **Keep both** (251 features). Pros: no information lost. Cons: redundant copies; no answer on tie type; near-constant combined bins.
- **Channels only for own-position and leader features; neighborhood unchanged** (235 features). Pros: every network column names a type of tie; less redundancy; leader bins with real variation. Cons: loses what only the union measures: overall connectivity, and the parts of combined clustering and leader distance the channels don't explain (R² 0.24 and 0.52).
- **Channels only everywhere,** neighborhood features rebuilt per channel (11 × 12 = 132 columns). Pros: fully consistent. Cons: a data rebuild; many near-empty columns in sparse channels.

**What I decided.** Your decision:
- Own-position and leader features use the 12 channels only, keeping the four step bins per channel.
- The neighborhood features keep "neighbor = tied on any channel" (your answer: keep as is).
- The combined columns stay in the data files, identified by `layer == "combined"` together with group `own_position` or `leader_relation` in the dictionary (the 11 neighborhood features also carry layer = combined and are kept). The modelling code leaves them out (`MF_LAYERS=channels`; `MF_LAYERS=all` restores them).

**Basis.**
- **Chandrasekhar, Chaudhary, Golub and Jackson, "Multiplexing" (arXiv 2412.11957 v2).**
  - Single layers outperform the union (Table 1: advice 6.410, p = 0.010, against the union's 1.110, p = 0.529).
  - The union adds nothing once the layers are in (Table 3, marginal p = 0.884).
  - **How this bears on the decision:** it **supports** dropping the union when the channels are kept.
  - **Where the setting differs:** village level, seeds' diffusion centrality, a different sample and outcome.
- **DeFord and Pauls (2017), §4, p. 25:** "analysis of the layers individually misses a fundamental property … the aggregate network has many fewer components."
  - **How this bears on the decision:** it **partly contradicts** the decision. Single channels miss overall connectivity, which is part of why the channels explain combined clustering and leader distance only partly. The neighborhood features keep some union information.
- **Zou and Hastie (2005), §1:** the lasso "tends to select only one variable from the group and does not care which one is selected."
  - **How this bears on the decision:** it **supports** removing a partly redundant union-based copy (combined features have R² 0.24–0.89 on their channel versions) to make the selections easier to read. Correlation among channels remains, e.g. visit-go and visit-come.
- **BCDJ Science supplement p. 3:** BCDJ use only the union.
  - **How this bears on the decision:** it is **tangential**. Our results will no longer use BCDJ's exact network for position, so comparisons with their numbers are looser.
- **The near-constant combined bins** above are our own data reason.

### How to code a household with no ties or no path to a leader

**The problem.** Among all non-leaders, 455 households (5.4%) have no ties in the combined layer, and no path to any leader. In the combined layer these are the same 455 households. A distance cannot be computed for them.

**Options.**
- Fixed large distance (10) plus a 0/1 reachable flag. Pros: simple; keeps every row; lets the penalty decide. Cons: 10 is arbitrary and distance becomes a jump.
- Village maximum distance plus 1, plus a flag. Pros: scale adapts to village size. Cons: the coded value differs across villages.
- Treat as missing, then impute plus flag. Pros: consistent with other missing data. Cons: "no path" is information, not missingness.

**What I decided.** Fixed distance of 10 plus a reachability flag.

**Basis.** No paper endorses or criticizes a fixed value plus a flag. Every finite distance in the data is below 10. One paper bears on the problem.

Chandrasekhar and Lewis (2016 version, full text).
- **What it does:** "If there is no such finite path, we put γ(i,j)=∞" (p. 14), and average path length is "the mean taken over all finite paths" (p. 15). In the Karnataka application, the household regressions use inverse distance to the first-informed households (p. 37), which turns "no path" into 0.
- **Sampling makes paths look longer and can break villages apart:** "due to sampling, paths on graphs seem longer than they truly are," and "the network can shatter, yielding 'islands' of disconnected sets" (p. 16).

How this bears on the decision: it **qualifies** it.
- Many of our "no path" households may be cut off only because of sampling. All 455 with no ties are unsurveyed.
- Inverse distance (no path = 0) is the coding this paper uses, and a natural robustness check against the fixed 10 (flagged).
- In lasso, elastic net and ridge, the value 10 enters linearly, so its arbitrary size affects the fitted slope. The flag only partly offsets this.

**Revised 2026-12-05.** Replaced for the leader distance by the categories in the next entry. Households with no ties still get 0 on the neighbor features, with `nbr_has_ties` = 0. Internally the distance matrix still codes "no path" as 10, which affects only `harmonic_closeness` (no path counts 0) and the within-k counts, where it is never counted.

### Steps to the nearest leader as categories (decided 2026-12-05)

**The problem.** Distance to the nearest leader was a number, with "no path" set to 10 plus a reachable flag. Two concerns: the 10 is arbitrary, and a number forces each extra step to have the same effect. In the main (surveyed) sample the steps look like this:

| Layer | 1 step | 2 steps | 3 | 4 | 5–9 | No path |
|---|---|---|---|---|---|---|
| Combined | 3,287 | 508 | 5 | 0 | 0 | 0 |
| Borrow money | 2,330 | 1,213 | 210 | 24 | 3 | 20 |
| Medical help | 1,993 | 1,226 | 325 | 55 | 34 | 167 |
| Temple company | 308 | 138 | 49 | 27 | 21 | 3,257 |

**Options.**
- **Keep the number plus the flag.** Pros: one slope per layer; fewest columns. On "no path" specifically, the flag's own coefficient already gives unreachable households a free level in linear models (the prediction is the flag coefficient plus 10 × the distance coefficient), and trees are unaffected by the value 10. Cons: forces equal effects per step.
- **One 0/1 column per exact step count (1, 2, …, 9, none).** Pros: most flexible. Cons: many near-empty columns, e.g. temple company has 2, 2 and 1 households at 7, 8 and 9 steps; their coefficients are noise.
- **Binned categories: 1, 2, 3 or more, no path.** Pros: no arbitrary number; lets 1 vs 2 vs 3+ steps differ; every bin has data in most layers. Cons: 4 columns per layer instead of 2, and the 3+ bin pools 3 to 9 steps.

**What I decided.** Your decision: binned categories `leader_dist_1`, `leader_dist_2`, `leader_dist_3plus`, `leader_dist_none` for each of the 13 layers, in place of `nearest_leader_dist` and `leader_reachable`. One column per category, no reference category, the same as the other categorical features (see "Encoding category variables").

**Basis.** No paper was used. The choice of bins follows the counts above. Notes:
- In the main sample `net_comb_leader_dist_none` is constant (every surveyed household reaches a leader), so the models drop it.
- `net_comb_leader_dist_1` and `net_comb_leader_dist_2` are almost exact complements in the main sample (correlation −0.994), since only 5 households are 3 or more steps away. The lasso will keep at most one of them.
- `leaders_within1` > 0 exactly when `leader_dist_1` = 1 for non-leaders, so the two overlap by construction.

### How to handle village identity

**The problem.** Households in the same village share a network and village conditions. The 43 villages differ in size and density. If a model is tested on households from villages it also trained on, it looks better than it will on a new village.

**Options.**
- Use the village ID only to group train/test splits. Pros: models cannot memorize village; all features stay household-level. Cons: raw degree is not comparable across villages of different size; village differences stay unmodeled.
- Also add within-village rank versions of key features. Pros: adds "central relative to your village". Cons: more correlated columns; no literature source recommending it.
- Also add village summary columns. Pros: lets models use village size and density. Cons: only 43 distinct values, so models can fit village identity.

**What I decided.** Village ID is used only to group train/test splits.

**Basis.**

Roberts, Bahn, Ciuti, Boyce, Elith, Guillera-Arroita, Hauenstein, Lahoz-Monfort, Schröder, Thuiller, Warton, Wintle, Hartig and Dormann (2017), "Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure", Ecography 40(8): 913–929, doi 10.1111/ecog.02881. Abstract only; the article is paywalled, so no section or page quotes.
- **What it found:** with structured data, "when performing cross-validation, these structures are regularly ignored, resulting in serious underestimation of predictive error." "Block cross-validation is nearly universally more appropriate than random cross-validation if the goal is predicting to new data." It also warns that "the blocking strategy must be carefully considered," because blocking can force extrapolation and overstate errors.
- **How this bears on the decision:** it supports grouping folds by village. Households in a village share a network and the same rollout, so random household folds would overstate accuracy.
- **What village folds estimate:** how well we predict take-up in a *new* village. That can be pessimistic for prediction within villages already seen. With 43 villages, folds may be uneven in take-up.
- **Setting:** ecology.

Chandrasekhar and Lewis (2016 version, full text).
- **What it found:** "Treating them as draws from the same distribution can lead to misleading results" (footnote 5, p. 4). Forcing one network-formation parameter on all villages gives "little reduction in bias, showing that allowing for heterogeneity is essential" (p. 35). They cluster standard errors "at the graph level in vertex-level regressions" (p. 25).
- **How this bears on the decision:** it gives indirect support. Villages differ in important ways, which is the reason for grouping by village. It says nothing about village columns in a prediction model.

No paper was found recommending within-village normalization. An earlier version of this log cited "a separate working paper" on networks with the same average degree differing in density. It was never identified and has been removed.

### How to handle missing covariates

**The problem.** Some covariate information is missing, and most of it is about which households were surveyed. This decision is the general strategy; caste, individual-level covariates and the household-file cleaning have their own entries.

**Options.**
- Fill in plus a missing-flag column, and keep a surveyed-only comparison. Pros: keeps all rows; the flag lets a model use the fact of missingness; works with lasso, elastic net and forests. Cons: filled values are guesses; covariate coefficients are not interpretable.
- Drop households with missing values. Pros: clean data. Cons: loses about half the rows and may select the sample.
- Multiple imputation. Pros: standard for inference. Cons: more complex and not needed for prediction.

**What I decided.** Fill in plus flag, and the surveyed-only comparison file.

**Basis.**

Josse, Chen, Prost, Varoquaux and Scornet, "On the consistency of supervised learning with missing values" (arXiv 1902.06931, 2024 revision; Statistical Papers 2024). Full text, read through a web tool that shortens quotes, so spot-check them before citing.

What it found:
- "Imputing with a constant prior to learning is consistent when missing values are not informative" (abstract).
- Theorem 3 (§4.2): this holds with "a universally consistent algorithm," and "the precise imputed value α does not matter." It extends to discrete variables by adding a "missing" category. "It is preferable to use the same imputation for the training and test sets."
- When missingness relates to the outcome, "good performances can only be obtained if the mask is added as input variable" (§5.2).
- For forests, "mean imputation also achieves good performances … though adding a mask helps" (§5.3).
- For linear models, "Adding the indicator matrix in the data changes almost nothing here" (§5.4).

How this bears on the decision: it **qualifies** it.
- Constant or UNKNOWN filling plus flags is the approach the paper recommends for prediction, and an UNKNOWN category is its extension to discrete variables.
- The support is strongest for the random forest and weak for lasso, elastic net and ridge, which are not "universally consistent" learners.
- Caste filled from the individual file is a second source, not imputation, and the paper does not cover it. Keeping the flag follows its advice.

Groenwold, White, Donders, Carpenter, Altman and Moons (2012), "Missing covariate data in clinical research: when and when not to use the missing-indicator method for analysis", CMAJ 184(11): 1265. Full text on PubMed Central, read through the same web tool.
- **What it found:** in randomized trials the method "will give unbiased estimates." In nonrandomized studies it "will almost always give biased results," because the estimate is "only partially adjusted for confounding." Its "use should be limited to randomized trials only." The paper never discusses prediction.
- **How this bears on the decision:** it is **silent** on the decision itself, since it is about estimating effects. It does imply that coefficients on filled-in variables and their flags must not be read as adjusted effects. An earlier version of this log said the paper endorses the method for prediction; it does not.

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

**What I decided.** Cap at the 99.5th percentile: 8 rooms and 7 beds. This changes the values for a few dozen households (40 non-leader households are at the room cap, 38 at the bed cap).

**Basis.** No literature found; a data-cleaning choice.

### Encoding category variables

**The problem.** Caste, religion, own/rent, electricity and latrine are categories and must become numbers.

**Options.** One 0/1 column per category (all of them); one column per category minus a reference; ordinal numbers where an order exists. Pros and cons: all categories is standard for lasso, elastic net and forests but adds exact redundancy for plain logit; minus a reference removes redundancy but the choice of reference changes how penalized coefficients read; ordinal needs fewer columns but assumes equal spacing and fits only some variables.

**What I decided.** One 0/1 column per category (all of them). You asked for a literature basis, otherwise this option.

**Basis.**

Huang and Montoya (2020), "Lack of Robustness of Lasso and Group Lasso with Categorical Predictors: Impact of Coding Strategy on Variable Selection and Prediction", UCLA Library Prize for Undergraduate Research, eScholarship qt40b200z6 (full text, 48 pages). This is an undergraduate paper, not peer-reviewed. It uses one wage dataset and a small simulation, with a continuous outcome.

What it found:
- "Lasso models heavily depend on the choices of coding strategies (types of coding strategies and choices of reference categories) for categorical variables" (p. 16).
- Our coding, all k dummies, is "the default method for fitting factors in lasso regression in … STATA," but "using singular design matrices does not solve the inconsistency for lasso in variable selection or prediction accuracy" (pp. 14–15).
- "Group lasso's variable selection is not affected by the coding strategy," but "coding strategies still affect the prediction accuracy of group lasso models" (pp. 20–21).
- Tree models "are unaffected by coding strategy" (p. 26).

How this bears on the decision: it **qualifies** it.
- One column per category avoids choosing a reference category, but it does not make lasso or elastic-net results independent of coding.
- Selection of whole variables needs group lasso.
- The random forest is unaffected.

Yuan and Lin (2006), "Model selection and estimation in regression with grouped variables", Journal of the Royal Statistical Society Series B 68(1): 49–67 (full text).
- **What it found:** a factor "can be expressed through a group of dummy variables" (§1, p. 49). Plain lasso selects "based on the strength of individual derived input variables rather than the strength of groups … often resulting in selecting more factors than necessary," and "the solution depends on how the factors are orthonormalized" (p. 51). "The group lasso encourages sparsity at the factor level," and the solution "does not depend on the particular sets of orthonormal contrasts" (§2, p. 53), provided each group is orthonormalized first.
- **How this bears on the decision:** it gives the formal reason lasso on dummies depends on coding, and the remedy: group lasso with orthonormalized groups (flagged for the modelling stage).

Zou and Hastie (2005) (full text, preprint).
- **What it found:** "the lasso does not even have a unique solution" when predictors are exactly dependent (Lemma 2, §2.3).
- **How this bears on the decision:** a full set of dummies sums to the intercept, so the lasso solution may not be unique. Elastic net's ridge part makes it unique.

No literature supports this coding over the alternatives. It remains a default.

### When to standardize features

**The problem.** Lasso and elastic net penalize all coefficients alike, so features must be on a common scale. If the scaling is fitted on all the data before splitting, held-out villages influence it.

**Options.** Inside each training fold at modelling time; once on the whole dataset before modelling; provide both. Pros and cons: inside each fold avoids leakage but needs scaling in the modelling code; once on everything gives a ready file but leaks mildly; both is convenient but invites using the wrong one.

**What I decided.** Inside each training fold, at modelling time. The saved data is unscaled.

**Basis.** Standard practice; no specific paper used.

### Features built from neighbors' take-up (peer take-up)

**The problem.** The share of a household's neighbors who took up microfinance uses other households' outcomes. It almost certainly predicts take-up, but you are interested in which network features predict take-up in the first place.

**Options.** Separate file, off in the main models; leave out entirely; include in the main matrix. Pros and cons: a separate file keeps the main set structural and can be switched on later, but adds a file; leaving out is simplest but gives no benchmark; including it likely gives the best raw accuracy but would swamp the structural features.

**What I decided.** Left out entirely. Flagged for later: this decision needs more thinking.

**Basis.** Your reasoning ("obviously peer take-up predicts take-up, but we are interested in the network features that predict this take-up in the first place"). Four papers bear on it, for when you return to this decision.

BCDJ Science (2013), Table 1 (full text).
- **What it found:** "participants are seven times as likely to pass information" (qP = 0.35 against qN = 0.05). "An informed household is not more likely to participate if its informed friends participate" (endorsement weight λ = –0.200, s.e. 0.146).
- **How this bears on the decision:** it supports leaving peer take-up out. In BCDJ's model, neighbors' take-up matters through who passes on information, not through endorsement. So what drives a household's take-up is its position relative to informed households, which our features measure.

Manski (1993), "Identification of Endogenous Social Effects: The Reflection Problem", Review of Economic Studies 60(3): 531–542. The published article was not read; the 1991 working paper (SSRI WP 9127) and the published abstract were.
- **What it found:** an endogenous effect exists when "the propensity of an individual to behave in some way varies with the prevalence of that behavior in some reference group" (working paper §1, pp. 1–2). With the group's average outcome as a regressor, inference "remains problematic" because that average "is not just any function of x" (§2, p. 6).
- **How this bears on the decision:** it supports leaving peer take-up out if its coefficient might be read as a peer effect. It is silent on pure prediction.
- **A practical point:** neighbors' take-up is measured at the same time as the outcome.

Shalizi and Thomas (2011) (full text).
- **What it found:** contagion is confounded with homophily (abstract).
- **How this bears on the decision:** it is consistent with leaving peer take-up out when results might be read as contagion.

Centola (2010) (full text).
- **What it found:** adoption rises with a second adopting contact (Fig. 3).
- **How this bears on the decision:** this argues the other way. Reinforcement from adopting neighbors is the mechanism, so peer take-up could be a strong predictor.

The decision stays flagged.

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

**What I decided.** Each modelling file (`main_surveyed_nonleaders`, `all_nonleaders`, `features_full`; until 2026-12-05 `primary_nonleaders_43` and `primary_surveyed_only`) is saved as both parquet and CSV. The intermediate files stay parquet only. The starting table is called the "base table" (`base_table.parquet`, notebook `01_load_base_table`), not "spine".

**Basis.** Your instructions. No literature used.

## Small details I filled in, for your review

I made these choices inside your decisions; you have not confirmed them.

- The neighbor features (averages and similarity) are measured on the combined layer only, not on each channel. Flagged in "Combined layer versus separate channels".
- The neighbor averages are rooms, beds and private-electricity share. You chose the similarity attributes, not these.

- Households with no ties get 0 for all neighbor-based features, with a flag `nbr_has_ties`. Among all non-leaders this flag is the exact opposite of the combined-layer `leader_dist_none` category, because the same 455 households have no ties and no path to a leader. In the main sample both are constant (no surveyed household lacks ties).
- One household has a blank latrine value; it was set to UNKNOWN (1 household).
- "Similar" on wealth proxies means the same roof type, the same electricity category, and the mean absolute difference in rooms and beds between a household and its neighbors.
- Caste similarity is the share of neighbors with the same caste among neighbors whose caste is known, and is defined only when the household and at least one neighbor have a known caste (`nbr_caste_defined`).
- Roof type uses the five 0/1 roof columns as they come in the file.
- The leaders-within-k counts exclude the household itself.
- Eigenvector centrality is the leading eigenvector scaled to a maximum of 1; in a village with unconnected parts it concentrates on the largest connected part.
- The survey flag `surveyed` is a feature (part of your network-basis choice).
- Religion is one 0/1 column per category.
- Four columns are constant in the main sample: `surveyed`, `net_comb_leader_dist_none`, `hh_latrine_UNKNOWN` and `nbr_has_ties`. They are kept in the file and flagged (`constant_in_main` in the dictionary); the models drop constant columns inside each training fold. Among all non-leaders no column is constant.
- Final matrix: 251 feature columns. Main sample 3,800 rows (p/n about 0.066); comparison 8,441. Own position 104, relation to leaders 104, household covariates 24, neighborhood composition 11, caste 6, survey flags 2. Since 2026-12-07 the models use 235 of them: the 16 combined-layer own-position and leader columns are left out (own position 96, leader ties 96; p/n about 0.062).
- The file names `main_surveyed_nonleaders` and `all_nonleaders` are mine.

## Suggested by the literature, for discussion (not decided)

These came out of reading the papers. None has been built.

- **Inverse distance to the nearest leader** (no path = 0) as a robustness check on the fixed distance of 10. This is the coding Chandrasekhar and Lewis use (p. 37).
- **Cross-tabulate leader reachability against the `surveyed` flag.** Many "no path" cases may come from sampling (Chandrasekhar and Lewis, p. 16).
- **Interactions of `surveyed` with the network features in the penalized models.** A main-effect flag cannot change the slope of degree for unsurveyed households (Chandrasekhar and Lewis).
- **A household multiplexing score,** the average share of channels shared with each neighbor. It was found to matter for diffusion (Chandrasekhar, Chaudhary, Golub and Jackson, Table 4).
- **Diffusion centrality, now computable** with BCDJ Science's parameters (q = 1/first eigenvalue, T about 6.6). Note that eigenvector centrality is hard to tell apart from it (Banerjee et al. 2019, p. 32).
- **For the random forest,** conditional permutation importance, or permuting each correlated block together (Strobl et al. 2008).
- **Prefer elastic net or ridge over plain lasso** while the combined layer and the channels are both kept (Zou and Hastie 2005).
- **Group lasso with orthonormalized groups** for the category variables (Yuan and Lin 2006; Huang and Montoya 2020).
- **Baseline homophily:** "share of neighbors of the same caste" partly reflects how large each caste is in the village (McPherson et al. 2001).

## Deferred for later

- Peer take-up features (decision needs more thinking).
- Individual-level covariates beyond caste (age, education, savings, self-help groups, work), and how to aggregate respondents to a household.
- Double lasso, any focal leader variable, and causal methods.
- Diffusion centrality (its parameters are now known from BCDJ Science; see above).
- Group lasso (one group per categorical variable), and group-level importance.
- Placebo tests with fake leader sets; conditional logit on household pairs; group lasso over channels.

## Open questions

- Why 6 villages (10, 28, 37, 41, 66, 77) have take-up files but are not in BCDJ's 43, and whether they entered later.
- What the `andRelationships` layer is, and why it is nearly empty and the wrong size.
- Which public channel file matches which survey question. BCDJ Science lists "gets advice", "gives advice", "borrow goods" and "lend goods" but no "help decision"; the public files have `helpdecision` and the kerosene/rice files.
- Whether a release of the data exists with the take-up dummy that the README describes in `household_characteristics.dta`. It would be keyed by `hhid` and would prove the take-up match household by household (see "The take-up variable described in the README is missing").
- Why BCDJ's covariate file for village 48 (`hhcovariates48.csv`) has a different column layout from the other 42 villages (first column is beds, rooms appear in no column). It does not affect our data, but it may affect BCDJ's own model code (see "BCDJ's covariate file for village 48 has a different column layout").
- **How households were chosen for the survey.** Chandrasekhar and Lewis treat the Karnataka sample as random ("randomly sampled at ≈46%", p. 36).
  - A search snippet said the BCDJ supplement makes households eligible if they had a woman aged 18 to 50. This was not found in the reading and is unverified.
  - The NBER draft says program eligibility is women aged 18 to 57.
  - If survey selection depended on household traits, "surveyed" is not random, and the corrections would not apply as stated.
- Whether to apply Chandrasekhar and Lewis's degree correction, as BCDJ did, or to compare against the surveyed-only file only.
- How sensitive results are to the fixed distance of 10.
- Whether to keep both the combined layer and the 12 channels, and whether the neighbor features should be built per channel (see "Combined layer versus separate channels").
- Whether a data release with the census GPS coordinates exists, which would allow geographic neighbors.

## What I learned from the papers

From BCDJ Science (2013) and its supplement (read online):
- The network is the union of 12 relationship questions, at the household level: two households are linked if any members are linked on any question. Self-loops are removed (supplement p. 3). Our combined layer is this network.
- About 46% of households per village were surveyed. Average degree is computed from surveyed households only (supplement p. 5).
- Leaders: about 12% of households; about a quarter of leaders take up (supplement p. 4).
- Leaders' diffusion and communication centrality predict village take-up. Leaders' degree does not (Table 3).
- Diffusion centrality is DC = Σ_{t=1..T} (qg)^t·1, with q = 1/first eigenvalue and T = the number of trimesters (about 6.6) (Eq. 5).
- Participants pass information more than non-participants (qP = 0.35 against qN = 0.05). There is no endorsement effect (Table 1).
- GPS was collected but is not used.

From the BCDJ NBER draft (the folder PDF, text extracted by script):
- Ties are symmetrized: "at least one of them mentions the other" (§2.3, p. 8).
- The analysis focuses on the 43 villages where BSS introduced the program.
- The authors applied Chandrasekhar and Lewis's analytic corrections (§2.3, p. 9).
- It speaks of thirteen dimensions and has no diffusion centrality. Its estimates differ from the published version.

## References

Every paper below was read. The access level is given for each; the full notes are in `literature_notes.md`.

- Banerjee, A., Chandrasekhar, A. G., Duflo, E., Jackson, M. O. (2012). The Diffusion of Microfinance. NBER Working Paper 17743. Full text; this is the folder file `final_project/diffusion_microfinance.pdf`.
- Banerjee, A., Chandrasekhar, A. G., Duflo, E., Jackson, M. O. (2013). The Diffusion of Microfinance. Science 341, 1236498, and Supplementary Materials. Full text: https://web.stanford.edu/~jacksonm/Banerjee-Chandrasekhar-Duflo-Jackson-DiffusionOfMicrofinance-Science-2013.pdf
- Banerjee, A., Chandrasekhar, A. G., Duflo, E., Jackson, M. O. (2019). Using Gossips to Spread Information: Theory and Evidence from Two Randomized Controlled Trials. Review of Economic Studies. Full text: https://stanford.edu/~arungc/BCDJ_gossip.pdf
- Beaman, L., BenYishay, A., Magruder, J., Mobarak, A. M. (2021). Can Network Theory-Based Targeting Increase Technology Adoption? American Economic Review 111(6). Full text of the authors' January 2021 version: https://faculty.wcas.northwestern.edu/lab823/BBMM_Jan2021.pdf
- Centola, D. (2010). The Spread of Behavior in an Online Social Network Experiment. Science 329: 1194–1197. Full text.
- Chandrasekhar, A. G., Chaudhary, V., Golub, B., Jackson, M. O. (2024, revised 2025). Multiplexing in Networks and Diffusion. arXiv 2412.11957; also PNAS. Full text: https://arxiv.org/abs/2412.11957
- Chandrasekhar, A. G., Lewis, R. Econometrics of Sampled Networks. Working paper, version of 21 November 2016. Full text: https://stanford.edu/~arungc/CL.pdf
- DeFord, D. R., Pauls, S. D. (2017). A new framework for dynamical models on multiplex networks. arXiv 1507.00695. Full text: https://arxiv.org/abs/1507.00695
- Groenwold, R. H. H., White, I. R., Donders, A. R. T., Carpenter, J. R., Altman, D. G., Moons, K. G. M. (2012). Missing covariate data in clinical research: when and when not to use the missing-indicator method for analysis. CMAJ 184(11): 1265. Full text, read through a summarizing web tool: https://pmc.ncbi.nlm.nih.gov/articles/PMC3414599/
- Huang, Y., Montoya, A. (2020). Lack of Robustness of Lasso and Group Lasso with Categorical Predictors: Impact of Coding Strategy on Variable Selection and Prediction. UCLA Library Prize for Undergraduate Research (not peer-reviewed). Full text: https://escholarship.org/uc/item/40b200z6
- Josse, J., Chen, J. M., Prost, N., Varoquaux, G., Scornet, E. On the consistency of supervised learning with missing values. arXiv 1902.06931 (2024 revision); Statistical Papers (2024). Full text, read through a summarizing web tool.
- Manski, C. F. (1993). Identification of Endogenous Social Effects: The Reflection Problem. Review of Economic Studies 60(3): 531–542. Only the 1991 working paper (SSRI WP 9127) and the published abstract were read.
- McPherson, M., Smith-Lovin, L., Cook, J. M. (2001). Birds of a Feather: Homophily in Social Networks. Annual Review of Sociology 27: 415–444. Full text.
- Roberts, D. R., Bahn, V., Ciuti, S., Boyce, M. S., Elith, J., Guillera-Arroita, G., Hauenstein, S., Lahoz-Monfort, J. J., Schröder, B., Thuiller, W., Warton, D. I., Wintle, B. A., Hartig, F., Dormann, C. F. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography 40(8): 913–929. doi 10.1111/ecog.02881. Abstract only (paywalled).
- Shalizi, C. R., Thomas, A. C. (2011). Homophily and Contagion Are Generically Confounded in Observational Social Network Studies. Sociological Methods & Research 40(2): 211–239. Full text: https://arxiv.org/abs/1004.4704
- Strobl, C., Boulesteix, A.-L., Kneib, T., Augustin, T., Zeileis, A. (2008). Conditional variable importance for random forests. BMC Bioinformatics 9: 307. Full text.
- Yuan, M., Lin, Y. (2006). Model selection and estimation in regression with grouped variables. Journal of the Royal Statistical Society Series B 68(1): 49–67. Full text.
- Zou, H., Hastie, T. (2005). Regularization and variable selection via the elastic net. Journal of the Royal Statistical Society Series B 67(2): 301–320. Full text of the authors' revised preprint.
- Data: `datav4.0/README.pdf` (the data release README).

Not read, and not used for any decision: Jackson, M. O., Rodriguez-Barraquer, T., Tan, X. (2012). Social Capital and Social Quilts: Network Patterns of Favor Exchange. American Economic Review 102(5). Known from a search summary only.

The feature decisions are also summarized in a table: `feature_decisions_table.md` (CSV copy `feature_decisions_table.csv`; Notion page "Part 5b. Feature decisions table").
