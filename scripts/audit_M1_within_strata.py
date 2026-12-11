"""
Within-subset HDI-stratified check in the 72-country Comtrade intersection
SEV–间皮瘤 与 Comtrade–间皮瘤 的层内 Spearman 关联。

目的：检验 72 国子集的 SEV 阳性是否主要由极高 HDI 构成驱动。
若 SEV 在极高 HDI 层内仍显著阳性、而 Comtrade 仍为零，则 M1 的
"同一样本内指标替换反转"在最同质子集内得到确认。

全部数值来自工作目录真实官方数据文件，无任何人工设定。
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

# Comtrade 2000 人均净进口（ISO3）
c2000 = com[com["year"] == 2000].copy()
c2000["iso3"] = c2000["reporter_code"].astype(int).map(m49_to_iso)
c2000["kg_pc"] = c2000.apply(
    lambda r: r["net_weight_kg"] / pop_map[r["reporter_code"]]
    if r["reporter_code"] in pop_map and pop_map[r["reporter_code"]] > 0 else np.nan,
    axis=1)
ct = c2000[["iso3", "kg_pc"]].dropna(subset=["iso3"])
ct_pos = ct[(ct["kg_pc"] > 0) & np.isfinite(ct["kg_pc"])]

# 复现 72 国子集，再叠加 SEV 非空得到交集
sub72 = master.merge(ct_pos.rename(columns={"iso3": "country_iso3"}),
                     on="country_iso3", how="inner")
sub72 = sub72[(sub72["ASIR_Mesothelioma"] > 0) &
              np.isfinite(sub72["hdi_value"])].copy()
inter = sub72[np.isfinite(sub72["gbd_asbestos_sev"])].copy()
inter["hdi_g"] = pd.to_numeric(inter["hdi_group"], errors="coerce")

print(f"交集子集 n = {len(inter)}")
print("HDI 构成:", inter["hdi_g"].value_counts().sort_index().to_dict())
print()


def rho_p(x, y):
    ok = np.isfinite(x) & np.isfinite(y)
    r, p = stats.spearmanr(np.asarray(x)[ok], np.asarray(y)[ok])
    return float(r), float(p), int(ok.sum())


rows = []
# 全体 72 国
r_sev, p_sev, n = rho_p(inter["gbd_asbestos_sev"], inter["ASIR_Mesothelioma"])
r_ct, p_ct, _ = rho_p(inter["kg_pc"], inter["ASIR_Mesothelioma"])
rows.append({"stratum": "all_72", "n": n,
             "sev_rho": r_sev, "sev_p": p_sev,
             "comtrade_rho": r_ct, "comtrade_p": p_ct})

# 各 HDI 层
for g, lab in [(1, "low"), (2, "medium"), (3, "high"), (4, "very_high")]:
    s = inter[inter["hdi_g"] == g]
    if len(s) < 3:
        rows.append({"stratum": lab, "n": len(s), "sev_rho": np.nan,
                     "sev_p": np.nan, "comtrade_rho": np.nan, "comtrade_p": np.nan})
        continue
    r_sev, p_sev, n = rho_p(s["gbd_asbestos_sev"], s["ASIR_Mesothelioma"])
    r_ct, p_ct, _ = rho_p(s["kg_pc"], s["ASIR_Mesothelioma"])
    rows.append({"stratum": lab, "n": n,
                 "sev_rho": r_sev, "sev_p": p_sev,
                 "comtrade_rho": r_ct, "comtrade_p": p_ct})

df = pd.DataFrame(rows)
df.to_csv(BASE + r"\audit_M1_within_strata.csv", index=False)
print(df.to_string(index=False))
print()

# 极高 HDI 层内：SEV 控制 HDI 值的偏相关（秩残差法）
s = inter[inter["hdi_g"] == 4].copy()
if len(s) >= 5:
    def rank_resid(a, b):
        ra = stats.rankdata(a)
        rb = stats.rankdata(b)
        Xb = np.column_stack([np.ones(len(rb)), rb])
        coef = np.linalg.lstsq(Xb, ra, rcond=None)[0]
        return ra - Xb @ coef
    rx = rank_resid(s["gbd_asbestos_sev"].values, s["hdi_value"].values)
    ry = rank_resid(s["ASIR_Mesothelioma"].values, s["hdi_value"].values)
    pr, pp = stats.spearmanr(rx, ry)
    print(f"very_high 层内 SEV–ASIR 偏相关(控制 HDI value): rho={pr:.4f}, p={pp:.3g}, n={len(s)}")
    pd.DataFrame([{"stratum": "very_high_partial", "n": len(s),
                   "partial_rho": float(pr), "partial_p": float(pp)}]).to_csv(
        BASE + r"\audit_M1_within_strata_partial.csv", index=False)
