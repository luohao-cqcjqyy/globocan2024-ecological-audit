# -*- coding: utf-8 -*-
"""
UN Comtrade zero-value country sensitivity analysis.

比较两种样本定义下 Comtrade 2000 人均净进口与间皮瘤 ASIR 的 Spearman 关联：
  (A) 原始：ASIR>0（现有72国）
  (B) 敏感性：ASIR>=0（把 ASIR=0 国家以最低秩纳入）

并核实主要石棉进口国（印度、印尼、中国）在 Comtrade 与 GCO 中的真实状态。
全部来自真实 CSV。
"""
import numpy as np
import pandas as pd
from scipy import stats

BASE = r"C:\Users\63509\WorkBuddy\2026-12-01-23-29-51"
master = pd.read_csv(BASE + r"\analysis_master_v3.csv")
com = pd.read_csv(BASE + r"\comtrade_asbestos_imports.csv")
meta = pd.read_csv(BASE + r"\gco2024_popmeta.csv")
inc = pd.read_csv(BASE + r"\gco2024_incidence.csv")

m49_to_iso = dict(zip(meta["country"].astype(int), meta["country_iso3"]))
pop = inc[(inc["cancer_code"] == 18) & (inc["sex"] == 0)][
    ["country_code", "total_pop"]].drop_duplicates()
pop_map = dict(zip(pop["country_code"].astype(int), pop["total_pop"]))

c2000 = com[com["year"] == 2000].copy()
c2000["iso3"] = c2000["reporter_code"].astype(int).map(m49_to_iso)
c2000["kg_pc"] = c2000.apply(
    lambda r: r["net_weight_kg"] / pop_map[r["reporter_code"]]
    if r["reporter_code"] in pop_map and pop_map[r["reporter_code"]] > 0 else np.nan,
    axis=1)
ct_pos = c2000[(c2000["kg_pc"] > 0) & np.isfinite(c2000["kg_pc"])][["iso3", "kg_pc"]]

base = master.merge(ct_pos.rename(columns={"iso3": "country_iso3"}),
                    on="country_iso3", how="inner")
base = base[np.isfinite(base["hdi_value"])].copy()

rows = []
for label, sub in [("ASIR>0 (original)", base[base["ASIR_Mesothelioma"] > 0]),
                   ("ASIR>=0 (zeros included)", base[base["ASIR_Mesothelioma"] >= 0])]:
    r, p = stats.spearmanr(sub["kg_pc"], sub["ASIR_Mesothelioma"])
    n_zero = int((sub["ASIR_Mesothelioma"] == 0).sum())
    rows.append({"sample": label, "n": len(sub), "n_zero_asir": n_zero,
                 "comtrade_rho": float(r), "comtrade_p": float(p)})
df = pd.DataFrame(rows)
df.to_csv(BASE + r"\audit_comtrade_zero_sensitivity.csv", index=False)
print(df.to_string(index=False))
print()

# 主要进口国状态核实
print("=== Major asbestos importers: real status ===")
maj = []
for iso in ["IND", "IDN", "CHN"]:
    m = master[master["country_iso3"] == iso]
    c = ct_pos[ct_pos["iso3"] == iso]
    exists_ct = len(c) > 0
    asir = float(m["ASIR_Mesothelioma"].iloc[0]) if len(m) else np.nan
    sev = float(m["gbd_asbestos_sev"].iloc[0]) if len(m) else np.nan
    hdi = float(m["hdi_group"].iloc[0]) if len(m) else np.nan
    kg = float(c["kg_pc"].iloc[0]) if exists_ct else np.nan
    maj.append({"iso3": iso, "gco_asir": asir, "gbd_sev": sev,
                "hdi_group": hdi, "comtrade_2000_kg_pc": kg,
                "in_comtrade_pos": exists_ct,
                "in_72_analysis": bool(exists_ct and np.isfinite(hdi) and asir > 0)})
majdf = pd.DataFrame(maj)
majdf.to_csv(BASE + r"\audit_comtrade_major_importers.csv", index=False)
print(majdf.to_string(index=False))
