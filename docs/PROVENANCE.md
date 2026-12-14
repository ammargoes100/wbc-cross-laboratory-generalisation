# Provenance and publication edits

The source inventory records SHA-256 hashes, file sizes, execution/error counts, exact duplicates and code hashes for all WBC-named notebook files and result archives found in Downloads, plus the project PDF/report references. It is an inventory of locally available files, not a claim that no other version exists elsewhere. The referenced chat mentioned nine notebooks; local inspection found additional copies.

**Canonical source:** `wbc-domain-generalisation-rev5-completion.ipynb`. All eleven code cells have execution counts, no saved error outputs, and the final audit records completion. Its cell source exactly matches `wbc_domain_generalisation_rev5_completion.ipynb`, the unexecuted template. Seven distinct code versions are retained under `notebooks/history`; exact code duplicates are represented once. See `notebook-map.json` and `source-inventory.json` for mapping. Filename order does not determine canonical status.

Rev4's executed notebook retains an error in its original source file, despite later successful cells. Earlier Rev2 also has a failed copy. One `.xpynb` file is invalid JSON. These original outputs are not shipped. Original files in Downloads were left unchanged.

## Changes to the runnable publication copy

1. Removed notebook outputs, attachments and metadata; retained cell source except explicit changes below.
2. Replaced personal Kaggle checkpoint paths with generic paths.
3. Added environment-variable dataset roots, output location and smoke-test selection.
4. Disabled automatic external checkpoint discovery/import unless explicitly enabled for trusted files.
5. Bound prediction caches to checkpoint bytes and split membership, preventing reuse based on equal array lengths alone.

These are publication/reproducibility changes, not newly executed experimental evidence. Historical numbers come from the original executed notebook and aggregate archives. A rerun is needed to validate the modified training pipeline end to end.

## Reports and figures

The final PDF was used as the report source. Its cover contains a student identifier and university branding; the qualitative appendix contains dataset cell photographs. The public PDF replaces the cover with a release note and omits that appendix page, retaining original numbering and the remaining report body. The original PDF and editable report drafts are not published. The release note explains omitted material and evidence limitations.

Original aggregate charts are exported from Rev5 only. Grad-CAM overlays, live-demo imagery, per-image prediction tables and checkpoint archives are excluded. No unavailable outputs are recreated. `evidence-map.json` gives every exported numerical/chart artifact a source.
