"""Family-definition recomputation from genuine source CSVs. No hand-entered statistical values."""
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

OUT = "output/family_definition"
import os; os.makedirs(OUT, exist_ok=True)

# ---------- 1. BY correction over the prespecified 12-pair family -------------
fdr = pd.read_csv("verification_fdr_independent12.csv", encoding="utf-8-sig")
p = fdr["beta_p"].to_numpy()
_, q_bh, _, _ = multipletests(p, alpha=0.05, method="fdr_bh")
_, q_by, _, _ = multipletests(p, alpha=0.05, method="fdr_by")
fdr["q_bh"] = q_bh; fdr["q_by"] = q_by
fdr["sig_bh"] = q_bh < 0.05; fdr["sig_by"] = q_by < 0.05
print("=== BH vs BY over the 12 confirmatory pairs ===")
for _, r in fdr.sort_values("beta_p").iterrows():
    print(f"{r['pair'][:40]:40s} p={r['beta_p']:.3g} qBH={r['q_bh']:.4g} qBY={r['q_by']:.4g} BH={r['sig_bh']} BY={r['sig_by']}")
print(f"BY c(12)={sum(1/i for i in range(1,13)):.4f}; BH sig={int(fdr['sig_bh'].sum())}/12; BY sig={int(fdr['sig_by'].sum())}/12")
fdr[["pair","beta_p","q_bh","q_by","sig_bh","sig_by"]].to_csv(f"{OUT}/bh_by_12.csv", index=False, encoding="utf-8-sig")

# ---------- 2. Construct overlap: SEV built from mesothelioma mortality --------
m = pd.read_csv("analysis_master_v3.csv", encoding="utf-8-sig")
cols = ["gbd_asbestos_sev","ASIR_Mesothelioma","ASMR_Mesothelioma","hdi_value"]
s = m[cols].dropna()
def spear(a,b):
    r,pv = stats.spearmanr(s[a],s[b]); return float(r), float(pv), len(s)
r_sa, p_sa, n = spear("gbd_asbestos_sev","ASIR_Mesothelioma")
r_sm, p_sm, _ = spear("gbd_asbestos_sev","ASMR_Mesothelioma")
r_am, p_am, _ = spear("ASIR_Mesothelioma","ASMR_Mesothelioma")
print(f"\n=== Construct overlap (n={n}) ===")
print(f"rho(SEV, ASIR_meso)  = {r_sa:.4f} p={p_sa:.3g}")
print(f"rho(SEV, ASMR_meso)  = {r_sm:.4f} p={p_sm:.3g}")
print(f"rho(ASIR, ASMR_meso) = {r_am:.4f} p={p_am:.3g}")
print(f"implied shared-input product rho(SEV,ASMR)*rho(ASIR,ASMR) = {r_sm*r_am:.4f}")

# rank-based partial correlation of SEV with ASIR controlling ASMR (classic Spearman partial)
def rank_partial(a,b,c):
    A=stats.rankdata(s[a]); B=stats.rankdata(s[b]); C=stats.rankdata(s[c])
    lr_a=stats.linregress(C,A); lr_b=stats.linregress(C,B)
    ra=A-(lr_a.intercept+lr_a.slope*C); rb=B-(lr_b.intercept+lr_b.slope*C)
    r,pv=stats.pearsonr(ra,rb); return float(r),float(pv)
rp,p_p = rank_partial("gbd_asbestos_sev","ASIR_Mesothelioma","ASMR_Mesothelioma")
print(f"partial rho(SEV, ASIR | ASMR, rank residuals) = {rp:.4f} p={p_p:.3g}")
# also controlling HDI and ASMR together
def rank_partial2(a,b,c1,c2):
    A=stats.rankdata(s[a]); B=stats.rankdata(s[b]); C1=stats.rankdata(s[c1]); C2=stats.rankdata(s[c2])
    X=np.column_stack([np.ones(len(s)),C1,C2])
    ra=A-X@np.linalg.lstsq(X,A,rcond=None)[0]; rb=B-X@np.linalg.lstsq(X,B,rcond=None)[0]
    r,pv=stats.pearsonr(ra,rb); return float(r),float(pv)
rp2,p_p2 = rank_partial2("gbd_asbestos_sev","ASIR_Mesothelioma","ASMR_Mesothelioma","hdi_value")
print(f"partial rho(SEV, ASIR | ASMR, HDI) = {rp2:.4f} p={p_p2:.3g}")
pd.DataFrame(dict(metric=["rho_SEV_ASIR","rho_SEV_ASMR","rho_ASIR_ASMR","shared_input_product","partial_SEV_ASIR_given_ASMR","partial_SEV_ASIR_given_ASMR_HDI"],
                  value=[r_sa,r_sm,r_am,r_sm*r_am,rp,rp2], n=[n,n,n,n,len(s),len(s)])).to_csv(f"{OUT}/construct_overlap.csv",index=False,encoding="utf-8-sig")

# ---------- 3. MDES over 11-pair family if SEV excluded from multiplicity ------
p11 = fdr.loc[~fdr["pair"].str.contains("Mesothelioma"),"beta_p"].to_numpy()
_,q11,_,_ = multipletests(p11,alpha=0.05,method="fdr_bh")
print(f"\n=== BH over 11 pairs (meso-SEV removed as construct-overlap row) ===")
print(f"BH sig={int((q11<0.05).sum())}/11; q values: {np.round(q11,5).tolist()}")
