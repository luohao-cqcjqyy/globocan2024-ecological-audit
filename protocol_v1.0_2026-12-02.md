# Prespecified Pairing Ecological Study of Incident Rare Cancers and Country-Level Exposure Factors in GLOBOCAN 2024: Asbestos, HHV8/EBV/HIV, Smoking, and Metabolic Factors

## — Study Protocol

**Manuscript type**: Observational ecological study protocol, intended for journal submission  
**Version**: v1.0  
**Protocol date**: 2026-12-02  
**Data and literature search cut-off**: 2026-12-02  
**Revision date**: 2026-12-03 (version wording, anus site exclusion per official methodology, reference check, OSF wording)  
**Proposed registration platform**: OSF Registries (statistical analysis plan registered and locked before analysis)  
**Reporting guideline**: STROBE statement

> **Authors**: Luo Hao (罗豪)¹, He Wen (何文)¹, Lian Xinyan (连鑫艳)¹, He Juan (何娟)¹, Kuang Junyi (况君沂)¹, Wang Yun (王赟)¹, Wang Jie (王洁)¹  
> ¹ Chenjiaqiao Hospital, Shapingba District, Chongqing, China  
> **Corresponding author**: Jiang Guangde (蒋光德)¹  
> Corresponding author's email, ORCID, and funding information to be supplied by the investigators before submission.  
> **Note**: This document is a study protocol. All "results" are prespecified analysis plans and anticipated outputs and **contain no formal data analysis results**.

---

## Abstract

**Background**: Rare cancers impose a substantial but fragmented evidence base. GLOBOCAN 2024 provides incidence and mortality estimates for 186 countries/territories and 36 cancer types (Cancer Today website; 34 cancers in Sung et al. [20]), but contains no aetiological or exposure variables; country-level exposure data must therefore be obtained from external databases. Most previous studies have reported "incidence–risk factor–Human Development Index (HDI)" ecological associations for a single cancer site at a time. A harmonised framework that spans multiple cancer sites, prespecifies cancer–exposure pairings, and explicitly addresses confounding by GLOBOCAN modelling methods is still lacking.

**Objective**: Among rare cancers that can be separately identified in GLOBOCAN 2024, to test whether prespecified cancer–exposure pairs show consistent ecological dose–response relationships in high-incidence countries, and to evaluate effect modification by HDI category.

**Methods**: Retrospective ecological study with country as the unit of analysis. Outcomes were the 2024 age-standardised incidence rate (ASIR) and mortality rate (ASMR) obtained from the IARC GCO canapi interface. Exposures were country-level indicators from GBD 2023/2021, the WHO Global Health Observatory, UNAIDS, and the 2024 IARC study of infection-attributable cancers. Prespecified pairs: mesothelioma–asbestos; Kaposi sarcoma–HHV8/HIV; nasopharynx–EBV and smoking; vulva/vagina/penis–HPV and smoking (anus excluded: C21 is combined with colorectum in GLOBOCAN 2024); multiple myeloma–obesity/diabetes/physical inactivity; Hodgkin lymphoma–EBV/HIV; gallbladder–metabolic factors; and cutaneous melanoma–ultraviolet radiation. Primary analyses were Spearman rank correlation and multivariable linear regression with ln(ASIR) as the dependent variable and HDI as a covariate. Secondary analyses included HDI stratification, MIR analyses, spatial autocorrelation sensitivity, 10-year exposure lag, and restriction to countries whose incidence and mortality were based on observed/near-observed data. Multiplicity was handled with Benjamini–Hochberg correction. Count-level uncertainty intervals in GLOBOCAN 2024 were propagated to the rate level by Monte Carlo resampling.

**Expected results**: A reproducible map of rare-cancer–exposure ecological associations, identifying high-exposure/high-incidence countries. Most associations are expected to be stronger in very-high-HDI countries, whereas estimates in low-HDI countries are affected by modelled incidence and diagnostic intensity. No individual-level causal inference can be drawn.

**Conclusions**: This study links the cancer surveillance capacity of GLOBOCAN 2024 with external exposure databases to generate hypothesis-forming evidence for prioritised rare-cancer monitoring and risk-factor intervention. All associations must be reported as ecological correlations.

**Keywords**: rare cancer; GLOBOCAN; ecological study; asbestos; Epstein–Barr virus; human herpesvirus 8; HIV; metabolic factors; Human Development Index

---

## 1. Background

GLOBOCAN 2024 provides incidence and mortality estimates for 34 cancers in 186 countries/territories [20], but contains no aetiological or exposure variables. Rare cancers do not amount to a rare burden: RARECARE defined rare cancer entities as those with an annual incidence <6 per 100,000 and estimated that rare cancers account for approximately 24% of all new diagnoses in Europe [1]. Elmadani et al. screened 24 "rare cancer sites" using a GLOBOCAN site-specific age-standardised rate (ASR) <6 per 100,000 and reported that they accounted for 26.7% of incident cases and 30% of deaths globally in 2022 [2]; however, the cancer sets derived from the two definitions differ substantially [3,4].

Global cancer surveillance data centred on GLOBOCAN have been widely used to describe the geographic distribution and development-level gradients of rare cancers. For example, mesothelioma studies linked GCO, CI5plus and GBD and reported positive correlations of incidence with HDI, GDP per capita and asbestos exposure [5]; a multiple myeloma study using WHO Global Health Observatory (GHO) risk-factor prevalences found that obesity, diabetes and physical inactivity were positively associated with incidence [6]; socioeconomic or HDI gradients have been reported separately for Kaposi sarcoma [7], salivary gland cancer [8,9], testicular cancer [10] and haematological malignancies [11]. In 2026, Rumgay et al. directly used GLOBOCAN 2024 incidence data to compute population attributable fractions (PAFs) for 12 IARC group 1 infectious carcinogens, stratified by country, sex and age [12].

Three gaps remain in the existing evidence. First, cancer–exposure pairings are mostly addressed in single-cancer studies, with no harmonised prespecified framework across cancer sites. Second, studies handle HDI inconsistently, whereas GLOBOCAN's own mortality-to-incidence (M:I) modelling methods 3b/3c already use HDI information [13]; without stratification this may create circular explanation. Third, although GLOBOCAN 2024 provides uncertainty intervals (UIs) for case counts, these UIs are not attached to ASRs, and no study has explicitly addressed this uncertainty in ecological correlation analyses.

Accordingly, this study proposes a **prespecified pairing** ecological design: only cancer–factor combinations with credible country-level exposure indicators and an established carcinogenic association are included; pairings, covariates, stratification and multiplicity procedures are locked in advance, and the analysis is performed after registration.

## 2. Objectives

### 2.1 Primary objective

To estimate the direction and strength of ecological correlations between country-level ASIR in 2024 and prespecified exposure factors for identifiable rare cancers, expressed as Spearman's ρ and regression coefficients β.

### 2.2 Secondary objectives

1. To describe the distribution of ASIR, ASMR and MIR for each cancer site within the four HDI categories;
2. To evaluate effect modification of the exposure–incidence association by HDI category;
3. To test the robustness of the primary findings through spatial autocorrelation, exposure lag and restriction-to-observed-data analyses;
4. To cross-validate against the IARC 2024 infection-attributable PAF results [12] and assess concordance of the pairing analysis.

### 2.3 Prespecified hypotheses

- H1: Mesothelioma ASIR is positively correlated with asbestos exposure;
- H2: Kaposi sarcoma ASIR is positively correlated with HIV prevalence and HHV8-attributable PAF;
- H3: Nasopharyngeal cancer ASIR is positively correlated with EBV-attributable PAF and is higher in East and Southeast Asia;
- H4: Vulval, vaginal and penile cancer ASIRs are positively correlated with HPV-attributable PAF. The association with HPV vaccination coverage is not a confirmatory hypothesis: because HPV vaccine-induced population protection against invasive anogenital cancers typically requires decades to manifest, current coverage (2022–2024) cannot plausibly explain contemporaneous ASIR variation. Vaccination coverage will be examined only as an exploratory variable, with results interpreted in light of this temporal mismatch;
- H5: Multiple myeloma ASIR is positively correlated with obesity and diabetes prevalence and with physical inactivity;
- H6: Hodgkin lymphoma ASIR is positively correlated with EBV-attributable PAF;
- H7: Gallbladder cancer ASIR is positively correlated with obesity/diabetes prevalence;
- H8: Cutaneous melanoma ASIR is positively correlated with environmental ultraviolet exposure.

Testicular cancer, salivary gland cancer and brain/CNS tumours will be included only in descriptive and HDI-gradient analyses because comparable country-level exposure indicators are unavailable; they **will not enter the prespecified pairing tests**.

## 3. Methods

### 3.1 Study design

A **retrospective, observational ecological study** with country as the unit of analysis. The core data source is GLOBOCAN 2024, with exposures drawn from publicly available external databases. The study will be reported according to the STROBE statement [14]. Because GLOBOCAN 2024 data are already publicly available, this is not a prospective preregistration prior to data collection; the statistical analysis plan (SAP) will be registered and locked with OSF Registries before data extraction and formal analysis, and the nature and timing of registration will be reported transparently.

### 3.2 Data sources

| Data domain                    | Source                                                                              | Key variables                                                                                         | Version/year                                                                                               |
| ------------------------------ | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Cancer incidence and mortality | IARC GCO canapi `/api/globocan/v3/2024/data/rate/...`                               | ASIR, ASMR, crude rates, case counts, UI (counts only)                                                | GLOBOCAN 2024; v1.0 released 2026-07-08, v1.1 update 2026-10-08 adding UIs, per the official Updates table |
| Cancer and population metadata | `/meta/cancers/all/`, `/meta/populations/all/`, `/meta/predefined_populations/all/` | `cancer id`, `hdi_value`, `hdi_group`, `income_group`, `method_incidence`, `method_mortality`         | Same as above                                                                                              |
| Development level              | UNDP Human Development Report (embedded in GCO metadata)                            | HDI value, four HDI categories, income group                                                          | 2023–2024 report cycle                                                                                     |
| Risk-factor impact values      | GBD 2023 [15]; GBD 2021 [16] for lag sensitivity                                    | Smoking, obesity, diabetes, physical inactivity, asbestos and other SEVs and prevalences with 95% UIs | 1990–2023                                                                                                  |
| Infection-attributable cancers | IARC 2024 infection attribution analysis [12]                                       | PAFs for 12 IARC group 1 infectious agents (by country/sex/age)                                       | 2024                                                                                                       |
| HIV prevalence                 | UNAIDS database                                                                     | Adult HIV prevalence, new infections                                                                  | 2022–2024                                                                                                  |
| HPV vaccination                | WHO/UNICEF immunisation coverage estimates                                          | First-dose and full-course HPV coverage in girls                                                      | 2022–2024                                                                                                  |
| Trend validation               | CI5plus [17]                                                                        | Registry incidence trends (AAPC)                                                                      | Historical series                                                                                          |
| Rare cancer entity definitions | RARECARE [1], RaCE 1.0 [4]                                                          | Entity lists and threshold definitions                                                                | 2011 / 2026                                                                                                |


### 3.3 Cancer-site inclusion criteria and identifiable set

Inclusion criteria (all must be met):

1. A separate entry in the GLOBOCAN 2024 cancer list (not `Other specified cancers`);
2. A global ASR <2 per 100,000, or <6 per 100,000 in at least one HDI category together with a separate exposure indicator;
3. A prespecified, literature-supported country-level exposure indicator.

Based on these criteria and world ASIRs measured on 2026-12-03 from the canapi endpoint `/data/rate/0/0/900/{id}/`, the primary analysis set comprises: mesothelioma (id=18, 0.23), Kaposi sarcoma (19, 0.37), vagina (22, 0.34), salivary gland (2, 0.54, descriptive only), penis (26, 0.69), vulva (21, 0.84), Hodgkin lymphoma (33, 0.96), gallbladder (12, 1.15), nasopharynx (4, 1.26), multiple myeloma (35, 1.78), testis (28, 1.61, descriptive only), brain/CNS (31, 3.37, descriptive only), and cutaneous melanoma (16, 3.13, secondary pairing). Anus (C21, id=10) is not included: the GLOBOCAN 2024 official methodology combines colon (C18), rectum (C19–C20), and anus (C21) as colorectal cancer (C18–C21) [20], and no independent anal cancer ASIR is published. Thyroid cancer (id=32, world ASR 10.33) is not included in the rare set.

**Note on anal cancer**: GLOBOCAN 2024 reports colorectal cancer as the combined category C18–C21, explicitly including anus (C21) [20]. Although the GCO platform metadata may list individual ICD codes, the official published estimates do not provide a standalone anal cancer ASIR. Therefore, anus is excluded from the prespecified pairing set.

### 3.4 Prespecified cancer–exposure pairings

| Pair           | Cancer site (GCO id)                           | Exposure indicator                                                                    | Data source                                             | Exposure time point/lag         | Evidence basis           |
| -------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------- | ------------------------------- | ------------------------ |
| P1             | Mesothelioma (18)                              | Asbestos SEV; alternative: country-level per-capita asbestos consumption              | GBD 2023/2021                                           | 2021 concurrent; 10/20-year lag | [5,18]                   |
| P2             | Kaposi sarcoma (19)                            | HHV8-attributable PAF; adult HIV prevalence                                           | IARC 2024 [12]; UNAIDS                                  | 2024 / 2023                     | [7,12,19]                |
| P3             | Nasopharynx (4)                                | EBV-attributable PAF; smoking prevalence                                              | IARC 2024 [12]; GBD 2023 / tobacco PAF [24]             | 2024 / 2021–2022                | [12,24]                  |
| P4             | Vulva (21), vagina (22), penis (26)            | HPV-attributable PAF (primary); smoking prevalence (secondary); HPV vaccination coverage (exploratory only, see H4 note) | IARC 2024 [12]; WHO/UNICEF; GBD 2023 / tobacco PAF [24] | 2024 / 2023 / 2021–2022         | [12,24]                  |
| P5             | Multiple myeloma (35)                          | Obesity, diabetes and physical inactivity prevalence                                  | WHO GHO / GBD 2023                                      | 2021 (concurrent GHO approach)  | [6]                      |
| P6             | Hodgkin lymphoma (33)                          | EBV-attributable PAF; HIV prevalence                                                  | IARC 2024 [12]; UNAIDS                                  | 2024 / 2023                     | [11,12]                  |
| P7             | Gallbladder (12)                               | Obesity and diabetes prevalence                                                       | GBD 2023                                                | 2021                            | [21]                     |
| P8 (secondary) | Cutaneous melanoma (16)                        | Environmental ultraviolet exposure (satellite erythemal UV dose, e.g. NASA OMI/TEMIS) | Satellite remote-sensing products                       | 2005–2021 mean                  | Prespecified exploratory |

**Pairing principle**: Only pairs with an IARC group 1 carcinogen classification or support from previous country-level ecological studies are included; post hoc addition of pairings based on the results is not permitted. Comparable global seroprevalence data for HHV8 and EBV are lacking, so modelled PAFs are used as exposure proxies, and this is stated explicitly in the limitations.

**Role of P8**: Cutaneous melanoma has a world ASIR of 3.13 per 100,000 and is not a strictly rare cancer; satellite erythemal UV dose reflects total environmental exposure and does not fully correspond to the predominantly individual-level risk factors (intermittent sunburn, skin phenotype, naevus count). P8 is therefore an **exploratory pairing** retained to test ecological-level consistency, will not contribute to the primary conclusions, and will be interpreted as exploratory with weaker prior evidence stated in the limitations.

### 3.5 Variable definitions

- **Outcomes**: 2024 ASIR(W) and ASMR(W) (per 100,000); MIR = ASMR(W)/ASIR(W). The primary outcome is ASIR; MIR is used only in secondary analyses, and it is explicitly noted that MIR is not a valid proxy for treatment accessibility or survival [22].
- **Exposures**: Continuous variables on each database's original scale; standardised by standard deviation before regression, so coefficients represent the change in ln(ASIR) per one-SD increase in exposure.
- **Covariates**: HDI value (`hdi_value`); four HDI categories (`hdi_group` 1–4); income group; log population size. Health expenditure per capita (World Bank) is used only in MIR models.
- **Modelling method**: `method_incidence`, `method_mortality`, used for stratification and sensitivity analyses.
- **Exclusion rule**: The 62 predefined aggregate groups with an empty `hdi_group` (e.g. `World`, HDI aggregate groups, `HDI (excl. China & India)`) are excluded, leaving 176 country-level statistical units.

### 3.6 Statistical analysis plan

**Primary analysis**:

1. Describe distributions, missingness and inter-cancer correlations of all variables;
2. For each prespecified pair, compute Spearman's ρ with 95% CI (10,000 bootstrap replicates);
3. Fit a multivariable linear regression: `ln(ASIR_i) = β0 + β1·exposure_i + β2·HDI_i + β3·ln(pop_i) + ε_i`, with heteroskedasticity-robust standard errors;
4. Apply Benjamini–Hochberg FDR control (q<0.05) across the seven primary pairs (P1–P7; P8 is exploratory and excluded from the FDR family).

**Secondary analyses**:

1. Stratify by the four HDI categories and test an `exposure × HDI category` interaction term;
2. Repeat the same models with MIR as the dependent variable;
3. Compute Moran's I for regression residuals; if spatial autocorrelation is present (p<0.05), use spatial lag or spatial error models;
4. Exposure-lag sensitivity: use values from 10 years earlier for exposures with historical series;
5. Observed-anchor analysis: restrict to countries where both `method_incidence` and `method_mortality` are 1/2a/2b (approximately 39 countries in prior audits, with none in the low/very-low-HDI categories). This is a robustness check on estimation method but, given the small sample, will be interpreted qualitatively only;
6. Compare concordance with IARC infection-attributable PAF results [12] by cancer site and region.

**Uncertainty propagation**: In GLOBOCAN 2024, `ui` applies only to case counts (`total`), not to ASRs. The primary analysis uses ASR point estimates. In a sensitivity analysis, a log-normal approximate distribution is constructed from the 95% UI of case counts, 1,000 samples are drawn and converted to simulated ASR intervals using each country's fixed age-structure proportions; ρ and β are recalculated and reported with 95% simulation intervals. This conversion assumes the age-structure proportions are fixed within the UI and is a methodological approximation that must be stated explicitly in the paper.

**Missing data**: If exposure missingness for a pair exceeds 20%, that pair is withdrawn from the primary analysis and results for available countries are reported only in the supplement. If missingness is ≤20%, complete-case analysis is used and the number of included countries is reported.

**Software**: R 4.4 or higher (`dplyr`, `terra`, `spdep`, `sandwich`, `multcomp`).

### 3.7 Ethics and registration

This study uses only publicly available, de-identified country-level aggregate data, involves no identifiable individual information, and therefore does not require ethical review or informed consent under conventional practice. Because GLOBOCAN 2024 data are already publicly available, this is a retrospective ecological analysis; the statistical analysis plan (SAP) will be registered and locked with OSF Registries before data extraction and formal analysis (i.e. registration of the analysis plan, not prospective preregistration before data collection). The registration number, version and timing will be reported in the paper. Data and code will be deposited in a public repository (repository address to be provided at submission).

## 4. Expected results

1. A summary table of country-level ecological associations for the eight prespecified cancer–exposure pairs, reporting ρ, β, FDR-adjusted q values and 95% CIs;
2. Distributions and within-category gradients of ASIR/ASMR across the four HDI categories for each cancer site;
3. Lists of "high-exposure/high-incidence" and "low-exposure/high-incidence" countries, the latter as candidates for abnormal diagnostic intensity or registration completeness;
4. Quantification of the influence of spatial autocorrelation, exposure lag and modelling-method restrictions on the conclusions;
5. Cross-validation against the IARC 2024 infection-attribution results to judge the concordance of the prespecified pairing hypotheses.

## 5. Discussion

### 5.1 Expected significance

By systematically linking GLOBOCAN's global surveillance capacity with external exposure databases and using prespecified pairings to reduce post hoc selection bias, this study provides hypothesis-forming evidence for prioritising rare-cancer surveillance, occupational exposure control (asbestos), infectious-agent interventions (HPV/HBV/HIV/EBV) and metabolic risk-factor management. Stratified and sensitivity analyses will clarify which associations lack credibility in less-developed countries.


### 5.2 Methodological strengths

- **Prespecified pairings and analysis-plan registration**: All cancer–exposure combinations, covariates and testing procedures are locked and registered before formal analysis, reducing the risk of post hoc result selection (HARKing);
- **Explicit handling of modelling confounding**: GCO metadata `method_incidence`/`method_mortality` are used for stratification and observed-anchor sensitivity analyses;
- **Uncertainty propagation**: Monte Carlo propagation of the case-count UIs provided in the official v1.1 update of GLOBOCAN 2024, rather than ignoring estimation error;
- **Harmonised cross-cancer framework**: Avoids incomparable approaches across single-cancer studies.

### 5.3 Limitations and mitigation

1. **Ecological fallacy**: Country-level correlations do not imply individual causality [23]; all conclusions will be phrased as "ecological correlations" and used only for hypothesis generation.
2. **Time lag**: The latency of asbestos-related mesothelioma can span decades; 10/20-year lagged exposures are used in sensitivity analyses, but historical exposure coverage is limited.
3. **Confounding by estimation and diagnostic intensity**: GLOBOCAN relies heavily on modelled incidence (methods 3b/3c) in low-HDI countries; differences in screening and registration intensity can create spurious HDI gradients. Observed-anchor analysis mitigates this, but sample sizes are insufficient in the low/medium-HDI categories.
4. **Exposure proxy error**: Comparable seroprevalence data are lacking for HHV8 and EBV, so modelled PAFs are used; PAFs themselves depend on cancer incidence data and are therefore endogenous.
5. **No official UIs for ASRs**: The official v1.1 update provides UIs for case counts only, not for ASRs; uncertainty propagation relies on a fixed age-structure approximation, which is a methodological assumption rather than an official estimate.
6. **Multiple comparisons**: FDR correction is applied to the seven primary pairs (P1–P7); P8 and secondary analyses are exploratory and will not be interpreted as confirmatory.
7. **Definition sensitivity**: Site thresholds and RARECARE entity definitions yield different cancer sets [1,2,4]; this study uses the operational definition "identifiable in GCO + ASR threshold", and conclusions apply only to this set. Additionally, anal cancer (C21) cannot be analysed as an independent site because GLOBOCAN 2024 reports it within the colorectal cancer aggregate (C18–C21).

## 6. Data availability

GLOBOCAN 2024 data were obtained from `https://canapi.iarc.who.int/api/globocan/v3/2024/`. The official Cancer Today "About → Updates" table records release of v1.0 on 2026-07-08 and the v1.1 update on 2026-10-08 adding uncertainty intervals; the website's recommended citation is "GLOBOCAN 2024 (2024 estimates)". Official methodological annexes are available at `https://gco.iarc.who.int/media/globocan/material/GLOBOCAN2024_annexes.pdf`, and the cancer and population dictionaries at `https://gco.iarc.who.int/today/en/data-sources-methods`. GBD data were obtained via IHME GHDx; WHO GHO, UNAIDS and WHO/UNICEF immunisation coverage data are all publicly downloadable. Analysis code and derived tables will be made public upon publication.


## 7. Author contributions and conflicts of interest

**Authors**: Luo Hao (罗豪)¹, He Wen (何文)¹, Lian Xinyan (连鑫艳)¹, He Juan (何娟)¹, Kuang Junyi (况君沂)¹, Wang Yun (王赟)¹, Wang Jie (王洁)¹  
¹ Chenjiaqiao Hospital, Shapingba District, Chongqing, China  
**Corresponding author**: Jiang Guangde (蒋光德)¹

Specific author contributions (conceptualisation, methodology, data acquisition, analysis and interpretation, drafting and revision), the corresponding author's email, funding, conflict-of-interest statements and data availability statements will be supplied by the authors prior to submission according to journal requirements.

---

## References

1. Gatta G, van der Zwan JM, Casali PG, et al. Rare cancers are not so rare: the rare cancer burden in Europe. *Eur J Cancer.* 2011;47(17):2493-2511. doi:10.1016/j.ejca.2011.08.008. PMID: 22033323.
2. Elmadani M, Klara S, Mustafa M, et al. Global Burden of Rare Cancers: Insights from GLOBOCAN 2022 Estimates. *Cancers (Basel).* 2025;17(10):1721. doi:10.3390/cancers17101721. PMID: 40427218.
3. Bouvier Ellis C, Jervis N. Are Neuroendocrine Neoplasms No Longer a Rare Cancer? *Neuroendocrinology.* 2025;115(12):969-973. doi:10.1159/000544984. PMID: 40058355.
4. Chen Y, Zhang L, Zhong C, et al. Rare Cancer Explorer 1.0 (RaCE 1.0): a dedicated database and analytical platform focused on rare cancers. *Nucleic Acids Res.* 2026;54(D1):D1590-D1607. doi:10.1093/nar/gkaf911. PMID: 40990162.
5. Huang J, Chan SC, Pang WS, et al. Global Incidence, Risk Factors, and Temporal Trends of Mesothelioma: A Population-Based Study. *J Thorac Oncol.* 2023;18(6):792-802. doi:10.1016/j.jtho.2023.01.095. PMID: 36775192.
6. Huang J, Chan SC, Lok V, et al. The epidemiological landscape of multiple myeloma: a global cancer registry estimate of disease burden, risk factors, and temporal trends. *Lancet Haematol.* 2022;9(9):e670-e677. doi:10.1016/S2352-3026(22)00165-X. PMID: 35843248.
7. Fu L, Tian T, Wang B, et al. Global patterns and trends in Kaposi sarcoma incidence: a population-based study. *Lancet Glob Health.* 2023;11(10):e1566-e1575. doi:10.1016/S2214-109X(23)00349-2. PMID: 37734800.
8. Mousavi SE, Ghasemi H, Najafi M, Nejadghaderi SA. Global Epidemiology and Socioeconomic Correlates of Salivary Gland Cancer From 2020 to 2040. *Community Dent Oral Epidemiol.* 2025;53(3):316-328. doi:10.1111/cdoe.13033. PMID: 39979564.
9. Yang W, Ma Y, Shu C. Global burden, geographic and sex disparities, and projections to 2050 for salivary gland cancer across G20 countries: a GLOBOCAN 2024 analysis. *Front Oncol.* 2026;16:1995714. doi:10.3389/fonc.2026.1995714. PMID: 43005071.
10. Leng Q, Wu X, Xiong B, et al. Global Patterns and Trends in Testicular Cancer Incidence and Mortality: A Population-based Ecological Study. *Urology.* 2026 Oct 27:S0090-4295(26)00680-1. doi:10.1016/j.urology.2026.10.020. Online ahead of print. PMID: 42946220.
11. Sun K, Wu H, Zhu Q, et al. Global landscape and trends in lifetime risks of haematologic malignancies in 185 countries: population-based estimates from GLOBOCAN 2022. *EClinicalMedicine.* 2025;83:103193. doi:10.1016/j.eclinm.2025.103193. PMID: 40256772.
12. Rumgay H, Georges D, Huang Y, et al. Global burden of cancer attributable to infections in 2024: a worldwide incidence analysis. *Lancet Oncol.* 2026;27(10):1237-1248. doi:10.1016/S1470-2045(26)00307-4. PMID: 42805198.
13. International Agency for Research on Cancer. *GLOBOCAN 2024: Annexes on Methods and Data Sources.* Lyon: IARC; 2026. <https://gco.iarc.who.int/media/globocan/material/GLOBOCAN2024_annexes.pdf>.
14. Vandenbroucke JP, von Elm E, Altman DG, et al. Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration. *Epidemiology.* 2007;18(6):805-835. doi:10.1097/EDE.0b013e3181577511. PMID: 18049195.
15. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, including 660 subnational locations, 1990-2023: a systematic analysis for the Global Burden of Disease Study 2023. *Lancet.* 2025;406(10513):1873-1922. doi:10.1016/S0140-6736(25)01637-X. PMID: 41092926.
16. GBD 2021 Risk Factors Collaborators. Global burden and strength of evidence for 88 risk factors in 204 countries and 811 subnational locations, 1990-2021: a systematic analysis for the Global Burden of Disease Study 2021. *Lancet.* 2024;403(10440):2162-2203. doi:10.1016/S0140-6736(24)00933-4. PMID: 38762324.
17. International Agency for Research on Cancer. *Cancer Incidence in Five Continents Plus (CI5plus).* <https://ci5.iarc.who.int/ci5plus/>.
18. Luan S, Wang Y. Global trends, future projections, and epidemiological associations of Mesothelioma: A comprehensive analysis from 1980 to 2050. *Cancer Epidemiol.* 2025;98:102900. doi:10.1016/j.canep.2025.102900. PMID: 40782460.
19. Meng X, Yang B, Chen J, et al. Estimates of the global burden of HIV-attributable and all-cause AIDS-defining cancers: a population-based modeling study. *Front Public Health.* 2026;14:1933709. doi:10.3389/fpubh.2026.1933709. PMID: 42787431.
20. Sung H, Filho AM, Laversanne M, et al. Global cancer statistics 2024: GLOBOCAN estimates of incidence and mortality worldwide for 34 cancers in 186 countries. *CA Cancer J Clin.* 2026;76(4):e70090. doi:10.3322/caac.70090. PMID: 42417444.
21. Li ZM, Wu ZX, Han B, et al. The association between BMI and gallbladder cancer risk: a meta-analysis. *Oncotarget.* 2016;7(28):43669-43679. doi:10.18632/oncotarget.9664. PMID: 27248320.
22. Ellis L, Belot A, Rachet B, Coleman MP. The Mortality-to-Incidence Ratio Is Not a Valid Proxy for Cancer Survival. *J Glob Oncol.* 2019;5:1-9. doi:10.1200/JGO.19.00038. PMID: 31070980.
23. Greenberg M, Burrington M, Smith C. Guidelines and an illustration of the use of ecological data for seeking clues of excess risk. *Socioecon Plann Sci.* 1984;18(4):293-299. doi:10.1016/0038-0121(84)90010-7. PMID: 10269912.
24. Shah V, Shah D, Shah K, et al. Global cancer burden attributable to tobacco smoking in 2022: a differential analysis by smoking status, sex, and development level. *Int J Epidemiol.* 2026;55(6):dyag239. doi:10.1093/ije/dyag239. PMID: 42995419.

---

*All PMIDs and DOIs were verified via PubMed E-utilities (esummary, re-checked 2026-12-03): all 22 records are retrievable with consistent DOIs; [10] is an online-ahead-of-print article and is labelled in PubMed format with its PII and no volume/issue/page numbers; the title of [1] was corrected to match the PubMed record; [9], [19] and [24] carry article numbers in place of page ranges. Official data and version wording were cross-checked against GCO Cancer Today "About → Updates" and "Data and methods". The anal cancer classification was verified against the methods section of the GLOBOCAN 2024 primary paper [20] (PMID 42417444; full text PMC13343830): "we combine colon (C18), rectum (C19–C20), and anus (C21) as colorectal cancer (ICD-10 codes C18–C21)"; no standalone anal cancer ASIR is published officially, and anus was therefore removed from the pairing set. Unverified information was not included. No formal analysis has yet been performed.*
