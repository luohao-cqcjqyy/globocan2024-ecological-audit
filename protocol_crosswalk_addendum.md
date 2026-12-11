# Dated crosswalk addendum (2026-12-07)

## Purpose and status

This addendum accompanies the unchanged timestamped protocol `GLOBOCAN2024_RareCancer_PrespecifiedPair_EcologicalStudy_Protocol_EN.md` (v1.0, 2026-12-02; revision 2026-12-03). It supplies stable audit anchors S7-01–S7-12 for the analysis–protocol crosswalk in the BMC MRM manuscript. It was compiled on 2026-12-07 and does **not** back-date any item or alter the original protocol.

Three status classes are used:

1. **Protocol-specified**: verbatim or directly entailed by the dated protocol.
2. **Crosswalk-documented (2026-12-07)**: derived from protocol pairings but not enumerated as such before extraction; not prospectively registered.
3. **Post hoc sensitivity**: added after the primary results were inspected; all recomputed from the same unchanged official CSVs.

| Anchor | Manuscript item | Documentary source and timing | Status | Consequence for interpretation |
|---|---|---|---|---|
| S7-01 | Eight P1–P8 cancer–exposure groups; ASIR as primary outcome; melanoma–UVI exploratory | Protocol §2.3 and §3.4, 2026-12-02/03 | Protocol-specified | Pairings were fixed before extraction; this does not make the pairs statistically independent. |
| S7-02 | HDI value as covariate and four HDI strata | Protocol §2.2.1, §3.5 and §3.6 | Protocol-specified | Stratification was an analysis plan, not a claim of proven interaction. |
| S7-03 | HDI-adjusted regression with heteroskedasticity-robust SEs and primary adjusted β | Protocol §3.6 specified `ln(ASIR) = β0 + β1·exposure + β2·HDI + β3·ln(pop)` with robust SEs | Protocol-specified framework; final scaling documented below | The concept of an HDI-adjusted primary β is protocol-specified. The final manuscript reports raw-unit β with HC3 SEs, whereas the protocol text standardised exposures by SD; IQR- and SD-scaled β values are reported in Methods and S4. This scaling change is documented here and is not claimed as prospectively fixed. |
| S7-04 | Time-window sensitivity for exposure indicators | Protocol §3.4 and §3.6 specified 10/20-year lag sensitivity for historical exposures | Protocol-specified objective; exact windows crosswalk-documented | The protocol did not enumerate 1995/2000/2010/2022 or designate 2000 as primary. |
| S7-05 | Evidence-layer architecture: external signals, alternative official metric, internal PAF consistency screen | Protocol §2.2.4 and §3.4 required PAF cross-validation; the three-layer label was formalised in this addendum | Crosswalk-documented (2026-12-07) | PAF concordance is internal coherence, not independent validation. The label itself was not registered. |
| S7-06 | Exact 12-pair BH-FDR family | Protocol §3.6 specified BH across seven primary pairs P1–P7, with P8 exploratory; the final 12 exposure-specific pairs were enumerated in the 2026-12-07 crosswalk | Crosswalk-documented deviation | The 12-pair family is derived from protocol pairings but is not the seven-pair family written in the protocol. The original 18-pair BH run is retained in S2. BY changes one classification. |
| S7-07 | Complete HDI-stratified n, ρ and p for each pair; stratum contrasts | Protocol §3.6 required four-stratum analysis and an interaction test; full reporting format formalised in crosswalk | Protocol-specified strata; crosswalk-documented reporting format | All strata are reported; nominal contrasts are descriptive unless a family is stated. |
| S7-08 | M2 jackknife; unequal top-five/top-decile rule | Not specified in the protocol; documented in the 2026-12-07 crosswalk and retained from earlier manuscript revisions | Crosswalk-documented | The size-invariant 10% rule in S7-12 supersedes the unequal rule for classification; the unequal rule is descriptive only. |
| S7-09 | BY correction under arbitrary dependence and cluster-reduced FDR families | Added after the dependence structure was inspected | Post hoc sensitivity, declared in S6 | BH 4/12; BY 3/12. Nasopharynx–smoking loses significance under BY (qBY=0.0783). Cluster-reduced BH families retain all four BH decisions. |
| S7-10 | M3 reframed as reporting freedom; stratified M1 check | Added during revision after strata and estimator disagreements were observed | Post hoc clarification; no new pair | M3 is a reporting failure mode and is excluded from the robustness-failure count. |
| S7-11 | Four Comtrade windows 1995, 2000, 2010, 2022 | Crosswalk, 2026-12-07; 2000 chosen for matched coverage, not prospectively designated primary | Crosswalk-documented | Directional conclusion is window-invariant for 1995 and 2000; no latency claim is made. |
| S7-12 | Size-invariant 10% rule, joint leverage and TOST, two-part zero model, suppression bootstrap, latitude adjustment and Figure 1 | Sensitivity additions, documented item-by-item in the manuscript and this addendum | Post hoc sensitivity | Reported as robustness diagnostics, not confirmatory analyses. No addition created a new cancer–exposure pair. |

## Verification statement

The timestamped protocol is reproduced verbatim in Additional file 1 before this addendum. The checksum of the source protocol used for that reproduction is recorded in the repository `MANIFEST.csv`. No regulatory-registry DOI or deposition number is claimed. The addendum is a transparency document, not a retrospective registration.
