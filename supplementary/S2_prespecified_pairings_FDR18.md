# Supplementary Material S2 — Prespecified pairings and original 18-pair FDR run

Eight prespecified rare cancer–exposure groups yielded 20 tabulated pair rows. The original 18-pair Benjamini–Hochberg run is retained here for transparency. The prespecified-pair FDR family used in the manuscript is narrower: exactly 12 independent-exposure pairs. Excluded from that family are the PAF internal-consistency rows (their numerators share the GLOBOCAN incidence numerator used as the outcome), the UN Comtrade sensitivity pair, and the two exploratory pairs (HPV vaccination and NASA UVI). The `q (18-pair BH)` column below is descriptive for rows outside the primary family and is **not** used for FDR decisions there; the `q (12-pair prespecified)` column is the value reported in the manuscript for the 12 primary pairs. All 12 pairs retain the same BH significance classification under the 18-pair and 12-pair BH definitions only. This equivalence does not extend to BY correction, under which three pairs remain significant and nasopharynx–smoking has qBY=0.0783. Applying the M4 construct-overlap rule to SEV as well as PAF gives an 11-pair family with three BH-significant and two BY-significant pairs. Note that the `fdr` flag in `verification_all_pairs.csv` is a legacy significance flag and is **not** the family-membership indicator; family membership is taken from `verification_fdr_independent12.csv`.

| Pair | n | ρ (95% CI) | β (HC3 SE) | β 95% CI | P | q (18-pair BH) | q (12-pair prespecified) | Prespecified family |
|---|---:|---|---|---|---:|---:|---:|---|
| P1 Mesothelioma – GBD asbestos SEV | 177 | 0.620 (0.496–0.732) | 0.1427 (0.0173) | 0.109–0.177 | 1.84e-16 | 1.66e-15 | 2.21e-15 | Yes |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | 184 | 0.973 (0.960–0.979) | 0.3824 (0.0829) | 0.220–0.545 | 3.98e-06 | 1.43e-05 | — | No |
| P3 Nasopharynx – EBV PAF | 184 | 0.684 (0.593–0.757) | 0.6220 (0.0642) | 0.496–0.748 | 3.37e-22 | 6.07e-21 | — | No |
| P4 Vulva – HPV PAF | 184 | 0.028 (-0.127–0.181) | 0.0742 (0.0143) | 0.046–0.102 | 2.11e-07 | 9.48e-07 | — | No |
| P4 Vagina – HPV PAF | 184 | 0.271 (0.129–0.411) | 0.0408 (0.0129) | 0.015–0.066 | 0.002 | 0.004 | — | No |
| P4 Penis – HPV PAF | 184 | 0.044 (-0.110–0.200) | 0.1153 (0.0188) | 0.078–0.152 | 9.21e-10 | 5.53e-09 | — | No |
| P6 Hodgkin lymphoma – EBV PAF | 184 | -0.032 (-0.192–0.133) | 0.1333 (0.0747) | -0.013–0.280 | 0.074 | 0.133 | — | No |
| P2 Kaposi sarcoma – HIV prevalence | 142 | 0.404 (0.231–0.551) | 0.1828 (0.0477) | 0.089–0.276 | 0.000 | 0.000 | 0.001 | Yes |
| P3 Nasopharynx – smoking | 158 | 0.122 (-0.029–0.272) | 0.0245 (0.0093) | 0.006–0.043 | 0.008 | 0.017 | 0.025 | Yes |
| P4 Vulva – smoking | 158 | 0.043 (-0.104–0.182) | -0.0075 (0.0107) | -0.029–0.014 | 0.483 | 0.511 | 0.527 | Yes |
| P4 Vagina – smoking | 158 | -0.206 (-0.365–-0.038) | -0.0078 (0.0070) | -0.021–0.006 | 0.263 | 0.351 | 0.374 | Yes |
| P4 Penis – smoking | 158 | 0.037 (-0.128–0.190) | 0.0135 (0.0125) | -0.011–0.038 | 0.281 | 0.351 | 0.374 | Yes |
| P5 Multiple myeloma – obesity | 179 | 0.355 (0.219–0.475) | 0.0064 (0.0048) | -0.003–0.016 | 0.180 | 0.270 | 0.360 | Yes |
| P5 Multiple myeloma – diabetes | 179 | 0.166 (0.007–0.314) | 0.0104 (0.0103) | -0.010–0.031 | 0.312 | 0.351 | 0.374 | Yes |
| P5 Multiple myeloma – physical inactivity | 178 | 0.282 (0.149–0.409) | 0.0034 (0.0033) | -0.003–0.010 | 0.302 | 0.351 | 0.374 | Yes |
| P6 Hodgkin lymphoma – HIV prevalence | 142 | -0.473 (-0.583–-0.345) | -0.0086 (0.0171) | -0.042–0.025 | 0.616 | 0.616 | 0.616 | Yes |
| P7 Gallbladder – obesity | 179 | 0.205 (0.046–0.353) | 0.0092 (0.0069) | -0.004–0.023 | 0.179 | 0.270 | 0.360 | Yes |
| P7 Gallbladder – diabetes | 179 | 0.325 (0.192–0.448) | 0.0425 (0.0100) | 0.023–0.062 | 2.20e-05 | 6.59e-05 | 0.000 | Yes |
| P4 Vulva – HPV vaccination (exploratory) | 121 | 0.116 (-0.063–0.286) | 0.0048 (0.0027) | -0.000–0.010 | 0.073 | — | — | No |
| P8 Melanoma – NASA CERES UVI (exploratory) | 180 | -0.615 (-0.705–-0.505) | -1.4264 (0.1965) | -1.812–-1.041 | 3.93e-13 | — | — | No |

Total rows: 20; rows in the prespecified 12-pair family: 12. All values were regenerated in one pass from `analysis_master_v3.csv`; see Supplementary S4 for full precision.
