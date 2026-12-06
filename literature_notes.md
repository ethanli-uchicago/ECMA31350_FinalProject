# Literature notes

This file records what each paper cited in the decision log actually says. Each entry gives the citation, where it was read and how much of it, what the paper did, its findings with short exact quotes and page, section or table numbers, and how it bears on our decisions. The decision log and the feature table summarize these notes.

How the papers were read. The papers were read in December 2026 from the URLs given. Text was extracted from the PDFs by script, so page numbers are the printed page numbers unless marked "PDF p.". Three caveats:
- Roberts et al. (2017) is paywalled; only the abstract was read.
- For Manski, the 1991 working paper and the published 1993 abstract were read, not the 1993 article.
- Josse et al. and Groenwold et al. were read through a web tool that summarizes pages and shortens quotes to about 125 characters. The quotes are exact but short; spot-check them before citing.

"Bears on" uses four words: **supports** (gives a reason for the decision), **qualifies** (supports it with a condition or caveat), **contradicts**, and **silent** (says nothing about it).

## The BCDJ paper: two versions

### Banerjee, Chandrasekhar, Duflo, Jackson (2012), "The Diffusion of Microfinance", NBER Working Paper 17743 (January 2012)

**Access.** Full text. This is the file `final_project/diffusion_microfinance.pdf`. It is an earlier draft, not the Science article: it has no diffusion centrality, speaks of 13 network dimensions, and its estimates differ (qN = 0.10 and qP = 0.50, against 0.05 and 0.35 in Science).

**Findings.**
- Ties are symmetrized: "two people are considered to be neighbors … if at least one of them mentions the other" (§2.3, p. 8). Footnote 8: "there is no obvious reason to take the relationships to be directional."
- One network for everything: "unless otherwise specified, we consider two people linked if they have any relationship" (pp. 8–9).
- Sampled networks: "We apply analytic corrections proposed in [Chandrasekhar and Lewis]" (§2.3, p. 9). Footnote 10 says the corrections suggest Table 3 "underestimate[s] the impact of leader eigenvector centrality."
- Leaders: leader eigenvector centrality predicts village take-up, 1.634 (0.904) (Table 3, column 1). "The average degree of leaders is not correlated."
- The alternative model moments use "minimum distance to leader" and the "variance … at distance one / two from leader" (§5.4.1). In Table A-3, households farther from leaders have lower degree and centrality.
- The placebo test uses tile roofs, a wealth proxy correlated across neighbors (Panel C).

### Banerjee, Chandrasekhar, Duflo, Jackson (2013), "The Diffusion of Microfinance", Science 341, 1236498, and Supplementary Materials

**Access.** Full text of the article and the supplement: https://web.stanford.edu/~jacksonm/Banerjee-Chandrasekhar-Duflo-Jackson-DiffusionOfMicrofinance-Science-2013.pdf and https://web.stanford.edu/~jacksonm/Banerjee-Chandrasekhar-Duflo-Jackson-DiffusionOfMicrofinance-Science-2013-SupplementaryMaterials.pdf

**Findings.**
- The network is the union of 12 dimensions, at the household level: "For every village we constructed 12 individual-level adjacency matrices … We then took the union of this, indicating that a node is linked to another node if it has any single one of these relationships … one household is linked to another if any of its members are linked … we removed self-loops" (supplement p. 3).
- The 12 dimensions listed (article p. 1236498-2): visit-come, visit-go, kin, nonrelatives socialized with, medical advice, borrow money, lend money, borrow goods, lend goods, gets advice, gives advice, temple. "Help decision", a file name in the public data, is not on this list.
- Coverage: "a sample of about 46% of all households per village." The supplement (p. 5) says "the average degree estimates are computed only using surveyed households."
- Leaders: "teachers, leaders of self-help groups, and shopkeepers," plus "doctors, pujaris/elders, or political/community/organization leaders" (supplement p. 3). "12% of households have a member designated as a leader"; "One quarter of leaders participate" (supplement p. 4).
- What predicts village take-up (Table 3, n = 43 villages). Leaders' diffusion centrality is 0.022 (0.007) and communication centrality 0.766 (0.335). Leaders' degree is –0.005 (0.006). In supplement Table S3, Panel C, eigenvector centrality alone gives 1.721 (0.954) and betweenness alone 3.824 (1.086). But "once all the measures are included together … either communication centrality or diffusion centrality remains significant while the remainder no longer do so."
- Diffusion centrality: DC(g; q, T) = Σ_{t=1..T} (qg)^t · 1 (Eq. 5). "We choose … q: the inverse of the first eigenvalue"; "we set T to the number of trimesters … (6.6 on average)." Moving leaders' DC from the 10th to the 90th percentile raises participation by 10.7 percentage points.
- Information versus endorsement (Table 1): "participants are seven times as likely to pass information" (qP = 0.35 against qN = 0.05). "An informed household is not more likely to participate if its informed friends participate" (endorsement weight λ = –0.200, s.e. 0.146).
- Homophily is named as the main threat to identification ("homophily … or correlated unobserved stimuli"). GPS was collected but is not used.

**Bears on.**
- Combined layer: our combined layer is exactly their network (union, symmetrized, household level). They never use separate channels, so they are silent on the channels.
- Own position: mostly silent. All their centrality results are for leaders, averaged per village, predicting village take-up. They never predict a household's take-up from its own position.
- Diffusion centrality: their headline result is against leaving it out. But it is a village-level measure of the leader set, and it nests degree (T = 1) and eigenvector centrality (T → ∞).
- Leaders within k steps: indirect support. Their information model, in which households are exposed through several paths, beats the distance model.
- Peer take-up: support for leaving it out. There is no endorsement effect, and neighbors' take-up is part of the outcome.
- Geography: silent.

## Networks and diffusion

### Chandrasekhar, Chaudhary, Golub, Jackson (2024, revised 2025), "Multiplexing in Networks and Diffusion", arXiv 2412.11957 (also PNAS)

**Access.** Full text of arXiv version 2 (28 October 2025): https://arxiv.org/pdf/2412.11957

**What it did.** It used two samples, neither of which is ours:
- **Layer statistics:** a 2012 wave of the microfinance villages, 75 villages with 89.14% of households sampled. It uses 7 merged layers: social, kerorice, advice, decision help, money, temple, medic (§2.1).
- **Diffusion results:** the 68 villages of the Banerjee et al. (2019) cell-phone experiment, with 4 layers. The outcome is calls received, not microfinance take-up.

**Findings.**
- Layers are correlated: "above 0.5 for most layer pairs." The first principal component explains 49% of the variation (§2.3). Caste (jati) and distance "are almost uncorrelated with the other layers."
- Single layers against the union, using seeds' diffusion centrality (Table 1):
  - advice: 6.410 (p = 0.010, R² = 0.313)
  - kerorice: 5.466 (p = 0.022)
  - social: 4.266 (p = 0.022)
  - union: 1.110 (p = 0.529, R² = 0.110)

  The aggregates "all perform worse than the individual layers with the exception of jati."
- Combining layers: "a combination of the layers still provides significantly more prediction than just the advice layer" (Table 3, p. 14). Added after the layers, the union has a marginal p-value of 0.884. Introduction (p. 3): "layers are not simply noisy observations of a latent one-dimensional network."
- Multiplexing (overlap across layers) hurts diffusion from central seeds: high multiplexing × seed centrality = –0.039 (p = 0.022, Table 4). They define a household-level multiplexing score: the average share of layers a household shares with each neighbor.
- Geography: "geographic proximity or co-ethnicity … are nearly orthogonal to the other layers" (p. 3).

**Bears on.**
- Separate channels: strong support for including per-channel features.
- The combined layer: it suggests the combined layer is redundant once channels are in (marginal p = 0.884). It does not say keeping it does harm.
- Caveats: the evidence is village-level, uses seeds' diffusion centrality, has n = 68, and comes from another sample and outcome.
- New idea: the household multiplexing score is a possible feature (not decided).

### Beaman, BenYishay, Magruder, Mobarak (2021), "Can Network Theory-Based Targeting Increase Technology Adoption?", American Economic Review 111(6)

**Access.** Full text of the authors' January 2021 version (probably the accepted manuscript; page numbers may differ from AER): https://faculty.wcas.northwestern.edu/lab823/BBMM_Jan2021.pdf

**What it did.** It covered 200 villages in Malawi and one agricultural technique (pit planting). Two seed farmers were chosen per village by one of four rules: benchmark, complex contagion, simple contagion, or geography.

**Findings.**
- "Complex contagion is a diffusion process in which technology only diffuses when individuals are connected to at least two knowledgeable farmers" (p. 4).
- "There is no diffusion of pit planting in 45% of the Benchmark villages after 3 years." Complex-contagion seeding gives "a 56% greater likelihood (p < 0.01) that at least one person other than the seeds adopts" (p. 5).
- The "data are more consistent with the patterns generated by a complex (rather than simple) learning environment" (§5.2, p. 24).
- Individual level (§5.4, pp. 26–27):
  - Farmers tied to two seeds are 8.4 percentage points more likely to have heard of the technique than those tied to one (p = 0.02).
  - Adoption: 3.9 pp against 1.2 pp, but "we cannot statistically reject" the difference (p = 0.16).
  - The authors call the evidence "suggestive – but not conclusive" (p. 6).
- "Physical proximity does not appear to be a good proxy for social connections in this context" (footnote 4, p. 6). Geography-chosen seeds "are typically low centrality" and "significantly poorer" (p. 10).

**Bears on.**
- Leaders within 1, 2 and 3 steps: direct support for counting sources rather than using only the nearest. Their key regressor is the number of seeds a farmer is tied to (one versus two), plus being within two steps of a seed.
- Caveats: their seeds were randomized, while BSS leaders were chosen by a rule. The adoption difference is not significant, and the authors hedge their conclusion.
- Not using geographic neighbors: support.
- Everything else: silent.

### Banerjee, Chandrasekhar, Duflo, Jackson (2019), "Using Gossips to Spread Information: Theory and Evidence from Two Randomized Controlled Trials", Review of Economic Studies

**Access.** Full text of the advance-article version: https://stanford.edu/~arungc/BCDJ_gossip.pdf

**Findings.**
- How diffusion centrality relates to other measures: "if T = 1, then diffusion centrality is proportional to (out) degree centrality … if T tends to ∞ … [it] approaches eigenvector centrality" (§3.1.2, p. 22). Benchmark values: "q = 1/E[λ1(g)] and T = E[Diam(g)]" (p. 23).
- Who villagers nominate as good spreaders (Table 7, p. 32):
  - "Degree is insignificant."
  - "Eigenvector centrality is quite correlated with diffusion centrality … and hard to distinguish from it. Introducing eigenvector centrality cuts the effect of diffusion centrality by about 50%."
  - In a LASSO, "LASSO picks out only one predictor: diffusion centrality" (p. 33).
- Geographic centrality does not predict nomination (p. 32).

**Bears on.**
- Own-position measures: support for degree and eigenvector centrality as individual-level predictors.
- Not using diffusion centrality: qualifies. Eigenvector centrality is hard to tell apart from DC, so it partly stands in for DC. Our set includes eigenvector centrality.
- Geography: mild support.

### Centola (2010), "The Spread of Behavior in an Online Social Network Experiment", Science 329: 1194–1197

**Access.** Full text: https://ndg.asc.upenn.edu/wp-content/uploads/2016/04/Centola-2010-Science.pdf

**What it did.** 1,528 participants in 6 trials of an online health forum, randomized into clustered networks or random networks with "the exact same number of neighbors" (p. 1195).

**Findings.**
- "The behavior reached 53.77% of the clustered networks, whereas only 38.26% … in the random networks," and spread "more than four times faster" (p. 1196).
- People were "significantly more likely to adopt after receiving a second signal than after receiving only one (P < 0.001)." A third signal had a smaller effect (P < 0.05), and further signals "had no significant effect" (Fig. 3).

**Bears on.**
- Clustering: support. Spread differs with clustering at fixed degree.
- Leaders within k steps: support for counting sources of exposure.
- Caveat: an online, anonymous, low-cost behavior, very different from taking a loan.

### DeFord and Pauls (2017), "A new framework for dynamical models on multiplex networks", arXiv 1507.00695

**Access.** Full text of arXiv version 2 (15 March 2017): https://arxiv.org/pdf/1507.00695. The second author is Scott D. Pauls. An earlier version of the log wrongly gave Rockmore.

**Findings.**
- "Social network data from 75 villages in the Karnakata region of India … 12 types of interaction, yielding 12 layers, all of which are quite sparse" (§1, p. 3).
- "In [1], the authors aggregated the layer data into a single-layer network." [1] is BCDJ 2013. "The dynamical effects of these layers can be obscured by either partial or complete aggregation" (§2.1, p. 6).
- "All of its layers are very sparse and have many connected components … analysis of the layers individually misses a fundamental property … the aggregate network has many fewer components" (§4, p. 25).

**Bears on.**
- Keeping both combined and channels: support. Merging the layers hides layer-specific signal, and single layers miss how connected the village is overall.
- Caveat: it is about models of how things spread, not prediction.

## Sampled networks, missing data, cross-validation

### Chandrasekhar and Lewis, "Econometrics of Sampled Networks" (working paper, version of 21 November 2016)

**Access.** Full text: https://stanford.edu/~arungc/CL.pdf

**Findings.**
- Two sampling designs are considered. In one, only ties among surveyed households are kept. In the other, the **star subgraph**, surveyed households "can name their social connections, not only to other m−1 surveyed nodes, but connections to anyone from the list of n nodes" (§2.1.1, p. 7). The star subgraph is our design.
- The analysis assumes surveyed households are "randomly chosen" (p. 7). It extends to missing-at-random samples (footnote 9) and to stratified random sampling (p. 30).
- Bias: "Even when nodes are selected randomly, the partial sampling induces non-classical measurement error … these biases are of unclear sign and magnitude" (p. 40). "Coefficients may expand, attenuate, or switch signs depending on the network statistic" (p. 2).
- Size of the bias: at a one-third sampling rate, mean absolute bias is 63% in household-level regressions (p. 2). Paths look too long: "due to sampling, paths on graphs seem longer than they truly are" (p. 16).
- Degree under star sampling: surveyed households' degree is measured correctly ("there is no mismeasurement for d_i with i ∈ S", footnote 38, p. 33). Their fix: "for degree use only i ∈ S or with the full sample transform the estimate by 1−(1−ψ)²" (p. 14).
- "Our simulations suggest that one is better off using the full sample and estimating and eliminating bias, rather than restricting to just the sampled nodes" (p. 14). Reconstruction with the star subgraph "performs uniformly better" (p. 33).
- Limits of the corrections: they are "typically limited to network-level regressions" (p. 3). Eigenvector centrality and betweenness "do not permit easy analytical examination nor corrections" (p. 21).
- Villages: "Treating them as draws from the same distribution can lead to misleading results" (footnote 5, p. 4). This refers to the network-formation step.
- Applied to the Karnataka data (§6, pp. 36–37): "The networks are randomly sampled at ≈46%."
  - Household eigenvector centrality: 5.5 percentage points with sampled data against 6.6 after correction.
  - Inverse distance to the first-informed households: 1.6 against 3.4.
  - A peer effect changes sign, from –2.7 to +4.7, depending on the outcome data used.
- No path: "If there is no such finite path, we put γ(i,j)=∞" (p. 14). Average path length is "the mean taken over all finite paths" (p. 15). At low sampling rates "the network can shatter, yielding 'islands' of disconnected sets" (p. 16). Their household regressions use inverse distance, which sends "no path" to 0.

**Bears on.**
- Network basis: qualifies.
  - It supports using the whole web, which is the star subgraph, over surveyed households only.
  - But it says unsurveyed households' statistics are biased, and it never proposes a "surveyed" flag.
  - In penalized logit, a 0/1 flag shifts the level for unsurveyed households but cannot change the slope of degree for them. That would need flag-by-feature interactions. A random forest can learn those on its own.
  - Its corrections aim at correct coefficients, not prediction. Not applying them is defensible for prediction, but the log should say so.
  - The sign flip on p. 37 is a reason to report the surveyed-only comparison.
- No path coded as 10: qualifies. Many "no path" cases may come from sampling rather than real isolation. Inverse distance (no path → 0) is a natural robustness check.
- Village grouping: indirect support (villages differ).

### Josse, Chen, Prost, Varoquaux, Scornet, "On the consistency of supervised learning with missing values" (arXiv 1902.06931, 2024 revision)

**Access.** Full text, read through the summarizing web tool: https://ar5iv.labs.arxiv.org/html/1902.06931. Section and theorem numbers follow the 2024 revision.

**Findings.**
- Abstract: "Imputing with a constant prior to learning is consistent when missing values are not informative."
- Theorem 3 (§4.2): constant imputation at training and test time is consistent, given "a universally consistent algorithm." Also, "the precise imputed value α does not matter." It extends to discrete variables by adding a "missing" category. And "it is preferable to use the same imputation for the training and test sets."
- When missingness is informative, imputation alone fails. "Adding the mask can help the prediction" (§4.1.4, §5.2). "Good performances can only be obtained if the mask is added as input variable" when missingness relates to the outcome.
- Trees: "mean imputation also achieves good performances with random forests and xgboost methods though adding a mask helps" (§5.3).
- Linear models: "Adding the indicator matrix in the data changes almost nothing here" (§5.4).
- Conclusion (§6): "Constant imputation is consistent, if used in conjunction with a powerful, non-linear learning model."

**Bears on.**
- Missing covariates: qualifies.
  - Constant or UNKNOWN filling plus missing flags is the approach the paper recommends for prediction, and an UNKNOWN category matches its extension to discrete variables.
  - The support is strongest for the random forest and weak for lasso, elastic net and ridge (§5.4).
  - Filling caste from the individual file uses a second source, not imputation, and the paper does not cover it.
- The `surveyed` flag and the no-path flag: analogy only.

### Groenwold, White, Donders, Carpenter, Altman, Moons (2012), "Missing covariate data in clinical research: when and when not to use the missing-indicator method for analysis", CMAJ 184(11): 1265

**Access.** Full text on PubMed Central, read through the summarizing web tool: https://pmc.ncbi.nlm.nih.gov/articles/PMC3414599/

**Findings.**
- In the method, missing values are "set to a fixed value (usually zero, but other numbers will give the same results)" and a 0/1 indicator is added.
- In randomized trials it "will give unbiased estimates," because randomization balances missingness across arms.
- In nonrandomized studies it "will almost always give biased results," because the estimate is "only partially adjusted for confounding." "Its use should be limited to randomized trials only."
- The paper does not discuss prediction.

**Bears on.**
- Missing covariates: neither supports nor contradicts the decision. The paper is about estimating effects.
- Its one implication for us: coefficients on filled-in variables and their flags must not be read as adjusted effects.

### Roberts, Bahn, Ciuti, Boyce, Elith, Guillera-Arroita, Hauenstein, Lahoz-Monfort, Schröder, Thuiller, Warton, Wintle, Hartig, Dormann (2017), "Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure", Ecography 40(8): 913–929, doi 10.1111/ecog.02881

**Access.** Abstract only (closed access). Section and page quotes are not possible.

**Findings (abstract).**
- When data have structure, "when performing cross-validation, these structures are regularly ignored, resulting in serious underestimation of predictive error."
- "Block cross-validation is nearly universally more appropriate than random cross-validation if the goal is predicting to new data."
- "the blocking strategy must be carefully considered." Blocking "may also unwittingly induce extrapolations … thus overestimating interpolation errors."

**Bears on.**
- Village-grouped splits: support. Villages are the natural blocks.
- Caveats: leaving villages out answers "how well do we predict take-up in a new village" and can be pessimistic for prediction inside villages we have seen. With 43 villages, folds may be uneven. The paper is from ecology.

## Penalized models, forests and encoding

### Zou and Hastie (2005), "Regularization and variable selection via the elastic net", Journal of the Royal Statistical Society Series B 67(2): 301–320

**Access.** Full text of the authors' preprint (revised August 2004): https://hastie.su.domains/Papers/elasticnet.pdf. Section numbers are given because the preprint's pages differ from the journal's.

**Findings.**
- Limits of the lasso (§1):
  - "If there is a group of variables among which the pairwise correlations are very high, then the lasso tends to select only one variable from the group and does not care which one is selected."
  - "If there exist high correlations among predictors, it has been empirically observed that the prediction performance of the lasso is dominated by ridge regression."
- The grouping effect is defined as "the regression coefficients of a group of highly correlated variables tend to be equal" (§2.3). Lemma 2: "In contrast the lasso does not even have a unique solution" when predictors are identical.
- Theorem 1 bounds how far apart the elastic-net coefficients of two correlated predictors can be, as a function of their correlation ρ. "The lasso doesn't possess the grouping effect." The theorem is proved for squared-error loss, not logistic loss.

**Bears on.**
- Keeping both combined and channels: qualifies. It is fine for prediction, but expect the lasso to pick one feature from each correlated block more or less arbitrarily (combined degree against channel degree, R² = 0.89). Prefer elastic net or ridge, and do not read a lasso zero as "irrelevant."
- One 0/1 column per category: the dummies of one variable sum to the intercept. The lasso may not have a unique solution there, while elastic net's ridge part makes it unique.

### Strobl, Boulesteix, Kneib, Augustin, Zeileis (2008), "Conditional variable importance for random forests", BMC Bioinformatics 9: 307

**Access.** Full text (Europe PMC, PMC2491635).

**Findings.**
- Importance measures "show a bias towards correlated predictor variables." Two reasons: correlated variables are preferred when trees are built, and permuting a variable on its own gives correlated variables an extra advantage (abstract).
- With ordinary permutation, "importance scores of the correlated predictor variables are highly overestimated. This effect is most pronounced for small values of mtry" (§3).
- The conditional alternative permutes a variable within groups of similar values of its correlated variables (§2.5). It "cannot entirely eliminate the preference for correlated predictor variables" (§5).

**Bears on.**
- Keeping correlated features: forests "can cope with … highly correlated predictor variables," so prediction is fine. The problem is reading importance.
- Reading importance: use conditional importance, or permute a whole correlated block together (for example, all versions of degree).

### Huang and Montoya (2020), "Lack of Robustness of Lasso and Group Lasso with Categorical Predictors: Impact of Coding Strategy on Variable Selection and Prediction", UCLA Library Prize for Undergraduate Research (eScholarship)

**Access.** Full text (48 pages): https://escholarship.org/content/qt40b200z6/qt40b200z6.pdf. An undergraduate paper, not peer-reviewed. The eScholarship record lists only Huang; the PDF lists Yihuan Huang and Amanda Montoya.

**Findings.**
- "Lasso models heavily depend on the choices of coding strategies (types of coding strategies and choices of reference categories) for categorical variables" (p. 16).
- Using all k dummies (our coding) "is the default method for fitting factors in lasso regression in … STATA," but "using singular design matrices does not solve the inconsistency for lasso in variable selection or prediction accuracy" (pp. 14–15).
- "Group lasso's variable selection is not affected by the coding strategy," but "coding strategies still affect the prediction accuracy of group lasso models" (pp. 20–21).
- Tree models "are unaffected by coding strategy" (p. 26).
- The setting is a continuous outcome (wages), one dataset and a small simulation.

**Bears on.**
- One 0/1 column per category: qualifies.
  - Our coding avoids choosing a reference category but does not make lasso or elastic-net results independent of coding.
  - Category-level selection needs group lasso.
  - The random forest is unaffected.

### Yuan and Lin (2006), "Model selection and estimation in regression with grouped variables", Journal of the Royal Statistical Society Series B 68(1): 49–67

**Access.** Full text: https://pages.stat.wisc.edu/~myuan/papers/glasso.final.pdf

**Findings.**
- The motivating case is a factor with several levels that "can be expressed through a group of dummy variables" (§1, p. 49).
- Plain lasso selects "based on the strength of individual derived input variables rather than the strength of groups … often resulting in selecting more factors than necessary," and "the solution depends on how the factors are orthonormalized" (§1, p. 51).
- "The group lasso encourages sparsity at the factor level," and with the standard weights the solution "does not depend on the particular sets of orthonormal contrasts" (§2, p. 53). This assumes each group is orthonormalized first.

**Bears on.**
- Encoding: it gives the formal reason lasso on dummies depends on the coding. If group lasso is used later, orthonormalize within each group.

## Homophily and peer effects

### Shalizi and Thomas (2011), "Homophily and Contagion Are Generically Confounded in Observational Social Network Studies", Sociological Methods & Research 40(2): 211–239

**Access.** Full text of arXiv version 3: https://arxiv.org/pdf/1004.4704

**Findings.**
- Homophily, contagion and covariate effects are "generically, all of these are confounded with each other. Distinguishing them from one another requires strong assumptions" (abstract).
- "Even when the true causal effect of the homophilous trait is zero, the trait can still act as a strong predictor of the outcome" (§1, p. 3).
- "Social type is an indirect cue to network neighborhood, and accordingly predicts choices" (§3.1, p. 15).

**Bears on.**
- Similarity features: qualifies. They are legitimate predictors, but a high importance for "share of neighbors of the same caste" cannot be read as caste causing take-up. It may stand in for network position plus diffusion.
- Peer take-up: consistent with leaving it out when results might be read as contagion. The paper is about identification, not about choosing prediction features.

### Manski (1993), "Identification of Endogenous Social Effects: The Reflection Problem", Review of Economic Studies 60(3): 531–542

**Access.** The published article was not read. Read instead: the 1991 working paper (SSRI WP 9127), https://ageconsearch.umn.edu/record/292712/files/uwmad-0062.pdf, and the published abstract, https://ideas.repec.org/a/oup/restud/v60y1993i3p531-542..html

**Findings.**
- Published abstract: "inference is not possible unless the researcher has prior information specifying the composition of reference groups."
- Working paper §1, pp. 1–2: an endogenous effect exists when "the propensity of an individual to behave in some way varies with the prevalence of that behavior in some reference group," as distinct from "exogenous effects … (… contextual effects)."
- Working paper §2, p. 6: with the group's average outcome as a regressor, inference "remains problematic" because it "is not just any function of x." This is the reflection.
- The three-way split into endogenous, contextual and correlated effects, often attributed to this paper, was not found in the 1991 working paper and is not attributed here.

**Bears on.**
- Peer take-up: support for leaving it out when its coefficient might be read as a peer effect. Silent on pure prediction.
- Caveat: neighbors' take-up is measured at the same time as the outcome.
- Similarity features: these are contextual-type variables, not endogenous ones.

### McPherson, Smith-Lovin, Cook (2001), "Birds of a Feather: Homophily in Social Networks", Annual Review of Sociology 27: 415–444

**Access.** Full text: https://ndg.asc.upenn.edu/wp-content/uploads/2016/04/McPherson-2001-ARS.pdf

**Findings.**
- "Homophily in race and ethnicity creates the strongest divides in our personal environments, with age, religion, education, occupation, and gender following in roughly that order" (p. 415).
- Status homophily covers "ascribed characteristics like race, ethnicity, sex, or age, and acquired characteristics like religion, education, occupation" (p. 419). Baseline homophily, which comes from group sizes, is distinguished from inbreeding homophily.
- Religious homophily appears "in all societies with religious diversity, although the pattern is not as typically strong as it is for race and ethnicity" (p. 425).

**Bears on.**
- Similarity on religion and caste: support. Caste is the closest analogue to ethnicity and ascribed status.
- Wealth proxies: weaker support.
- Caveats: the review is mostly about the United States, and caste is not mentioned. Because of baseline homophily, "share of neighbors who are the same" partly reflects how large each group is in the village.
