# Data acquisition

Download datasets yourself from the original providers; do not commit images or credentials.

1. **PBC:** [Mendeley Data, version 1](https://data.mendeley.com/datasets/snkd93bnjr/1), DOI 10.17632/snkd93bnjr.1. The provider identifies 17,092 images in eight groups and CC BY 4.0. This project selects only the five mature WBC classes (10,298 images).
2. **Raabin-WBC:** [official dataset portal](https://raabindata.com/), specifically the double-labelled cropped WBC classification images with Train, Test-A and Test-B. Consult the [original paper](https://www.nature.com/articles/s41598-021-04426-x) and provider terms before use. Do not substitute segmentation data or the full raw-slide collection.

The historical run used Kaggle copies. A provider download is not assumed byte-identical: confirm class mappings, counts and split membership before comparing results. No source-image content hashes were supplied, so exact image identity cannot be independently certified here.

Expected layout (capitalisation of recognised class aliases is flexible):

```text
PBC_dataset_normal_DIB/
  basophil/ eosinophil/ lymphocyte/ monocyte/ neutrophil/
raabin/
  Train/    # five class folders
  Test-A/   # five class folders
  Test-B/   # lymphocyte and neutrophil folders only
```

Set `WBC_PBC_ROOT` and `WBC_RAABIN_ROOT` to these two roots. PBC may contain the three unused groups; indexing selects the five specified classes. Preserve the original image filenames and ordering. Keep dataset folders outside the repository or under ignored `data/`.

| Partition | Images | Role |
|---|---:|---|
| PBC train | 7,208 | Source training |
| PBC validation | 1,545 | Source epoch/hyperparameter selection |
| PBC test | 1,545 | Held-out source evaluation |
| Raabin training pool | 8,648 | Unlabelled AdaBN / labelled few-shot subset |
| Raabin validation | 1,527 | Historical split, not fixed-budget few-shot selection |
| Raabin Test-A | 4,339 | Held-out target evaluation |
| Raabin Test-B | 2,119 | Two-true-class imaging stress test |

The notebook checks counts and path disjointness. These checks do not prove patient disjointness or rule out visually duplicated images. Never publish manifests containing individual image filenames or any patient identifiers. Source links checked 14 December 2026.
