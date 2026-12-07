# Literature review outline

Scope: only papers with a PDF in `literature/` (16 PDFs, including both the 2012 NBER draft and the 2013 *Science* version of BCDJ; the review cites the 2013 version). Papers cited in the notes or plan without a PDF are listed at the end.

**Project question.** Using the BCDJ Karnataka data, which network channels and features predict household microfinance take-up? Penalized and tree-based prediction, village-blocked CV, read descriptively.

**Gap.** BCDJ (2013) work at the village level (43 observations) with diffusion centrality of leaders. We go to the household level and ask which channels and features matter, using selection and prediction methods.

---

## 1. Introduction: why networks, why microfinance take-up
- **Banerjee et al 2013** (BCDJ, *Science*): the data and the baseline result (leader diffusion centrality predicts village take-up).
- **Jackson et al 2017**: framing citation. Network structure shapes learning, diffusion and behavior.

## 2. First Bucket: Diffusion, seeding and who matters in a network
Question: who should receive information first, and which positions spread it best?
- **Banerjee et al 2013** (BCDJ): the information-passing model. Participants pass information about 7 times as often as informed non-participants; non-participants still account for about one-third of take-up; no significant endorsement effect.
- **Banerjee et al 2019** (Gossips): nominated gossips beat random seeds (+22% vaccinations).
- **Beaman et al 2021**: central farmers matter, consistent with complex contagion (several sources needed).
- **Akbarpour et al 2025**: network-based seeding has limits; a few extra random seeds can match optimal seeding.
- **Kitsak et al 2010**: best spreaders sit in the k-shell core, not necessarily high degree.
- **Conley & Udry 2010**: social learning depends on the right information neighborhood.

*Tension to write about:* Beaman (centrality and multiple contacts matter) vs. Akbarpour (targeting has limits) vs. BCDJ (one contact is enough). This motivates measuring several centralities and exposure counts.

## 3. Second Bucket: Network structure, centrality and economic outcomes
Question: why would different tie types matter differently?
- **Jackson et al 2017**: macro/micro taxonomy of network characteristics. This paper also can organize our feature blocks.
- **Ballester et al 2006**: theory behind Bonacich/eigenvector centrality as a predictor. <- less directly relevant
- **Omodei & Arenas 2016**: closest prior work. Same 43 villages, treats each as a multilayer network (8 layers), defines "diffusion versatility," and finds it predicts village participation better than single-layer diffusion centrality. Trust-related layers matter most. Village-level outcome, so our household-level selection across channels is the extension.
- **Jackson et al 2012** (JRT): same data source; "support" and the channel groupings (hedonic, physical favors, intangible favors).
- **Banerjee et al 2024**: networks change after microfinance entry. Justifies using pre-entry networks.
- **Conley & Udry 2010** (also in A): channel-specific learning.

*Tension to write about:* Ballester assumes strategic complementarity, while BCDJ find information passing, not endorsement, drives take-up.

## 4. Third Bucket: Measuring networks from partial surveys
Question: what happens to features when only part of the village was surveyed (about 46% here)?
- **Chandrasekhar & Lewis 2016**: sampling gives non-classical measurement error in network statistics; BCDJ's data is the application.
- **Hsieh et al 2024**: sampled networks that are non-representative; weighting corrections for structural properties.

*Use:* limitations section, plus the surveyed-only robustness check.

## 5. Fourth Bucket: ML for selection and prediction with correlated network features
Question: how to choose among many correlated features and avoid overreading the result?
- **Belloni et al 2014**: lasso selection with valid inference after selection (post-double-selection). Contrast: we do prediction, not inference on one coefficient.
- **de Paula et al 2025**: elastic net applied to social interactions with many correlated regressors. Methods precedent only.

*Thin strand on PDFs alone.* Zou & Hastie, Yuan & Lin, Strobl et al., Roberts et al. and others sit in the notes without PDFs.

## 6. Where this project sits
1. Diffusion work (A) says position relative to informed households matters, but disagrees on which measure.
2. Structure work (B) says tie type matters and gives channel groupings.
3. Measurement work (C) says household-level features from a partial survey are noisy.
4. ML work (D) supplies the selection tools. Our contribution: household-level prediction across channels with village-blocked CV.

---

## Paper-to-strand map

| PDF | Primary strand | Also |
|---|---|---|
| Banerjee et al 2013 | A | Intro, data |
| Banerjee et al 2019 | A | |
| Beaman et al 2021 | A | |
| Akbarpour et al 2025 | A | |
| Kitsak et al 2010 | A | B (feature design) |
| Conley & Udry 2010 | A | B |
| Jackson et al 2017 | B | Intro |
| Ballester et al 2006 | B | A |
| Omodei, Arenas 2016 | B | A (diffusion centrality) |
| Jackson et al 2012 | B | Data |
| Banerjee et al 2024 | B | Data justification |
| Chandrasekhar, Lewis 2016 | C | |
| Hsieh et al 2024 | C | |
| Belloni et al 2014 | D | |
| de Paula et al 2025 | D | |

## Gaps
- **Strand D is thin.** Most methods papers are in `methods_literature_notes.md` but have no PDF.
- **Bucket 2 is still missing** Chandrasekhar et al. (Multiplexing), which has no PDF.
- **Check the layer count.** Omodei & Arenas use 8 layers; our data has 12 channels. The table flags this as "verify."
- **Cited in the plan, not in the notes or PDFs:** Manresa, Bramoulle et al. (2009), Lam & Souza (2020).
- **Hsieh et al 2024** has no entry in `literature_notes.md` or `literature_table.md`.
- **Jackson et al 2012** was previously cited from a search summary only. Read it before relying on it.
