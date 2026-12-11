"""Cluster-robust recomputation from genuine source CSVs. No hand-entered values."""
import csv, math
import pandas as pd
from statsmodels.stats.multitest import multipletests

OUT = "output/cluster_robustness"
import os; os.makedirs(OUT, exist_ok=True)

# ---- 1. Read 12-pair confirmatory family -------------------------------------
fdr = pd.read_csv("verification_fdr_independent12.csv", encoding="utf-8-sig")
fdr["cancer"] = fdr["pair"].str.extract(r"^(P\d+ [^–]+)", expand=False).str.strip()
# map to cancer key explicitly by pair prefix
def cancer_key(pair):
    if "Mesothelioma" in pair: return "Mesothelioma"
    if "Kaposi" in pair: return "Kaposi sarcoma"
    if "Nasopharynx" in pair: return "Nasopharynx"
    if "Vulva" in pair: return "Vulva"
    if "Vagina" in pair: return "Vagina"
    if "Penis" in pair: return "Penis"
    if "Multiple myeloma" in pair: return "Multiple myeloma"
    if "Hodgkin" in pair: return "Hodgkin lymphoma"
    if "Gallbladder" in pair: return "Gallbladder"
    raise ValueError(pair)
fdr["ca"] = fdr["pair"].map(cancer_key)
def exposure_key(pair):
    if "SEV" in pair: return "GBD asbestos SEV"
    if "HIV" in pair: return "HIV prevalence"
    if "smoking" in pair: return "Smoking"
    if "obesity" in pair: return "Obesity"
    if "diabetes" in pair: return "Diabetes"
    if "inactivity" in pair: return "Physical inactivity"
    raise ValueError(pair)
fdr["exp"] = fdr["pair"].map(exposure_key)
p = fdr["beta_p"].to_numpy()
n = len(p)

# BH (baseline, same as paper) and BY over all 12
_, q_bh, _, _ = multipletests(p, alpha=0.05, method="fdr_bh")
_, q_by, _, _ = multipletests(p, alpha=0.05, method="fdr_by")
fdr["q_bh_recomputed"] = q_bh
fdr["q_by"] = q_by
fdr["sig_bh"] = q_bh < 0.05
fdr["sig_by"] = q_by < 0.05

# ---- 2. Cluster-sensitivity families ----------------------------------------
def cluster_representatives(frame, key):
    """One representative pair per cluster = smallest raw beta_p in that cluster."""
    reps = frame.loc[frame.groupby(key)["beta_p"].idxmin()].copy()
    reps = reps.sort_values("beta_p")
    _, q, _, _ = multipletests(reps["beta_p"].to_numpy(), alpha=0.05, method="fdr_bh")
    reps["q_cluster_bh"] = q
    reps["sig_cluster_bh"] = q < 0.05
    return reps

ca_reps = cluster_representatives(fdr, "ca")
exp_reps = cluster_representatives(fdr, "exp")

# ---- 3. Mesothelioma zero handling: rho n vs beta n --------------------------
master = pd.read_csv("analysis_master_v3.csv", encoding="utf-8-sig")
meso = master[["country_iso3","hdi_group","ASIR_Mesothelioma","gbd_asbestos_sev","hdi_value"]].copy()
z = pd.read_csv("audit_M7_zero_kendall.csv")
zero_rows = []
for _, r in z.iterrows():
    zero_rows.append(dict(hdi_group=r["hdi_group"], n=int(r["n"]), n_zero=int(r["n_zero"]),
                          zero_frac=round(float(r["zero_frac"])*100,1),
                          kendall_tau_b=round(float(r["kendall_tau_b"]),3),
                          kendall_p=round(float(r["kendall_p"]),4)))
n_rho = int(meso["ASIR_Mesothelioma"].notna().sum() & 0)  # placeholder replaced below
rho_mask = meso["ASIR_Mesothelioma"].notna() & meso["gbd_asbestos_sev"].notna()
n_rho = int(rho_mask.sum())
beta_mask = rho_mask & (meso["ASIR_Mesothelioma"] > 0) & meso["hdi_value"].notna()
n_beta = int(beta_mask.sum())
all_zero = int((meso["ASIR_Mesothelioma"] == 0).sum())

# ---- 4. Stratum pattern per confirmatory pair -------------------------------
strat = pd.read_csv("analysis_stratified_v3.csv")
patterns = []
for pair in fdr["pair"]:
    sub = strat[strat["pair"] == pair].copy()
    if len(sub) != 4:
        patterns.append(dict(pair=pair, pattern="n/a", detail="missing strata"))
        continue
    order = ["Low","Medium","High","Very high"]
    sub["ord"] = sub["hdi_group"].map({k:i for i,k in enumerate(order)})
    sub = sub.sort_values("ord")
    sig = []
    for _, r in sub.iterrows():
        mark = ("+" if r["rho"] > 0 else "-") if r["p"] < 0.05 else "0"
        sig.append(mark)
    patterns.append(dict(pair=pair, pattern="".join(sig),
                         detail="; ".join(f"{r.hdi_group}: rho={r.rho:+.3f}, p={r.p:.3g}, n={int(r.n)}"
                                          for _, r in sub.iterrows())))
pat = pd.DataFrame(patterns)

# ---- 5. Hodgkin–HIV reclassification evidence --------------------------------
hh = fdr[fdr["pair"].str.contains("Hodgkin", regex=False)].iloc[0]

# ---- write outputs -----------------------------------------------------------
fdr.to_csv(f"{OUT}/fdr12_bh_by_cluster.csv", index=False, encoding="utf-8-sig")
ca_reps.to_csv(f"{OUT}/cluster_by_cancer_representative.csv", index=False, encoding="utf-8-sig")
exp_reps.to_csv(f"{OUT}/cluster_by_exposure_representative.csv", index=False, encoding="utf-8-sig")
pd.DataFrame(zero_rows).to_csv(f"{OUT}/mesothelioma_zero_distribution.csv", index=False, encoding="utf-8-sig")
pat.to_csv(f"{OUT}/stratum_patterns.csv", index=False, encoding="utf-8-sig")

print("=== BH / BY over 12 confirmatory pairs ===")
for _, r in fdr.sort_values("beta_p").iterrows():
    print(f"{r['pair'][:42]:42s} p={r['beta_p']:.3g} qBH={r['q_bh_recomputed']:.3g} qBY={r['q_by']:.3g} "
          f"BHsig={r['sig_bh']} BYsig={r['sig_by']}")
print(f"\nBY c(12) = {sum(1/i for i in range(1,13)):.4f}")
print(f"BY-significant pairs: {int(fdr['sig_by'].sum())}/12; BH-significant: {int(fdr['sig_bh'].sum())}/12")
print("\n=== Cluster by cancer (representative = min raw p) ===")
for _, r in ca_reps.iterrows():
    print(f"{r['ca']:20s} {r['pair'][:40]:40s} p={r['beta_p']:.3g} q={r['q_cluster_bh']:.3g} sig={r['sig_cluster_bh']}")
print("\n=== Cluster by exposure ===")
for _, r in exp_reps.iterrows():
    print(f"{r['exp']:22s} {r['pair'][:40]:40s} p={r['beta_p']:.3g} q={r['q_cluster_bh']:.3g} sig={r['sig_cluster_bh']}")
print(f"\n=== Mesothelioma zeros === total ASIR known={int(meso['ASIR_Mesothelioma'].notna().sum())}, zero={all_zero}, rho_n={n_rho}, beta_n={n_beta}")
print(pd.DataFrame(zero_rows).to_string(index=False))
print("\n=== Stratum patterns (L/M/H/VH; +/- sig, 0 null) ===")
for _, r in pat.iterrows():
    print(f"{r['pair'][:46]:46s} {r['pattern']}")
print(f"\n=== Hodgkin-HIV === beta={hh['beta']:.4f} CI=({hh['beta_ci_lo']:.4f},{hh['beta_ci_hi']:.4f}) p={hh['beta_p']:.3f} rho={hh['rho']:.3f}")
