"""
M2 jackknife p-value range and M3 interaction model full coefficients.
All values recomputed from real data in the working directory; no hand-entered values.
"""
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf

BASE = r"C:/Users/63509/WorkBuddy/2026-12-01-23-29-51"
master = pd.read_csv(BASE + r"/analysis_master_v3.csv")

# ---------- M2: KS–HIV 分层 jackknife p 值范围 ----------
hiv = master[np.isfinite(master["hiv"]) &
             np.isfinite(master["ASIR_Kaposi sarcoma"]) &
             np.isfinite(master["hdi_group"])].copy()
rows = []
for g, lab in [(1, "low"), (2, "medium"), (3, "high"), (4, "very_high")]:
    sub = hiv[hiv["hdi_group"].astype(int) == g]
    if len(sub) < 5:
        continue
    rhos, ps = [], []
    for i in sub.index:
        s = sub.drop(index=i)
        r = stats.spearmanr(s["hiv"], s["ASIR_Kaposi sarcoma"])
        rhos.append(r.statistic); ps.append(r.pvalue)
    ps = np.asarray(ps)
    rows.append(dict(hdi=lab, n=len(sub),
                     loo_rho_min=min(rhos), loo_rho_max=max(rhos),
                     loo_p_min=ps.min(), loo_p_max=ps.max(),
                     n_p_lt_001=int((ps < 0.01).sum()),
                     n_p_lt_005=int((ps < 0.05).sum())))
m2 = pd.DataFrame(rows)
m2.to_csv(BASE + r"/audit_M2_jackknife_pvalues.csv", index=False)
print("=== M2 jackknife p ranges ===")
print(m2.to_string(index=False))

# ---------- M3: 胆囊癌–糖尿病 交互模型完整系数 ----------
def fit_interaction(df, tag):
    gb = df[np.isfinite(df["diabetes"]) &
            np.isfinite(df["ASIR_Gallbladder"]) &
            (df["ASIR_Gallbladder"] > 0) &
            np.isfinite(df["hdi_group"])].copy()
    gb["y"] = np.log(gb["ASIR_Gallbladder"])
    gb["grp"] = gb["hdi_group"].astype(int)
    mod = smf.ols("y ~ diabetes + C(grp) + diabetes:C(grp)", data=gb).fit(cov_type="HC3")
    terms = [t for t in mod.params.index if ":C(grp)" in t]
    R = np.zeros((len(terms), len(mod.params)))
    for i, t in enumerate(terms):
        R[i, list(mod.params.index).index(t)] = 1
    p_overall = float(np.asarray(mod.f_test(R).pvalue).ravel()[0])
    out = pd.DataFrame({
        "term": mod.params.index,
        "beta": mod.params.values,
        "se_HC3": mod.bse.values,
        "p": mod.pvalues.values,
        "ci_low": mod.conf_int()[0].values,
        "ci_high": mod.conf_int()[1].values,
    })
    out["dataset"] = tag
    out["n_model"] = int(mod.nobs)
    out["p_overall_F"] = p_overall
    return out, terms, p_overall

o3, terms3, p_overall_v3 = fit_interaction(master, "v3")
print("\n=== M3 interaction full coefficients (v3) ===")
print("n=", o3["n_model"].iloc[0], "overall F p=", p_overall_v3)
print(o3.to_string(index=False))
o3.to_csv(BASE + r"/audit_M3_interaction_full_v3.csv", index=False)

# 核查 n=170 / p=0.0222 是否来自更早版本 analysis_master.csv
try:
    older = pd.read_csv(BASE + r"/analysis_master.csv")
    if all(c in older.columns for c in ["diabetes", "ASIR_Gallbladder", "hdi_group"]):
        o_old, _, p_old = fit_interaction(older, "v1")
        print("\n=== M3 interaction full coefficients (v1 analysis_master.csv) ===")
        print("n=", o_old["n_model"].iloc[0], "overall F p=", p_old)
        print(o_old.to_string(index=False))
        o_old.to_csv(BASE + r"/audit_M3_interaction_full_v1.csv", index=False)
except Exception as e:
    print("v1 check skipped:", e)
