# Supplementary S6. FDR family-definition sensitivity

All values were recomputed from `data/verification_fdr_independent12.csv` and `analysis_master_v3.csv` by `scripts/recompute_family_definition.py` and `scripts/verify_family_definition.py`.

## 12-pair family

BH q values use the 12 primary p values. BY q values use the same p values under arbitrary dependence.

| Pair | p | qBH(12) | qBY(12) | BH(12) | BY(12) |
|---|---:|---:|---:|---|---|
| Mesothelioma–SEV | 1.8431e-16 | 2.2117e-15 | 6.8633e-15 | Yes | Yes |
| Kaposi–HIV | 1.2598e-04 | 5.0391e-04 | 1.5637e-03 | Yes | Yes |
| Nasopharynx–smoking | 8.4123e-03 | 2.5237e-02 | 7.8315e-02 | Yes | No |
| Vulva–smoking | 4.8264e-01 | 5.2651e-01 | 1.0000 | No | No |
| Vagina–smoking | 2.6301e-01 | 3.7405e-01 | 1.0000 | No | No |
| Penis–smoking | 2.8121e-01 | 3.7405e-01 | 1.0000 | No | No |
| Myeloma–obesity | 1.7999e-01 | 3.5997e-01 | 1.0000 | No | No |
| Myeloma–diabetes | 3.1170e-01 | 3.7405e-01 | 1.0000 | No | No |
| Myeloma–inactivity | 3.0241e-01 | 3.7405e-01 | 1.0000 | No | No |
| Hodgkin–HIV | 6.1647e-01 | 6.1647e-01 | 1.0000 | No | No |
| Gallbladder–obesity | 1.7937e-01 | 3.5997e-01 | 1.0000 | No | No |
| Gallbladder–diabetes | 2.1983e-05 | 1.3190e-04 | 4.0931e-04 | Yes | Yes |

Summary: BH 4/12; BY 3/12. The single classification change is nasopharynx–smoking.

## Cluster-reduced BH sensitivity

Representative families retaining one pair per cancer or per exposure retained all four BH decisions (mesothelioma–SEV, Kaposi–HIV, gallbladder–diabetes and nasopharynx–smoking). Cluster reduction is a BH sensitivity only; it does not restore the nasopharynx BY decision.

## 11-pair family after applying the M4 rule symmetrically

The M4 construct-overlap rule excludes PAF rows and, in the symmetric application, mesothelioma–SEV. The remaining 11 pairs give BH 3/11 and BY 2/11. In this family nasopharynx–smoking has qBH=0.030845 and qBY=0.093148.
