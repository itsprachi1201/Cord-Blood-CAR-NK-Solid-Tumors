# Cord Blood CAR-NK Cells and the Tumor Microenvironment: An Immunological Connectome (`v4.0.0`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24758199.svg)](https://doi.org/10.5281/zenodo.24758199)
[![Live Interactive Simulator](https://img.shields.io/badge/Interactive_Simulator-GitHub_Pages-0ea5e9)](https://itsprachi1201.github.io/Cord-Blood-CAR-NK-Solid-Tumors/)

> **Launch the browser-based translational simulator & TCGA-BRCA explorer:** [https://itsprachi1201.github.io/Cord-Blood-CAR-NK-Solid-Tumors/](https://itsprachi1201.github.io/Cord-Blood-CAR-NK-Solid-Tumors/)

## The Question I Wanted to Answer
Cord blood-derived CAR-NK cells are a promising cancer therapy—easy to source off-the-shelf, low risk of graft-versus-host disease—and they work well against blood cancers. So why do they struggle so much against solid tumors like breast cancer? And what does current research suggest could fix that?

## What This Project Actually Is
This project evolved in four stages:
1. **Conceptual Connectome (`v1.0.0`):** I read through primary immuno-oncology papers and mapped how solid tumor barriers interact as a directed network diagram—a "connectome," borrowing a concept from neuroscience. Rather than just skimming abstracts, I organized existing findings into a visual, three-layer framework I could understand, test, and explain clearly.
2. **Empirical Genomics Check & Interactive Web App (`v2.0.0`):** To test whether the pathway relationships from the literature hold up in real patient tumors—and to make the model accessible to other students without wet-lab or coding setups—I analyzed bulk RNA-seq data from **1,082 breast cancer patients (TCGA-BRCA)** via cBioPortal and built an interactive browser simulator.
3. **Animated Signal-Flow & Spatial TME Simulator (`v3.0.0`):** Upgraded the interactive web app with animated pathway signal pulses, a real-time 2D spatial collagen-vs.-CAR-NK infiltration simulation, and a 3-step guided walkthrough.
4. **Translational Patient Stratification & Combination Regimen Optimizer (`v4.0.0`):** Clustered **1,100 complete TCGA-BRCA patient profiles** (`tcga_stratify_v4.py`) into four empirical tumor microenvironment (TME) resistance archetypes, added chemokine homing (`CXCL9/10` $\leftrightarrow$ `CXCR3`) and 0–72h CAR-NK persistence dynamics, and built a toxicity-aware minimal combination regimen recommender.

## What's From the Papers & Public Data vs. What's Mine
- **From the literature & public datasets:** Every biological mechanism, receptor profile, and pathway relationship comes from the sources listed in [`references.md`](references.md), and all patient gene-expression values come from the public **TCGA-BRCA** cohort on cBioPortal.
- **What's mine:** Choosing the connectome network structure, connecting physical stromal barriers to biochemical immunosuppression across papers, designing the therapeutic intervention toggles, running the TCGA-BRCA correlation and 4-archetype stratification analyses, designing the toxicity-aware minimal regimen logic, and building the interactive web interface.

## Being Upfront About AI
I come from a high school biology background with no formal coding training. I used AI tools to help write and debug the Python/matplotlib code (`immune_connectome.py`, `tcga_stratify_v4.py`, and the Google Colab TCGA-BRCA scripts), build the HTML/JavaScript interactive web app (`index.html`), and double-check my citations against the original papers (which caught a real citation mistake—documented at the bottom of [`references.md`](references.md)). The research questions, biological synthesis, interpretation of results, and decisions about what to include are mine.

---

## Why I Used a "Connectome" Structure
Neuroscientists map the fruit fly brain as a network of neurons and the connections between them to see where signals travel smoothly and where they break down. I borrowed that idea here—except instead of neurons, the nodes are NK cell receptors, cytotoxic molecules, homing chemokines, and tumor microenvironment factors, while the directed edges show how they help or block a cord blood-derived CAR-NK cell trying to eliminate a solid tumor.

## Background
Cord blood is an attractive source for allogeneic NK cell therapy: it is available off-the-shelf, carries a low risk of graft-versus-host disease, and does not require strict HLA matching. Engineering a chimeric antigen receptor (CAR) onto the cell gives it direct recognition against a target tumor antigen.

However, cord blood NK cells start at a developmental disadvantage. Compared to adult peripheral blood NK cells, they express lower levels of activating receptors and cytotoxic machinery (`CD16`, `DNAM-1`, `NKG2C`, `granzyme B`, `perforin`) and higher levels of the inhibitory receptor `NKG2A` (Sarvaria et al., 2017). Even before reaching a tumor, the cell starts out weaker.

## The Three Layers That Stack Up Against It
The core argument of this project is that solid-tumor resistance is not a single isolated obstacle—it is **three interacting layers** that reinforce one another:

- **Layer 1 — The Cell Starts Weak & Struggles to Home:** Low activating receptors and cytotoxic granules paired with high baseline `NKG2A` inhibition limit killing capacity before the cell even encounters tumor defenses (Sarvaria et al., 2017), while low tumor chemokine gradients (`CXCL9`/`CXCL10`) limit `CXCR3`-mediated infiltration.
- **Layer 2 — Chemical Immunosuppression:** The tumor microenvironment secretes `TGF-β1` and expresses `PD-L1`, which directly suppress NK cell signaling, metabolism, and 72-hour persistence (Viel et al., 2016; Hsu et al., 2018; Lee et al., 2025).
- **Layer 3 — Physical Stroma (Which Reinforces Layer 2):** Breast tumors build a dense, stiff wall of cross-linked collagen in the extracellular matrix (`ECM`), driven by `LOXL2` and cancer-associated fibroblasts (`FAP+ CAFs`). A 2026 review (Wu et al.) highlights that mechanical stiffness is not merely a passive wall—it disrupts NK cell anchoring (`CD44`), shifts cells away from cytotoxicity toward cytokine secretion, and separately drives tumor cells to upregulate `PD-L1`. Physical stiffness and chemical suppression feed into each other.

*(Note: Much of the NK-specific mechanobiology evidence in Layer 3 comes from broader solid-tumor models rather than cord blood CAR-NK cells in breast cancer specifically. See **Limitations** below.)*

---

## Empirical Check: TCGA-BRCA Patient Data

### 1. Pathway Co-Expression (`v2.0.0`, $n = 1,082$)
To test how these literature-derived pathways behave in real human breast tumors, I wrote a reproducible Python pipeline querying RNA-seq expression z-scores across **1,082 breast invasive carcinoma patients (TCGA-BRCA)** via cBioPortal, computing Spearman rank correlations ($\rho$) across key stromal, immunosuppressive, and NK effector markers:

![TCGA-BRCA Connectome Correlation Heatmap](tcga_brca_connectome_heatmap.png)

- **Where real patient data supports the model:** Physical extracellular matrix and fibroblast markers (`COL1A1`, `LOX`, `LOXL2`, `FAP`) tightly co-express as a coordinated stromal module ($\rho = 0.65\text{–}0.87$) and correlate positively with `TGFB1` ($\rho = 0.35\text{–}0.59$, strongest for `COL1A1` at $0.59$ and `FAP` at $0.50$), supporting the coupling between stromal remodeling (Layer 3) and TGF-beta–driven suppression (Layer 2) in human breast tumors.
- **Where bulk tumor biology adds nuance:** `CD274` (`PD-L1`) correlates positively with cytolytic effectors `GZMB` and `PRF1` ($\rho = 0.58$) rather than negatively in bulk patient samples. Because bulk RNA-seq averages all cells in a tumor biopsy together, "hot" immune-infiltrated tumors simultaneously contain more cytotoxic lymphocytes (`GZMB`/`PRF1`) and more interferon-induced `PD-L1` expression—highlighting why single-cell and spatial profiling are essential alongside bulk genomics.

### 2. Empirical TME Resistance Archetypes (`v4.0.0`, $n = 1,100$ Complete Profiles)
Clustering all **1,100 complete 13-gene TCGA-BRCA bulk RNA-seq profiles** (`tcga_stratify_v4.py`) across stromal (`COL1A1`, `LOXL2`, `FAP`), chemokine-homing (`CXCL9`, `CXCL10`, `CCL5`), and checkpoint (`CD274`, `KLRC1`) axes reveals four distinct translational subgroups:

| TME Resistance Archetype | Patients (*n*) | Share | Med `COL1A1` | Med `TGFB1` | Med `CXCL9` | Med `CD274` | Med `KLRC1` | Minimal Effective Regimen |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1) Stroma-Locked & TGF-β1 Coupled** | 146 | 13.3% | +1.28 | +0.70 | -0.28 | -0.20 | -0.25 | Autocrine IL-15 + `LOXL2`/ECM Inhibitor |
| **2) Chemokine-Desert (Poor Homing)** | 520 | 47.3% | -0.38 | -0.44 | -0.46 | -0.43 | -0.36 | Autocrine IL-15 + `CXCR3` Homing Engineering |
| **3) Hot / Checkpoint-Exhausted** | 138 | 12.5% | -0.54 | -0.15 | +1.42 | +1.11 | +0.86 | Autocrine IL-15 + `NKG2A`/`PD-L1` Blockade |
| **4) Low-Barrier / Permissive TME** | 296 | 26.9% | -0.39 | -0.21 | -0.07 | -0.11 | -0.18 | Single-Agent IL-15–Armored CAR-NK |

- **Translational takeaway:** Nearly half of breast tumors (**47.3%**, 520/1,100) are chemokine-desert rather than fibrotic, meaning CAR-NK cells fail primarily due to poor homing (`CXCL9` median $z = -0.46$) rather than collagen stiffness (`COL1A1` median $z = -0.38$). Conversely, only **13.3%** (146/1,100) exhibit dense `COL1A1`/`TGFB1` coupling—showing why patient stratification avoids exposing the remaining **86.7%** of patients to unnecessary ECM-degradation bleeding and metastasis risks.

---

## How to Read the Diagrams & Interactive Simulator
![Cord Blood CAR-NK vs Tumor Microenvironment](immune_connectome.png)
- **Interactive Web App (`index.html` / GitHub Pages):** Select any of the **4 empirical TCGA-BRCA TME archetypes** ($n = 1,100$) to load its median z-score profile, simulate **2D spatial homing (`CXCR3`)** and **0–72h CAR-NK persistence**, or toggle the **5 therapeutic interventions** (`Autocrine IL-15 Armoring`, `CXCR3 Chemokine Receptor Engineering`, `LOXL2/ECM Remodeling Inhibitor`, `TGF-β1 Blockade`, and `NKG2A/PD-L1 Checkpoint Blockade`) using the **toxicity-aware minimal combination regimen optimizer**.
- **Static Network Diagram (`immune_connectome.py`):**
  - **Inside the NK cell:** Amber ring = under-expressed in cord blood NK vs. adult NK; red ring = over-expressed (`NKG2A`).
  - **Edges:** Green = supports NK cytotoxicity; red dashed = suppresses or blocks NK function; brown = builds/stiffens the ECM barrier; magenta dash-dot = upregulates `PD-L1` on tumor cells; blue = therapeutic or genetic intervention.
  - **Intentional simplifications:** `NKG2A` signals through `HLA-E` on target cells, and `PD-L1` binds `PD-1` on activated NK cells; these are drawn as direct edges for visual clarity.

## What Might Actually Help, Based on What I Read
**Biological & Engineering Strategies:**
- **IL-15 priming & autocrine IL-15 armoring:** Priming restores cord blood NK cytotoxicity toward adult levels (Sarvaria et al., 2017), while engineering CAR-NK cells to secrete their own IL-15 sustains in vivo 72-hour persistence (Lee et al., 2025).
- **Chemokine-receptor (`CXCR3`) homing engineering:** Restores directional migration into `CXCL9`/`CXCL10`-low tumors (**47.3%** of the TCGA-BRCA cohort) without needing systemic matrix disruption.
- **Targeted CAR engineering:** Adding a tumor-specific CAR bypasses weak native activating receptors to trigger direct tumor recognition (Lee et al., 2025).
- **ECM & LOXL2 modulation (strictly stratified):** Hyaluronidase improved NK-92 infiltration in a pancreatic tumor model (Wu et al., 2026), and `LOX/LOXL2` inhibition improved T-cell migration and checkpoint response—though indiscriminate matrix degradation carries real bleeding and metastasis risks, and the anti-LOXL2 antibody simtuzumab failed in Phase II clinical trials. Stratifying patients restricts ECM-targeting combinations to the **13.3%** Stroma-Locked subgroup.

**Where Computation Could Help Next:**
- Screening cord blood units for donors with naturally stronger baseline activating receptor profiles (`CD16`, `DNAM-1`, low `NKG2A`).
- Combining single-cell spatial transcriptomics with network modeling to validate patient-level combination predictions alongside CAR-NK infusion.

---

## Limitations — Being Honest About What This Isn't
- **No wet-lab experiments:** I have not performed cell culture, cytotoxicity assays, or flow cytometry. Everything here comes from primary literature synthesis and public computational datasets.
- **Bulk RNA-seq vs. cell-type specificity:** TCGA-BRCA measures bulk tumor tissue, meaning gene expression reflects mixtures of cancer cells, fibroblasts, and infiltrating immune cells rather than isolated CAR-NK cells.
- **Heuristic simulation vs. empirical genomics:** The 72-hour tumor lysis percentages and clinical toxicity risk tiers in `index.html` are mechanistic educational heuristics, kept strictly distinct from the empirical TCGA-BRCA z-scores and Spearman correlations.
- **Cross-tumor extrapolation:** Several Layer 3 mechanobiology mechanisms come from non-breast solid tumors or general NK cell models rather than cord blood CAR-NK cells specifically.
- **Focused scope:** This started with five core papers to build a clear, testable argument rather than an exhaustive systematic review.

## About This Project
I built this project independently to understand how physical and chemical tumor barriers interact in solid-tumor immunotherapy—and to create a free, zero-install learning tool (**OpenConnectome**) so other biology students without coding or wet-lab access can explore cancer immunology and real TCGA genomics visually.

My reading was shaped in part by corresponding with Professor Seokho Kim's lab (Department of Medicinal Biotechnology, Dong-A University), whose work on anti-ErbB3 CAR-NK cells (Lee et al., 2025) is cited in the network and whose newer nanobody CAR-NK research in pancreatic cancer (Jung et al., 2025) provided helpful comparative context. I am now preparing for undergraduate studies in **Life Sciences and Artificial Intelligence** to combine computational modeling with hands-on wet-lab training.

## What I'm Doing Next
- **Single-cell & spatial validation:** Extending the computational analysis from bulk TCGA RNA-seq to single-cell RNA-seq breast cancer datasets to separate NK-intrinsic states from stromal and tumor compartments.
- **Expanding the open-science curriculum:** Adding guided student investigation prompts and additional solid-tumor modules (ovarian and lung cohorts) to the interactive web app.
- **Wet-lab training:** Learning foundational cellular immunology techniques—including cell culture, CAR transduction, and flow cytometry—during my undergraduate degree.

## Sources
Full citation list and citation-audit notes are available in [`references.md`](references.md).
