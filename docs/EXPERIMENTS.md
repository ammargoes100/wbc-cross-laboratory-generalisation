# Experiments and interpretation

Class order: basophil, eosinophil, lymphocyte, monocyte, neutrophil. Fixed stratified image split seed: 42. Training seeds: 42, 123, 2026. Default input: 224 × 224, ImageNet normalisation; batch 32; AdamW weight decay 1e-4; up to five source epochs and patience two. Frozen heads use LR 1e-3 and inference-mode backbone BatchNorm; full models use LR 1e-4.

| Family | Comparisons | Selection / target exposure |
|---|---|---|
| Architectures | ResNet-18, EfficientNet-B0; frozen/full | PBC validation |
| Augmentation | Hue 0.00 / 0.03 / 0.10, blur/scale, grayscale | PBC validation; hue 0.10 target-inspected exploration |
| AdaBN | Baseline, hue 0.00, blur/scale parents | Unlabelled Raabin pool; 8,640 images in complete batches |
| Few-shot | 25 / 100 balanced labels | Fixed two epochs, no labelled target-validation checkpoint selection |
| Sensitivity | LR 5e-5 / 1e-4 / 2e-4 × 128 / 224 | Seed 42, up to three epochs, PBC validation selects winner |
| Stress test | All Rev5 models on Test-B | Two true classes, retain all five prediction labels |

The sensitivity winner was LR 5e-5 at 224, with displayed PBC validation F1 0.9945, PBC test F1 0.9924 and Test-A F1 0.1293. Source validation success therefore did not imply improved transfer. Displayed learning-rate numbers in the recovered grid CSV are rounded by the original table; read the exact rate from `setting` or this protocol, not the rounded numeric column.

## Evidence hierarchy

`results/rev4` contains original aggregate CSV bytes. Its five core methods match the Rev5 displayed summaries within rounding. `results/rev5` contains HTML-display extractions, explicitly named `_display.csv`; do not treat those rounded values as full-precision exports. `docs/evidence-map.json` records source notebook cell/output indices (zero-based) or archive members. The three PNG figures are original embedded aggregate charts, not newly generated scientific evidence.

The executed Rev5 completion cell reports 42 evaluations, 42 Test-B evaluations, six grid cells and 52 checkpoints. Those model files and the Rev5 result archive were not available for independent recomputation. A saved completion message is evidence of the recorded run, not a new reproduction certificate.

## Limitations that must travel with the results

- No verified patient-disjoint split; path disjointness is weaker.
- Only one source/target laboratory pair; rare classes are small.
- Training-seed SD is not a patient-level or new-hospital confidence interval.
- Hue selection and cost-benefit ordering are exploratory after target inspection.
- The earlier Rev3 0.802 few-shot score used a different selection protocol; do not substitute it for the fixed-budget three-seed 0.719 result.
- Corrected grayscale applies grayscale at both training and evaluation. Legacy grayscale is not interchangeable.
- Test-B restricted F1 cannot be directly compared with five-class Test-A F1; compare the matched two-class Test-A subset.
- Historical reverse-direction and logistic-regression checks are supplementary, single-seed evidence, not full Rev5 repeated-seed benchmarks.
- The published report retains original wording and AI-use declarations; exact AI model names in that historical declaration have not been independently verified.
