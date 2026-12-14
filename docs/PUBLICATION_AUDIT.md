# Publication audit — 14 December 2026

## Release status

Public visibility explicitly approved by the project owner in this chat. Published through GitHub Desktop on 14 December 2026 at https://github.com/ammargoes100/wbc-cross-laboratory-generalisation. The Desktop publication dialog had “Keep this code private” unchecked. The initial release commit is `9cfc17a`; local main tracks origin/main. GitHub Desktop used the configured GitHub noreply commit identity. The GitHub integration was not used.

## Notebook and provenance review

- Enumerated WBC-named notebook versions, malformed export and result/checkpoint archives in Downloads; searched other top-level downloaded notebooks for Raabin/PBC project references, with no additional matches.
- Canonical Rev5 executed/template sources match. Eleven executed code cells, zero saved errors; completion records 42 model/seed evaluations and six tuning settings.
- Eight publication notebooks (one adapted canonical entry point plus seven distinct historical code versions) parse statically with outputs cleared.
- Original files are unchanged. SHA-256 inventory and source-to-export mappings are included; the proposal filename was redacted to remove the student ID.

## Numerical evidence

- Recomputed means and sample SDs for five core methods from original Rev4 per-seed CSVs; they match the full-precision summary.
- Compared those five summaries with Rev5's rounded displays; all agree within display rounding.
- Verified hashes of original exported aggregate CSV bytes.
- Extended Rev5 tables are recovered displays, not full-precision raw exports. Original Rev5 results ZIP and new weights are missing; full rerun not performed.
- Tested prediction cache reuse and invalidation for changed model bytes, changed split membership and legacy unidentified caches. One focused test passes without loading medical data or torch.

## Privacy, secret and artifact review

- No raw dataset images, cell-image overlays, per-image tables/arrays, weights or archives included.
- Notebook outputs, embedded attachments and private notebook metadata removed. Personal Kaggle paths replaced with generic paths.
- Report student-ID cover and raw-cell appendix omitted; metadata cleared and retained pages visually reviewed. Public report retains original pagination and disclosure; its replacement cover explains omissions.
- Targeted scans found no remaining student identifiers, local home paths, common credential patterns or private-key blocks in publication text. This is a targeted review, not an exhaustive guarantee of secret absence.
- All release files are below 10 MiB. Aggregate chart images were visually checked. Source archive/model sizes are documented only in the inventory; their contents are not included.
- `.gitignore` excludes local credentials, datasets, execution outputs, model weights and image-level artifacts. Explicit staging review is still required for future additions.

## Reproducibility limits

The publication notebook has syntax and cache-unit checks, not a fresh end-to-end training run. Historical non-torch dependency versions were unavailable; requirements are compatibility ranges rather than a recovered lockfile. Patient-level disjointness and source-image identities were not verified. These limits are stated in the README and protocol documentation.

## Licensing

No licence was selected on the owner's behalf. `LICENSING.md` explains options and boundaries. The repo must not advertise an open-source licence until one is deliberately chosen.
