# REPRODUCE

The scripts require Python 3.13 with `pandas`, `numpy`, `scipy` and `statsmodels`. Most acquisition and audit scripts still carry their original working-directory paths; edit those constants to the local package root before rerunning acquisition or rebuild steps. The derived CSVs are included so that all reported statistics can be verified without re-accessing official APIs.

## Suggested order

1. Verify packaged files: `python3 scripts/verify_manifest.py`.
2. Rebuild only if official endpoints must be refreshed:
   `fetch_gco_data.py`, `fetch_who_gho.py`, `fetch_iarc_infection_paf.py`, `fetch_nasa_uvi.py`, `fetch_uvi_windows.py`, `fetch_asbestos.py`.
3. Rebuild master tables if needed, in this order:
   `build_dataset.py`, `build_enhanced_dataset.py`, `build_gbd_enhanced_dataset.py`.
4. Regenerate the primary analysis outputs: `run_analysis_v3.py`, `analyze_asbestos.py`.
5. Recompute the reported statistics and sensitivity checks:
   `recompute_verification.py`, `bmc_recompute_partial.py`, `bmc_mdes_dependence.py`, `recompute_cluster_robustness.py`, `recompute_family_definition.py`, `verify_family_definition.py`, `audit_M1_within_strata.py`, `audit_comtrade_zero_sensitivity.py`, `audit_jackknife_interaction.py`, `audit_registration_quality.py`.
6. Compare the outputs in `results/` and `data/` with Tables 3–7 and S1–S8.

## Key truth checks

- `results/bh_by_12.csv`: BH 4/12; BY 3/12; nasopharynx–smoking qBH=0.025237, qBY=0.078315.
- `results/family_redefinition_truth.csv`: 11-pair family BH 3/11; BY 2/11.
- `results/construct_overlap.csv`: ρ(SEV, mesothelioma ASIR)=0.6235; ρ(SEV, ASMR)=0.6034; ρ(ASIR, ASMR)=0.9788; partial ρ(SEV, ASIR | ASMR)=0.2015; partial ρ(SEV, ASIR | ASMR, HDI)=0.0994 (p=0.192).
- `data/analysis_master_v3.csv` SHA-256: `1be6e22d55e8d1a767e73c5677e983f028f4a49171cd62748b93155286b97de5`.
- `data/gco2024_popmeta.csv` SHA-256: `03916ad5de012d6f2df707e59369f1dc62199d674fd937f2f53106988374185d`.
