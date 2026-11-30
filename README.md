# A Leakage-Controlled Single-Channel Sleep-Staging Baseline

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24613326.svg)](https://doi.org/10.5281/zenodo.24613326)

**Status:** published preprint on Zenodo, not peer reviewed · v0.5 · 30 November 2026
**Author:** Eyyüb Güven · [ORCID 0009-0005-6017-8622](https://orcid.org/0009-0005-6017-8622) · eyyub.gvn@gmail.com

This repository contains the manuscript, figures, derived result tables and analysis scripts for a
leakage-controlled benchmark of single-channel sleep staging on Sleep-EDF, including two negative results:

1. a compact 4,789-parameter EEGNet reaches unweighted Cohen's κ = 0.728 ± 0.049 under subject-wise
   five-fold evaluation (quadratic-weighted κ = 0.821 ± 0.069);
2. distillation is metric-dependent: quadratic-weighted evaluation shows no reliable gain, but unweighted
   KD−CE = +0.045 (95% CI [0.020, 0.069], 15/20 subjects, 3 seeds); a quadratic-selection control gives
   +0.055 (CI [0.008, 0.102], 13/20), while quadratic κ stays null (+0.019, p=0.38);
3. mild augmentation fixes mild-noise robustness (κ 0.426 → 0.675) without clean-accuracy loss, while
   strong augmentation costs clean accuracy and worsens motion robustness.

## Build

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

Requires a TeX Live installation with `natbib`, `booktabs`, `graphicx` and `hyperref`. The compiled
PDF is `main.pdf`.

## Contents

| Path | What |
| :--- | :--- |
| `main.tex`, `chapters/` | manuscript source |
| `figures/` | publication figures (PDF + PNG) |
| `references.bib` | verified bibliography (DOIs checked) |
| `scripts/make_figures.py` | regenerates all figures from the result CSVs |
| `data/` | derived result CSVs (no raw EEG) |
| `main.pdf` | compiled preprint |

## Data and code availability

- **Sleep-EDF** is public: PhysioNet, ODC-BY (Kemp et al., 2000; Goldberger et al., 2000). Raw EDF files
  are **not** redistributed here.
- **Derived tables** (per-fold metrics, per-subject κ, robustness grid) are in `data/`.
- **Analysis code** (notebooks, training/quantisation, figure scripts) lives in the lab workspace and is
  mirrored here as `scripts/` and `data/`; the raw training pipeline is reproduced from these files.
- No human participants were recorded for this study. The n=1 consumer-device pilot mentioned in
  Section 5 is deliberately excluded and is not part of this manuscript.

**DOI:** [10.5281/zenodo.24613326](https://doi.org/10.5281/zenodo.24613326)

## Citation

```bibtex
@misc{guven2026sleepbenchmark,
  author = {Güven, Eyyüb},
  title  = {A Leakage-Controlled Single-Channel Sleep-Staging Baseline: Small Models, Metric-Dependent Distillation, and Corruption Robustness for Wearable EEG},
  year   = {2026},
  note   = {Preprint},
  doi    = {10.5281/zenodo.24613326},
  url    = {https://github.com/curiousbrutus/ccl-sleep-benchmark}
}
```

## Licence

Text and figures: CC BY 4.0. Code: MIT (see `LICENSE`).

## Contact

eyyub.gvn@gmail.com · linkedin.com/in/eyyub-gvn
