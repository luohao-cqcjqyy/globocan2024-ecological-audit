# Supplementary S7. Mesothelioma zero ASIR: n(ρ) versus n(β)

All counts were recomputed from `data/analysis_master_v3.csv`.

| Sample | Total countries with data | ASIR=0 | ASIR>0 | Used for |
|---|---:|---:|---:|---|
| All GLOBOCAN 2024 countries with mesothelioma ASIR | 186 | 52 | 134 | Descriptive zero prevalence |
| Countries with both mesothelioma ASIR and GBD asbestos SEV | 177 | 47 | 130 | Spearman ρ; zeros as tied lowest ranks |
| Complete-case sample with HDI and SEV for regression | 174 | 46 | 128 | β regression and detection-floor sensitivity |

In the 177-country sample, median SEV was 0.4209 in the 47 zero-ASIR countries and 1.1272 in the 130 positive-ASIR countries. Mann–Whitney U=1849 for the zero-group comparison (one-sided p=3.11×10⁻⁵). Setting the 46 zeros in the 174-country complete-case sample to the detection floor ASIR=0.01 gave β=0.1634 (95%CI 0.1214–0.2054, p=2.3×10⁻¹⁴), directionally identical to the positive-only β=0.1427 (n=128).

The zero counts are sample-specific. The manuscript reports 52 zeros only for the 186-country full sample, 47 for the 177-country ρ sample, and 46 for the 174-country complete-case model.
