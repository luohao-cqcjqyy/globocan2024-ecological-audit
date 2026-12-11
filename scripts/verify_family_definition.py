"""Family-definition truth table: all values recomputed from genuine official-data CSVs."""
import pandas as pd, numpy as np
from statsmodels.stats.multitest import multipletests

OUT = "output/family_definition"
import os; os.makedirs(OUT, exist_ok=True)

f = pd.read_csv("verification_fdr_independent12.csv", encoding="utf-8-sig")
f = f[["pair","beta_p","q12","sig12"]].copy()

# ---- 11-pair confirmatory family (meso-SEV excluded under uniform M4 rule) ----
keep = ~f["pair"].str.contains("Mesothelioma")
p11 = f.loc[keep,"beta_p"].to_numpy()
_, q11_bh, _, _ = multipletests(p11, alpha=0.05, method="fdr_bh")
_, q11_by, _, _ = multipletests(p11, alpha=0.05, method="fdr_by")
f["eligible"] = keep
f["q11_bh"] = np.nan; f["q11_by"] = np.nan
f.loc[keep,"q11_bh"] = q11_bh; f.loc[keep,"q11_by"] = q11_by
f["sig11_bh"] = f["q11_bh"] < 0.05; f["sig11_by"] = f["q11_by"] < 0.05

# 12-pair BY for reference
p12 = f["beta_p"].to_numpy()
_, q12_by, _, _ = multipletests(p12, alpha=0.05, method="fdr_by")
f["q12_by"] = q12_by; f["sig12_by"] = q12_by < 0.05

f.to_csv(f"{OUT}/family_redefinition_truth.csv", index=False, encoding="utf-8-sig")
print("=== Family redefinition: 12-pair prespecified vs 11-pair M4-eligible ===")
for _, r in f.sort_values("beta_p").iterrows():
    print(f"{r['pair'][:38]:38s} q12_BH={r['q12']:.5g} q12_BY={r['q12_by']:.5g} | "
          f"q11_BH={r['q11_bh'] if r['eligible'] else float('nan'):.5g} "
          f"q11_BY={r['q11_by'] if r['eligible'] else float('nan'):.5g} elig={r['eligible']}")
print(f"12-family: BH sig={int(f['sig12'].sum())}, BY sig={int(f['sig12_by'].sum())}")
print(f"11-family: BH sig={int(f['sig11_bh'].sum())}, BY sig={int(f['sig11_by'].sum())}")

# ---- method metadata by HDI (check reported counts) ----
m = pd.read_csv("analysis_master_v3.csv", encoding="utf-8-sig")
print("\n=== HDI group labels ===", sorted(m["hdi_group"].dropna().unique().tolist()))
for ca, label in [("ASIR_Mesothelioma","meso"),("ASIR_Kaposi sarcoma","kaposi")]:
    for g in sorted(m["hdi_group"].dropna().unique().tolist()):
        s = m[(m["hdi_group"]==g) & m[ca].notna()]
        if len(s)==0: continue
        print(f"{label:7s} {g:12s} n={len(s):3d} m5={int((s.method_incidence==5).sum()):3d} "
              f"m1/2={int(s.method_incidence.isin([1,2]).sum()):3d}")

# ---- stratum pattern for nasopharynx-smoking from official stratified output ----
st = pd.read_csv("analysis_stratified_v3.csv", encoding="utf-8-sig")
sub = st[st["pair"].str.contains("Nasopharynx", regex=False)]
print("\n=== Nasopharynx-smoking strata (official analysis_stratified_v3.csv) ===")
print(sub[["pair","hdi_group","n","rho","p"]].to_string(index=False))
