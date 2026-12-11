# Supplementary S4. Master numerical verification table

All values below were regenerated in one pass from `analysis_master_v3.csv` by `recompute_verification.py`
on 2026-12-04. Every p value, rho, beta and confidence interval in the manuscript is taken from this table.

## S4.1 All primary and exploratory pairs (recomputed)

| Pair | n | rho | 95%CI | beta | HC3 SE | beta 95%CI | p | q (18-pair BH) | FDR |
|---|---:|---:|---|---:|---:|---|---:|---:|---|
| P1 Mesothelioma – GBD asbestos SEV | 177 | 0.6205 | 0.4962–0.7316 | 0.1427 | 0.0173 | 0.1088–0.1767 | 1.84e-16 | 1.66e-15 | Yes |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | 184 | 0.9725 | 0.9599–0.979 | 0.3824 | 0.0829 | 0.2199–0.5449 | 3.98e-06 | 1.43e-05 | Yes |
| P3 Nasopharynx – EBV PAF | 184 | 0.6842 | 0.5929–0.757 | 0.622 | 0.0642 | 0.4962–0.7478 | 3.37e-22 | 6.07e-21 | Yes |
| P4 Vulva – HPV PAF | 184 | 0.0282 | -0.1274–0.1809 | 0.0742 | 0.0143 | 0.0462–0.1022 | 2.11e-07 | 9.48e-07 | Yes |
| P4 Vagina – HPV PAF | 184 | 0.2707 | 0.1285–0.4105 | 0.0408 | 0.0129 | 0.0155–0.066 | 0.0016 | 0.0035 | Yes |
| P4 Penis – HPV PAF | 184 | 0.044 | -0.1096–0.1997 | 0.1153 | 0.0188 | 0.0784–0.1522 | 9.21e-10 | 5.53e-09 | Yes |
| P6 Hodgkin lymphoma – EBV PAF | 184 | -0.0324 | -0.192–0.133 | 0.1333 | 0.0747 | -0.013–0.2797 | 0.0742 | 0.1335 | No |
| P2 Kaposi sarcoma – HIV prevalence | 142 | 0.4037 | 0.2312–0.551 | 0.1828 | 0.0477 | 0.0894–0.2763 | 0.000126 | 0.000324 | Yes |
| P3 Nasopharynx – smoking | 158 | 0.1217 | -0.0293–0.2718 | 0.0245 | 0.0093 | 0.0063–0.0428 | 0.0084 | 0.0168 | Yes |
| P4 Vulva – smoking | 158 | 0.043 | -0.1037–0.1825 | -0.0075 | 0.0107 | -0.0286–0.0135 | 0.4826 | 0.511 | No |
| P4 Vagina – smoking | 158 | -0.2056 | -0.3655–-0.0378 | -0.0078 | 0.007 | -0.0215–0.0059 | 0.263 | 0.3507 | No |
| P4 Penis – smoking | 158 | 0.037 | -0.1276–0.1903 | 0.0135 | 0.0125 | -0.011–0.038 | 0.2812 | 0.3507 | No |
| P5 Multiple myeloma – obesity | 179 | 0.3553 | 0.2194–0.4751 | 0.0064 | 0.0048 | -0.003–0.0158 | 0.18 | 0.27 | No |
| P5 Multiple myeloma – diabetes | 179 | 0.1655 | 0.0073–0.314 | 0.0104 | 0.0103 | -0.0098–0.0307 | 0.3117 | 0.3507 | No |
| P5 Multiple myeloma – physical inactivity | 178 | 0.2824 | 0.149–0.4087 | 0.0034 | 0.0033 | -0.003–0.0098 | 0.3024 | 0.3507 | No |
| P6 Hodgkin lymphoma – HIV prevalence | 142 | -0.4728 | -0.5829–-0.3455 | -0.0086 | 0.0171 | -0.042–0.0249 | 0.6165 | 0.6165 | No |
| P7 Gallbladder – obesity | 179 | 0.2054 | 0.0463–0.3532 | 0.0092 | 0.0069 | -0.0042–0.0227 | 0.1794 | 0.27 | No |
| P7 Gallbladder – diabetes | 179 | 0.325 | 0.1915–0.4482 | 0.0425 | 0.01 | 0.0229–0.0621 | 2.2e-05 | 6.59e-05 | Yes |
| P4 Vulva – HPV vaccination (exploratory) | 121 | 0.1158 | -0.0627–0.286 | 0.0048 | 0.0027 | -0.000449–0.0101 | 0.073 | — | No |
| P8 Melanoma – NASA CERES UVI (exploratory) | 180 | -0.6148 | -0.7048–-0.5055 | -1.4264 | 0.1965 | -1.8116–-1.0412 | 3.93e-13 | — | No |

## S4.2 Confirmatory 12-pair independent-exposure family (q values used in the manuscript)

| Pair | n | rho | beta (HC3 SE) | p | q (12-pair BH) | FDR |
|---|---:|---:|---:|---:|---:|---|
| P1 Mesothelioma – GBD asbestos SEV | 177 | 0.6205 | 0.1427 (0.0173) | 1.84e-16 | 2.21e-15 | Yes |
| P2 Kaposi sarcoma – HIV prevalence | 142 | 0.4037 | 0.1828 (0.0477) | 0.000126 | 0.000504 | Yes |
| P3 Nasopharynx – smoking | 158 | 0.1217 | 0.0245 (0.0093) | 0.0084 | 0.0252 | Yes |
| P4 Vulva – smoking | 158 | 0.043 | -0.0075 (0.0107) | 0.4826 | 0.5265 | No |
| P4 Vagina – smoking | 158 | -0.2056 | -0.0078 (0.007) | 0.263 | 0.374 | No |
| P4 Penis – smoking | 158 | 0.037 | 0.0135 (0.0125) | 0.2812 | 0.374 | No |
| P5 Multiple myeloma – obesity | 179 | 0.3553 | 0.0064 (0.0048) | 0.18 | 0.36 | No |
| P5 Multiple myeloma – diabetes | 179 | 0.1655 | 0.0104 (0.0103) | 0.3117 | 0.374 | No |
| P5 Multiple myeloma – physical inactivity | 178 | 0.2824 | 0.0034 (0.0033) | 0.3024 | 0.374 | No |
| P6 Hodgkin lymphoma – HIV prevalence | 142 | -0.4728 | -0.0086 (0.0171) | 0.6165 | 0.6165 | No |
| P7 Gallbladder – obesity | 179 | 0.2054 | 0.0092 (0.0069) | 0.1794 | 0.36 | No |
| P7 Gallbladder – diabetes | 179 | 0.325 | 0.0425 (0.01) | 2.2e-05 | 0.000132 | Yes |

## S4.3 HDI-stratified results (all pairs, all strata)

| Pair | Stratum | n | rho | p |
|---|---|---:|---:|---:|
| P1 Mesothelioma – GBD asbestos SEV | Low | 33 | -0.0656 | 0.7169 |
| P1 Mesothelioma – GBD asbestos SEV | Medium | 37 | 0.0643 | 0.7055 |
| P1 Mesothelioma – GBD asbestos SEV | High | 42 | 0.1765 | 0.2634 |
| P1 Mesothelioma – GBD asbestos SEV | Very high | 62 | 0.8776 | 8.03e-21 |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | Low | 33 | 0.9851 | 2.81e-25 |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | Medium | 38 | 0.9626 | 5.32e-22 |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | High | 42 | 0.972 | 9.13e-27 |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | Very high | 62 | 0.9417 | 4.44e-30 |
| P3 Nasopharynx – EBV PAF | Low | 33 | 0.804 | 1.75e-08 |
| P3 Nasopharynx – EBV PAF | Medium | 38 | 0.7358 | 1.41e-07 |
| P3 Nasopharynx – EBV PAF | High | 42 | 0.6615 | 1.84e-06 |
| P3 Nasopharynx – EBV PAF | Very high | 62 | 0.6501 | 1.08e-08 |
| P4 Vulva – HPV PAF | Low | 33 | 0.1547 | 0.3899 |
| P4 Vulva – HPV PAF | Medium | 38 | 0.5353 | 0.000534 |
| P4 Vulva – HPV PAF | High | 42 | 0.0191 | 0.9046 |
| P4 Vulva – HPV PAF | Very high | 62 | -0.1528 | 0.2358 |
| P4 Vagina – HPV PAF | Low | 33 | 0.0164 | 0.9279 |
| P4 Vagina – HPV PAF | Medium | 38 | 0.2815 | 0.0869 |
| P4 Vagina – HPV PAF | High | 42 | 0.1452 | 0.3589 |
| P4 Vagina – HPV PAF | Very high | 62 | 0.3112 | 0.0138 |
| P4 Penis – HPV PAF | Low | 33 | 0.4994 | 0.0031 |
| P4 Penis – HPV PAF | Medium | 38 | 0.2033 | 0.2208 |
| P4 Penis – HPV PAF | High | 42 | 0.2942 | 0.0586 |
| P4 Penis – HPV PAF | Very high | 62 | 0.2908 | 0.0218 |
| P6 Hodgkin lymphoma – EBV PAF | Low | 33 | 0.7716 | 1.47e-07 |
| P6 Hodgkin lymphoma – EBV PAF | Medium | 38 | 0.1195 | 0.475 |
| P6 Hodgkin lymphoma – EBV PAF | High | 42 | 0.3731 | 0.015 |
| P6 Hodgkin lymphoma – EBV PAF | Very high | 62 | 0.0022 | 0.9862 |
| P2 Kaposi sarcoma – HIV prevalence | Low | 32 | 0.5213 | 0.0022 |
| P2 Kaposi sarcoma – HIV prevalence | Medium | 31 | 0.5772 | 0.000674 |
| P2 Kaposi sarcoma – HIV prevalence | High | 34 | 0.188 | 0.2871 |
| P2 Kaposi sarcoma – HIV prevalence | Very high | 45 | 0.0667 | 0.6633 |
| P3 Nasopharynx – smoking | Low | 25 | -0.4033 | 0.0456 |
| P3 Nasopharynx – smoking | Medium | 30 | 0.3099 | 0.0956 |
| P3 Nasopharynx – smoking | High | 42 | 0.2895 | 0.0629 |
| P3 Nasopharynx – smoking | Very high | 60 | 0.092 | 0.4843 |
| P4 Vulva – smoking | Low | 25 | 0.0804 | 0.7024 |
| P4 Vulva – smoking | Medium | 30 | -0.2572 | 0.17 |
| P4 Vulva – smoking | High | 42 | 0.0705 | 0.6573 |
| P4 Vulva – smoking | Very high | 60 | 0.1171 | 0.3729 |
| P4 Vagina – smoking | Low | 25 | -0.1494 | 0.476 |
| P4 Vagina – smoking | Medium | 30 | -0.25 | 0.1828 |
| P4 Vagina – smoking | High | 42 | 0.1507 | 0.3409 |
| P4 Vagina – smoking | Very high | 60 | -0.0566 | 0.6673 |
| P4 Penis – smoking | Low | 25 | 0.1379 | 0.5108 |
| P4 Penis – smoking | Medium | 30 | -0.1971 | 0.2966 |
| P4 Penis – smoking | High | 42 | -0.1973 | 0.2105 |
| P4 Penis – smoking | Very high | 60 | 0.2764 | 0.0325 |
| P5 Multiple myeloma – obesity | Low | 33 | 0.1339 | 0.4577 |
| P5 Multiple myeloma – obesity | Medium | 38 | 0.0834 | 0.6186 |
| P5 Multiple myeloma – obesity | High | 43 | 0.0803 | 0.6089 |
| P5 Multiple myeloma – obesity | Very high | 62 | -0.0689 | 0.5945 |
| P5 Multiple myeloma – diabetes | Low | 33 | 0.0114 | 0.9499 |
| P5 Multiple myeloma – diabetes | Medium | 38 | -0.0162 | 0.9231 |
| P5 Multiple myeloma – diabetes | High | 43 | 0.2894 | 0.0598 |
| P5 Multiple myeloma – diabetes | Very high | 62 | -0.3168 | 0.0121 |
| P5 Multiple myeloma – physical inactivity | Low | 33 | -0.0074 | 0.9676 |
| P5 Multiple myeloma – physical inactivity | Medium | 38 | 0.2977 | 0.0694 |
| P5 Multiple myeloma – physical inactivity | High | 43 | 0.2715 | 0.0782 |
| P5 Multiple myeloma – physical inactivity | Very high | 62 | -0.2856 | 0.0244 |
| P6 Hodgkin lymphoma – HIV prevalence | Low | 32 | -0.141 | 0.4414 |
| P6 Hodgkin lymphoma – HIV prevalence | Medium | 31 | 0.0125 | 0.947 |
| P6 Hodgkin lymphoma – HIV prevalence | High | 34 | -0.2828 | 0.1051 |
| P6 Hodgkin lymphoma – HIV prevalence | Very high | 45 | -0.1967 | 0.1954 |
| P7 Gallbladder – obesity | Low | 33 | 0.0654 | 0.7177 |
| P7 Gallbladder – obesity | Medium | 38 | -0.0042 | 0.9802 |
| P7 Gallbladder – obesity | High | 43 | 0.0362 | 0.8178 |
| P7 Gallbladder – obesity | Very high | 62 | 0.1533 | 0.2343 |
| P7 Gallbladder – diabetes | Low | 33 | 0.3989 | 0.0215 |
| P7 Gallbladder – diabetes | Medium | 38 | 0.2991 | 0.0681 |
| P7 Gallbladder – diabetes | High | 43 | 0.1517 | 0.3316 |
| P7 Gallbladder – diabetes | Very high | 62 | 0.313 | 0.0133 |
| P4 Vulva – HPV vaccination (exploratory) | Low | 16 | 0.3979 | 0.1269 |
| P4 Vulva – HPV vaccination (exploratory) | Medium | 21 | 0.1065 | 0.646 |
| P4 Vulva – HPV vaccination (exploratory) | High | 30 | 0.0365 | 0.848 |
| P4 Vulva – HPV vaccination (exploratory) | Very high | 54 | 0.104 | 0.4542 |
| P8 Melanoma – NASA CERES UVI (exploratory) | Low | 33 | -0.2188 | 0.2212 |
| P8 Melanoma – NASA CERES UVI (exploratory) | Medium | 38 | -0.0869 | 0.604 |
| P8 Melanoma – NASA CERES UVI (exploratory) | High | 42 | -0.5199 | 0.000417 |
| P8 Melanoma – NASA CERES UVI (exploratory) | Very high | 62 | -0.6661 | 3.45e-09 |

## S4.4 Key single-value verifications

- Very-high-HDI asbestos–mesothelioma: n=62, rho=0.877626, Spearman p=8.02813×10⁻²¹.
- t approximation: t = rho×sqrt((n−2)/(1−rho²)) = 14.182, two-sided p=8.02813×10⁻²¹ — identical to the exact Spearman p.
- An approximate estimate (rho=0.878 → p≈1.5×10⁻²⁰) differs from the exact p only because rho was rounded to three decimals; no manuscript value changes.
