# Literature table: Additional notes (ready to paste into the Google Doc)

Source: "EconML Final Project" Google Doc (Literature Review table) plus the Notion "Literature" page and Part 7 (Option C plan).
Option C in one line: predict household-level microfinance take-up from network and household features (logit, elastic net, double lasso), village-clustered, descriptive not causal.

How to use: for existing rows, replace the "Additional notes" cell with the bullets below (teammate comments are kept). For the new rows, add a row with the fields shown.
Anything marked **(verify)** was not confirmed against the paper itself.

---

## Existing rows: new "Additional notes"

### 1. Banerjee, Chandrasekhar, Duflo & Jackson (2013), "The Diffusion of Microfinance"
- **Our data source.** 75 Karnataka villages (about 16.5k households) surveyed before BSS entered; the diffusion analysis uses the villages BSS entered. **(verify: the doc says 38 villages have `bss#` files, Notion and the paper say 43; check the data folder and state one number.)**
- **What they did.** Village-level OLS of take-up on the diffusion centrality of the first-informed leaders (43 observations). **The gap we fill:** we go to the household level (about 8,400 households) and use selection and shrinkage methods across many network features.
- **Mechanism.** Participants pass information about 7 times more often than informed non-participants, but non-participants still account for about one-third of take-up. Informed households do not follow their informed friends' participation, so network position works as an information-access story rather than peer pressure. This supports using position-based features.
- **Use in our project.** Define the spine variable D as leader diffusion centrality (fixed before looking at outcomes). Replicate their village regression (`makeScienceTable3.do`) as a sanity check. **Caveat:** leaders were not randomized, so our estimates are descriptive.

### 2. Jackson, Rodriguez-Barraquer & Tan (2012), "Social Capital and Social Quilts"
- **Same replication archive** as our data. Abstract and main-idea cells are still blank in the doc. **(verify journal and year: Notion flags this citation as unconfirmed.)**
- **Main idea (from our notes).** Favor-exchange networks show high "support": linked pairs tend to have a common friend.
- **Channel grouping we can reuse.** Hedonic (visit-go ∩ visit-come, friends), Physical favors (borrow/lend money, kerosene, rice), Intangible favors (advice, medical help), and Favors as their union. These give natural groups for **group lasso** over the 12 channels.
- **Feature idea.** Support or clustering per layer as a household-level feature, so selection can tell us whether embedded ties matter beyond degree.

### 3. Banerjee, Chandrasekhar, Duflo & Jackson (2019), "Using Gossips to Spread Information"
- **Main result.** Seeding with villagers' gossip nominees increased vaccinations by 22% compared with random seeds. **(verify scale: the doc says 521 Haryana villages; the arXiv version on Notion says 213 villages plus network data from 33.)**
- **Nominees are central, not just popular.** They are not simply the highest-degree or most powerful people, which supports including several centrality measures (degree, eigenvector, diffusion centrality) and letting elastic net sort out the collinearity.
- **Use in our project.** Motivates leaders as injection points and the choice of D. An earlier working-paper version, "Gossip: Identifying Central Individuals in a Social Network" (NBER WP 20422), uses 35 of our villages and finds nominees more central than traditional leaders. Cite it here rather than as a separate row.
- **Caveat.** Their seeds were experimentally assigned; our leader flags are not, so we cannot make the same causal claim.

### 4. de Paula, Rasul & Souza (2025), "Identifying Network Ties from Panel Data"
- **Different problem, similar tool.** They recover an unobserved interaction matrix with adaptive elastic net GMM; our network is observed and we select among features built from it.
- **Method precedent.** An elastic net applied to a social-interactions model with many correlated regressors. Cite when justifying elastic net over lasso for collinear network features (Lecture 5: lasso picks one correlated feature arbitrarily).
- **Selecting on social ties** is the connection to our project: both papers ask which ties or channels carry the signal.
- **Caveat.** Application is state tax competition, not diffusion; use as a methods citation only.

### 5. Jackson, Rogers & Zenou (2017), "The Economic Consequences of Social-Network Structure"
- **Taxonomy.** Splits network characteristics into "macro" (whole network) and "micro" (position) measures. We can organize our features the same way: own position, relation to leaders, neighborhood composition, village context.
- **Endogeneity warning.** The survey stresses that networks are chosen, so associations between structure and behavior are hard to read causally. This backs up our descriptive framing.
- **Use.** Framework citation for the introduction and for the feature section.
- **Caveat.** A survey, not an empirical method; it will not support specific modeling choices.

### 6. Akbarpour, Malladi & Saberi (2025), "Just a Few Seeds More"
- **Main result.** In independent-cascade diffusion, either a few extra random seeds beat optimal seeding, or optimal seeding itself yields limited spread. Centrality-based targeting has limits.
- **Implication for us.** Leader centrality (D) may predict take-up only weakly; report that honestly and compare the prediction gain with simpler household covariates.
- **Seeding link.** Relevant to Idea 2 (optimal diffusion under different welfare definitions): if network targeting helps little, the household and village controls matter more.
- **Caveat.** Results come from a stylized model and simulations, and assume one contact is enough (contrast with Beaman et al.).

### 7. Chandrasekhar & Lewis, "Econometrics of Sampled Networks" (working paper)
- **Main result.** Even random sampling of nodes gives non-classical measurement error in network statistics, which biases regression coefficients. They propose analytic corrections and graphical reconstruction.
- **Same data.** Applied to the 75 Karnataka villages, so it applies directly to our features.
- **What we should do.** Report how complete each village network is, and run a robustness check on high-coverage villages. Full correction is probably out of scope; state it as a limitation.
- **Teammate note (Ethan):** does not fully comprehend this paper. Someone should read the corrections section before we decide whether to apply them.

### 8. Belloni, Chernozhukov & Hansen (2014), "Inference on Treatment Effects after Selection among High-Dimensional Controls"
- **Core method for M3.** Post-double-selection: lasso of Y on W, lasso of D on W, then use the union of selected controls. This gives valid inference for the coefficient on D even if selection is imperfect.
- **Why not one lasso.** A single lasso shrinks the coefficient on D and can drop controls correlated with D (regularization bias); Neyman orthogonality removes the first-order effect.
- **Choices we must make.** D is leader proximity and W is everything else; fix D and (p, T) before seeing outcomes. Use the BCCH penalty rule, with CV as a sensitivity check.
- **Caveats.** Assumes approximate sparsity (we test this against ridge), a linear model (hence the LPM version for a 0/1 outcome), and independent observations (we cluster by village, which goes beyond the paper).

### 9. Kitsak et al. (2010), "Identification of influential spreaders in complex networks"
- **Main result.** The best spreaders sit in the network core (high k-shell), not necessarily the highest-degree or most central nodes.
- **Feature idea.** Add k-core / k-shell index to the own-position features, so selection can compare it with degree and eigenvector centrality.
- **Multiple spreaders.** The distance between spreaders matters, which suggests leader-dispersion features (distance among a village's leaders, leaders within 1, 2, 3 steps).
- **Caveat.** Epidemic-style spreading models, not a microfinance study; use as motivation for feature design, not as evidence about take-up.

### 10. Ballester, Calvó-Armengol & Zenou (2006), "Who's Who in Networks. Wanted: The Key Player"
- **Theory link.** In a linear-quadratic network game, equilibrium action is proportional to Bonacich centrality, which grounds using Bonacich/eigenvector-type centrality as a feature.
- **Key-player idea.** The "intercentrality" measure scores a player by how much aggregate activity falls if they are removed. A removal-based score is a possible feature if time allows.
- **Use.** Background citation for the choice of centrality measures.
- **Caveat.** Assumes strategic complementarity in actions, while BCDJ find information passing rather than peer endorsement drives take-up, so the mechanism differs.

### 11. Banerjee, Breza, Chandrasekhar, Duflo, Jackson & Kinnan (2024), "Changes in Social Network Structure in Response to Exposure to Formal Credit Markets"
- **Same 75 villages.** Microfinance entry made networks shrink more in exposed villages (difference-in-differences; replicated with a Hyderabad RCT).
- **Why it matters.** It justifies using the pre-entry (2006) networks as regressors: later networks are partly an outcome of microfinance, which would create reverse causality.
- **ML precedent.** The working paper uses a random forest to classify households by likelihood of borrowing, a direct precedent for predicting take-up with ML; we can benchmark our penalized logit against that framing.
- **Detail to note.** Links between households unlikely to borrow disappear at least as often as links involving likely borrowers. **(verify citation year: the doc says REStud 2024, Notion lists NBER WP 28365, 2021.)**

### 12. Beaman, BenYishay, Magruder & Mobarak (2021), "Can Network Theory-Based Targeting Increase Technology Adoption?"
- **Main result.** In 200 Malawi villages, seeding farmers chosen by different network rules shows that targeting central farmers matters, consistent with complex contagion (many farmers need several sources before adopting).
- **Feature design.** Use counts or thresholds of leader links per channel (for example, 2 or more leader contacts) instead of only "any link"; lasso can choose among versions.
- **Tests BCDJ's assumption.** BCDJ's model assumes one informed contact is enough; this gives a way to check that in our data.
- **Caveat.** Agricultural technology adoption in an experiment; our data are observational.

### 13. Conley & Udry (2010), "Learning about a New Technology: Pineapple in Ghana"
- **Main result.** Farmers adjust inputs toward those of "information neighbors" who were surprisingly successful.
- **Core lesson.** Social learning must be measured on the right network, meaning whose information a person actually receives, not geography or kinship.
- **Use in our project.** Precedent for asking which of the 12 channels carries information: group lasso over channels or per-channel coefficients can show this.
- **Caveat.** Outcome is input choice, not binary take-up. Open comment from Jackson Giampa on this row: the paper is accessible on campus or at the Northwestern PDF link he posted.

---

## New rows to add (from the Notion Literature page)

Abstract cells are left as "paste from source" because I only have Notion's summaries, not the abstracts.

### A. Omodei & Arenas (2016), "Untangling the role of diverse social dimensions in the diffusion of microfinance," *Applied Network Science*
- **Link:** https://appliednetsci.springeropen.com/articles/10.1007/s41109-016-0016-x
- **Abstract:** paste from source
- **Main idea:** Treat each village as a multilayer network, define "diffusion versatility," and show it predicts take-up better than single-layer diffusion centrality. Trust-related layers matter most.
- **How we can use it:** Closest prior work to our channel analysis.
- **Additional notes:**
  - **Closest prior work.** Same data, many layers, take-up as the outcome. Our contribution relative to it: household-level prediction, penalized selection across layers and features, and inference via double lasso.
  - **Layer count.** They use 8 layers; our data has 12 channels. **(verify the 8 vs 12 difference before citing.)**
  - **Prediction to test.** Trust-related layers should be selected more often in the lasso / group lasso; if they are, that replicates their finding with a different method.
  - **Caveat.** Village-level outcome and a hand-built aggregate measure, not a regularized model.

### B. Chandrasekhar, Chaudhary, Golub & Jackson, "Multiplexing in Networks and Diffusion" (arXiv 2412.11957)
- **Link:** https://arxiv.org/pdf/2412.11957
- **Abstract:** paste from source
- **Main idea:** Overlapping relationship layers (advice, money, kerosene/rice, social, and others) affect diffusion. Builds a PCA-based "backbone" network. Uses the 75 villages plus 68 RCT villages.
- **How we can use it:** Alternative to group lasso for collapsing correlated channels.
- **Additional notes:**
  - **Dimension reduction.** A PCA backbone across the 12 channels is a rival to group lasso; we can compare prediction from the backbone vs. the full channel set.
  - **Multiplexity as a feature.** Number of layers on which a household pair is linked, per household, tests whether overlapping ties spread information better.
  - **Why we need it.** Our regressors are correlated across channels; this paper gives a published justification for combining them.
  - **Caveat.** **(verify publication status: arXiv preprint.)** Their focus is diffusion at the network level, not household prediction.

### C. Breza, Chandrasekhar, McCormick & Pan (2017), "Using Aggregated Relational Data to Feasibly Identify Network Structure without Network Data" (NBER WP 23491)
- **Link:** https://www.nber.org/system/files/working_papers/w23491/w23491.pdf
- **Abstract:** paste from source
- **Main idea:** Cheap "how many of your friends have trait k?" questions can recover network statistics. The 75 villages serve as the benchmark.
- **How we can use it:** Measurement background for why network features can be noisy.
- **Additional notes:**
  - **Pairs with Chandrasekhar & Lewis.** Both address what happens when the network is not fully observed; cite them together in the limitations section.
  - **Relevance.** If our feature coverage is incomplete, they show how much of the network structure can be recovered from aggregated data. We are not using ARD, so this is mainly context.
  - **Possible robustness.** Compare network statistics from the full village network with ARD-style summaries to see how sensitive our features are.
  - **Caveat.** Nobody on the team has read this yet; treat the relevance as a hypothesis until someone reads it.

---

## Open issues to resolve before writing
1. **Village count:** 38 (doc, `bss#` files) vs 43 (paper, Notion). Check `final_project/datav4.0/`.
2. **Gossips RCT scale:** 521 villages (doc) vs 213 (Notion arXiv version).
3. **Publication details:** Social Quilts journal/year; Banerjee et al. network-change paper (REStud 2024 vs NBER 2021).
4. **Unnamed paper:** the dyadic-network-formation paper with a bagging estimator (Notion, "to identify") is not included.
5. **Optional rows not added:** Chandrasekhar & Jackson (SUGM network formation), Lee (2024), Assenova & Sridhar (2019). Say if you want them.
