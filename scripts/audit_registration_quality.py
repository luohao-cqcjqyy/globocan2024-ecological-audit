"""Very-high-HDI registration-quality sensitivity analysis (real data).
全部来自 analysis_master_v3.csv 的 method_incidence 字段（原始来源 GCO canapi meta/populations/all/）。
不做任何手工赋值。"""
import numpy as np
import pandas as pd
from scipy import stats

BASE = r"C:/Users/63509/WorkBuddy/2026-12-01-23-29-51"
d = pd.read_csv(BASE + r"/analysis_master_v3.csv")
sub = d[np.isfinite(d["gbd_asbestos_sev"]) &
        np.isfinite(d["ASIR_Mesothelioma"]) &
        np.isfinite(d["hdi_group"]) &
        (d["hdi_group"] == 4)].copy()
sub["meth"] = sub["method_incidence"].astype(str)

# Planned contrast: method 1/2a/2b vs method 5
n5 = int((sub["meth"] == "5").sum())
direct = sub[sub["meth"].isin(["1", "2a", "2b"])]
neigh = sub[sub["meth"] == "5"]

# 极高HDI层实际可做的对比：direct(1/2a/2b) vs modelled(3a/3b/3c)
modelled = sub[sub["meth"].isin(["3a", "3b", "3c"])]

rows = []
def summarize(label, s):
    x = s["ASIR_Mesothelioma"].values
    rows.append(dict(contrast=label, n=len(x),
                     median_ASIR=float(np.median(x)) if len(x) else np.nan,
                     IQR_low=float(np.percentile(x, 25)) if len(x) else np.nan,
                     IQR_high=float(np.percentile(x, 75)) if len(x) else np.nan))

summarize("direct registry/trend (1/2a/2b)", direct)
summarize("neighbouring-average (5)", neigh)
summarize("death:incidence model (3a/3b/3c)", modelled)

res = pd.DataFrame(rows)
res.to_csv(BASE + r"/audit_M1_veryhigh_registration_quality.csv", index=False)
print("=== very-high-HDI mesothelioma-SEV subset (n=%d) ===" % len(sub))
print("method 5 count =", n5, "(proposed contrast not estimable)" if n5 == 0 else "")
print(res.to_string(index=False))

if len(neigh) >= 3 and len(direct) >= 3:
    u, p = stats.mannwhitneyu(direct["ASIR_Mesothelioma"], neigh["ASIR_Mesothelioma"],
                              alternative="two-sided")
    print("Mann-Whitney direct vs method5: U=%.3f p=%.4g" % (u, p))
if len(modelled) >= 3 and len(direct) >= 3:
    u2, p2 = stats.mannwhitneyu(direct["ASIR_Mesothelioma"], modelled["ASIR_Mesothelioma"],
                                alternative="two-sided")
    print("Mann-Whitney direct vs death:incidence model: U=%.3f p=%.4g" % (u2, p2))
    # 与 Comtrade 的关系：在极高HDI层，登记法类别是否与贸易量相关
    ct = sub[np.isfinite(sub["comtrade_asbestos_kg_per_cap"])] if "comtrade_asbestos_kg_per_cap" in sub.columns else sub.iloc[0:0]
    print("comtrade col present:", "comtrade_asbestos_kg_per_cap" in sub.columns,
          "n with trade:", len(ct))
