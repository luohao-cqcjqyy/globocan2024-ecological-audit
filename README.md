# Repository package: GLOBOCAN 2024 prespecified-pair ecological audit

Reproducible data and code package for the BMC Medical Research Methodology manuscript. It contains official-data-derived CSVs, analysis scripts, supporting tables, the timestamped protocol and dated crosswalk, the Figure 1 source image, and a checksum manifest. All numerical results in the manuscript were recomputed from the CSVs in `data/` and the scripts in `scripts/`. No individual-level or unpublished data are included.

Archived copy (Zenodo, byte-for-byte matching this repository): https://doi.org/10.5281/zenodo.24974564 . This is the Zenodo concept DOI, which always resolves to the latest archived version; use it for citation and reproducibility. Earlier version-specific deposits contain older file sets and are superseded.

## Contents

- `manuscript_BMC_MRM.docx`: revised manuscript corresponding to this package.
- `data/`: official-data-derived CSVs and master/verification tables derived from them.
- `scripts/`: data acquisition, dataset construction and recomputation scripts.
- `results/`: recomputed outputs for the multiplicity, zero-count and construct-overlap checks.
- `supplementary/`: S1–S8 supporting tables referenced in the manuscript.
- `Figure1_source.png`: source image of the three-panel specification display embedded in the manuscript.
- `protocol_v1.0_2026-12-02.md` and `protocol_crosswalk_addendum.md`: timestamped protocol and dated crosswalk (Additional file 1).
- `CITATION.cff`: machine-readable citation metadata.
- `DATA_SOURCES.md`: official source versions, endpoints and access dates.
- `REPRODUCE.md`: recommended recomputation order.
- `MANIFEST.csv`: relative path, byte size and SHA-256 checksum of every packaged file.

## Provenance boundary

The study uses publicly available aggregate country-level data. GLOBOCAN 2024 base estimates are not reproduced in this package; the package contains official-data-derived CSVs used for the ecological analysis. No national registry microdata were obtained, and no registry DOI or deposition number is claimed. The timestamped protocol and dated crosswalk addendum are supplied as Additional file 1; the addendum does not back-date any item.

## Verification

Run `python3 scripts/verify_manifest.py` from the package root to verify every checksum in `MANIFEST.csv` (excluding the manifest itself).
