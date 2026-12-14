# Reproduction and environment

## Install

Create a Python 3.11/3.12 environment. Install a matching `torch` / `torchvision` pair using the [official PyTorch installation selector](https://pytorch.org/get-started/locally/) for your CPU or CUDA hardware, then install `requirements.txt`. The saved run printed `torch 2.11.0+cu130`; the other original dependency versions were not recorded. The compatibility ranges are an installation starting point, not a tested historical lockfile. Capture your actual environment with `python -m pip freeze > /private/run/location/environment.txt`.

A CUDA GPU is recommended. No runtime, VRAM minimum or exact cross-platform reproducibility has been verified. CPU fallback exists but full training may be slow. Set dataset/output environment variables as shown in README. `.env.example` is documentation; it is not loaded automatically.

## Execute

Use Jupyter and Run All, or run:

```bash
python scripts/run_notebook.py --output /absolute/path/to/private/executed.ipynb
```

Set `WBC_OUTPUT_DIR` to a fresh private directory for each dataset or configuration. Keep `WORKERS=0` unless you have validated another setting. `WBC_SMOKE_TEST=1` reduces methods/seeds but does not subsample images. Its output is not final evidence.

The default full run includes 14 configurations × 3 seeds, Test-B evaluation, a 3-learning-rate × 2-resolution grid and aggregate/per-class summaries. Original ImageNet pretrained weights are downloaded by torchvision; provide internet or a trusted cache.

## Checkpoints and cache

Fresh training is the default. To reuse your own trusted historical weights, set `WBC_IMPORT_CHECKPOINTS=1` and optionally `WBC_CHECKPOINT_ZIP` to their archive. Loading historical checkpoints uses Python pickle (`weights_only=False`): do not enable import for untrusted files. This repository distributes no model weights. Path-dependent historical signatures may reject relocated inputs; prefer a fresh run rather than bypassing verification.

The publication copy ties prediction caches to split membership and checkpoint SHA-256; the original notebook only checked array lengths. Image files changing in-place are not detected by the path-membership hash. Use a new output folder if data changes. Historical checkpoint metadata is weaker than new Rev5 metadata. Original history notebooks are reference material, not the recommended execution entry point.

## Verification status

Offline notebook syntax, output stripping, file-size/privacy rules, evidence mapping and core result agreement are checked by `python scripts/verify_repository.py`. These checks cannot validate training behaviour, dataset integrity or scientific claims by themselves. The modified canonical notebook has not been executed against datasets during preparation. Full numerical reproduction remains to be performed on the intended GPU environment; RNG/library changes and fresh retraining can change results.

Keep per-image outputs, dataset manifests and weights private even though the experiment exports them locally. Review aggregate outputs before adding anything to Git.
