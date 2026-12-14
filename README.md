# Does a Blood Cell Classifier Travel?

**Cross-laboratory generalisation of white blood cell classification: PBC → Raabin-WBC.**

A near-perfect score in one laboratory does not guarantee transfer to another. Across three seeds, fully fine-tuned ResNet-18 scored **0.9931 macro-F1 on PBC** and **0.2082 on Raabin Test-A**. Colour augmentation and limited target-labelled fine-tuning recovered part of the gap, with important limits on interpretation.

## Results at a glance

| Method | PBC macro-F1 | Raabin Test-A macro-F1 | Target training labels |
|---|---:|---:|---:|
| ResNet-18, full fine-tuning | 0.9931 ± 0.0013 | 0.2082 ± 0.0232 | 0 |
| EfficientNet-B0, full fine-tuning | 0.9934 ± 0.0008 | 0.3239 ± 0.0838 | 0 |
| ResNet-18, frozen backbone | 0.8549 ± 0.0133 | 0.4030 ± 0.0130 | 0 |
| ResNet-18, hue jitter 0.10* | 0.9939 ± 0.0008 | 0.6438 ± 0.0127 | 0 |
| ResNet-18, AdaBN | 0.6076 ± 0.1297 | 0.5063 ± 0.0230 | 0 (8,640 unlabelled) |
| ResNet-18, fixed-budget fine-tuning | 0.8637 ± 0.1335 | 0.7190 ± 0.0585 | 100 |

Mean ± sample SD across seeds 42, 123 and 2026. These are historical saved results, not a new training run. *Hue 0.10 was explored after inspecting target-test performance; it is not a prospectively selected target-blind result. Few-shot and AdaBN are target-adaptation experiments, distinct from source-only generalisation.

![Per-class transfer deterioration](figures/rev5_cell14_output131.png)

Neutrophils and monocytes showed the largest baseline F1 drops. Image-level splits do **not** establish patient-disjointness. This is a research project, not a clinical classifier.

## Start here

- [Canonical Rev5 notebook](notebooks/01_wbc_cross_lab_rev5.ipynb): standalone training, evaluation, adaptation and tuning.
- [Public report](reports/WBC_Public_Report.pdf): original report body with an explanatory replacement cover; student-ID cover and cell-image appendix omitted.
- [Data acquisition and layout](docs/DATA.md).
- [Setup and reproduction](docs/REPRODUCIBILITY.md).
- [Experiment definitions and evidence](docs/EXPERIMENTS.md).
- [Provenance and changes](docs/PROVENANCE.md), [publication audit](docs/PUBLICATION_AUDIT.md), [licensing guidance](docs/LICENSING.md).

## Quick start

Use Python 3.11 or 3.12 and a CUDA GPU for the full study. Download the datasets separately using the instructions above.

```bash
python3 -m venv .venv
source .venv/bin/activate
# Install the matching torch and torchvision packages for your machine first.
python -m pip install -r requirements.txt
export WBC_PBC_ROOT="/absolute/path/to/PBC_dataset_normal_DIB"
export WBC_RAABIN_ROOT="/absolute/path/to/raabin"
export WBC_OUTPUT_DIR="/absolute/path/to/private/wbc_run"
python -m jupyter lab notebooks/01_wbc_cross_lab_rev5.ipynb
```

Run all cells in order. Missing models train automatically. No project checkpoints are required for a fresh run; ImageNet weights need internet or a trusted local cache. Existing external checkpoint import is disabled by default. The full study performs 42 model/seed evaluations and a six-setting sensitivity grid.

For a reduced pipeline check, set `export WBC_SMOKE_TEST=1` before launching Jupyter. This still trains on full datasets and is not a tiny fixture test. Its results must not be presented as the final study.

## Repository contents

```text
notebooks/                 Canonical notebook and stripped development history
results/rev3/              Historical aggregate CSV exports
results/rev4/              Original aggregate CSVs, including full-precision core results
results/rev5/              Tables recovered from saved notebook displays (rounded)
figures/                   Original aggregate charts recovered from Rev5
reports/                   Public report, without cell imagery or student-ID cover
docs/                      Protocol, data, evidence mapping and release audit
scripts/                   Offline checks and notebook runner
```

The original Rev5 results ZIP was not found. Its executed notebook records completion without saved errors; five core methods also agree with full-precision Rev4 CSVs. Extended Rev5 values retain displayed precision only. No unavailable predictions, weights, results or figures have been fabricated. The publication copy has passed static/evidence checks; GPU training has **not** been rerun during repository preparation.

No datasets, per-image predictions, checkpoints, credentials or cell photographs are included. Source hashes preserve provenance without distributing private originals. No open-source licence is granted yet; see licensing guidance before reusing the code.
