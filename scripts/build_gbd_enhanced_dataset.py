# -*- coding: utf-8 -*-
"""Add official GBD 2023 occupational asbestos SEV to the analysis master table."""
from pathlib import Path

import pandas as pd

OUT = Path(r"C:\Users\63509\WorkBuddy\2026-12-01-23-29-51")

master = pd.read_csv(OUT / "analysis_master_v2.csv")
gbd = pd.read_csv(OUT / "gbd_asbestos_sev_country.csv")[
    ["country_iso3", "gbd_asbestos_sev", "gbd_asbestos_sev_lower", "gbd_asbestos_sev_upper"]
]
df = master.merge(gbd, on="country_iso3", how="left")
df.to_csv(OUT / "analysis_master_v3.csv", index=False, encoding="utf-8-sig")

print("analysis_master_v3.csv", df.shape)
print("GBD asbestos SEV coverage:", int(df["gbd_asbestos_sev"].notna().sum()), "/", len(df))
