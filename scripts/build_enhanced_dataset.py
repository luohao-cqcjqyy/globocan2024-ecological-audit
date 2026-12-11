# -*- coding: utf-8 -*-
"""在既有官方数据主表上补入 IARC 感染归因 PAF 与 NASA 卫星 UV 指数。

输入：
- analysis_master.csv：GLOBOCAN 2024 + WHO GHO + UN Comtrade 官方数据
- iarc_infections_paf_country.csv：IARC GCO 感染归因官方工具国别 PAF
- nasa_ceres_uvi_country.csv：NASA GIBS/CERES 官方卫星地表 UV 指数

输出：analysis_master_v2.csv
"""
from pathlib import Path

import pandas as pd

OUT = Path(r"C:\Users\63509\WorkBuddy\2026-12-01-23-29-51")

master = pd.read_csv(OUT / "analysis_master.csv")
paf = pd.read_csv(OUT / "iarc_infections_paf_country.csv")[
    ["country_iso3", "paf_hhv8", "paf_ebv", "paf_hpv", "asr_hhv8_attr", "asr_ebv_attr", "asr_hpv_attr"]
]
uv = pd.read_csv(OUT / "nasa_ceres_uvi_country.csv")[
    ["country_iso3", "latitude", "longitude", "n_months", "uvi_mean_2005_2021", "uvi_sd_2005_2021"]
].rename(
    columns={
        "latitude": "wb_latitude",
        "longitude": "wb_longitude",
        "n_months": "uv_nasa_months",
        "uvi_mean_2005_2021": "uv_nasa_uvi",
        "uvi_sd_2005_2021": "uv_nasa_uvi_sd",
    }
)

master = master.rename(columns={"uv": "uv_gho_uv1_not_dose", "uv_year": "uv_gho_uv1_year"})
df = master.merge(paf, on="country_iso3", how="left").merge(uv, on="country_iso3", how="left")
df.to_csv(OUT / "analysis_master_v2.csv", index=False, encoding="utf-8-sig")

print("已生成 analysis_master_v2.csv")
for c in ["paf_hhv8", "paf_ebv", "paf_hpv", "uv_nasa_uvi"]:
    print(c, int(df[c].notna().sum()), "/", len(df))
