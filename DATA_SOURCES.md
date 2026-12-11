# DATA_SOURCES

| Source | Version / endpoint | Variables used | Access date | Local derived file(s) |
|---|---|---|---|---|
| IARC GCO canapi v3 | GLOBOCAN 2024; `https://canapi.iarc.who.int/api/globocan/v3/2024/` | Both-sexes ASIR/ASMR, population metadata, HDI group/value, incidence method | 2026-12-03/04 | `data/gco2024_incidence.csv`, `data/gco2024_mortality.csv`, `data/gco2024_popmeta.csv`, `data/gco2024_cancers.csv` |
| IARC Cancer Today | GLOBOCAN 2024 methods documentation | Incidence method codes and estimation documentation | 2026-12-04 | `data/gco2024_popmeta.csv` |
| IARC Cancers Attributable to Infections | 2024 official tool | Country PAFs for KSHV/HHV8, EBV and HPV | 2026-12-03 | `data/iarc_infections_paf_country.csv` |
| IHME GBD Results | GBD 2023 | Asbestos summary exposure value (SEV), rate, all ages, both sexes, 2023 | 2026-12-04 | `data/gbd_asbestos_sev_country.csv`, `data/IHME-GBD_2023_DATA-870ed180-1.csv` |
| WHO GHO | OData API | HIV prevalence, smoking, obesity, diabetes, physical inactivity, HPV vaccination | 2026-12-03 | `data/who_gho_*.csv` |
| NASA GIBS/CERES | `CERES_Combined_Surface_UV_Index_All_Sky_Monthly` | Monthly all-sky surface UVI, 2005–2021 and four windows | 2026-12-03 | `data/nasa_ceres_uvi_country.csv`, `data/nasa_ceres_uvi_windows.csv` |
| UN Comtrade | HS2524, flowCode=M, partnerCode=0 | Gross asbestos imports, 1995/2000/2010/2022 | 2026-12-03 | `data/comtrade_asbestos_imports.csv` |
| World Bank Country API | `https://api.worldbank.org/v2/country?format=json&per_page=300` | Representative latitude/longitude | 2026-12-03 | `data/analysis_master_v3.csv` |

## Relationship to the master table

`data/analysis_master_v3.csv` is the country-level linkage table used for all reported statistics. Its SHA-256 is recorded in the manuscript and in `MANIFEST.csv`. `data/verification_fdr_independent12.csv` contains the 12 primary p values and qBH values; `results/` contains the BH/BY and construct-overlap recomputations.
