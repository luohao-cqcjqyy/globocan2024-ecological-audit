# -*- coding: utf-8 -*-
"""Final prespecified ecological analysis: GLOBOCAN 2024 + official GBD 2023 asbestos SEV.

Adds P1 mesothelioma-GBD asbestos SEV to the primary confirmation family.
UN Comtrade import proxy results remain in asbestos_analysis_results.csv as a
sensitivity analysis and are not included in this FDR family.
"""
import os

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.multitest import multipletests

from pathlib import Path
OUT = Path(__file__).resolve().parent
os.chdir(OUT)
df = pd.read_csv("analysis_master_v3.csv")

PAIRS = [
    # Primary P1 now uses the official IHME GBD 2023 occupational asbestos SEV
    ("P1 Mesothelioma – GBD asbestos SEV",       "ASIR_Mesothelioma",      "gbd_asbestos_sev", True),
    # Primary confirmatory pairs from v2
    ("P2 Kaposi sarcoma – KSHV/HHV8 PAF",        "ASIR_Kaposi sarcoma",    "paf_hhv8",  True),
    ("P3 Nasopharynx – EBV PAF",                 "ASIR_Nasopharynx",       "paf_ebv",   True),
    ("P4 Vulva – HPV PAF",                       "ASIR_Vulva",             "paf_hpv",   True),
    ("P4 Vagina – HPV PAF",                      "ASIR_Vagina",            "paf_hpv",   True),
    ("P4 Penis – HPV PAF",                       "ASIR_Penis",             "paf_hpv",   True),
    ("P6 Hodgkin lymphoma – EBV PAF",            "ASIR_Hodgkin lymphoma",  "paf_ebv",   True),
    ("P2 Kaposi sarcoma – HIV prevalence",       "ASIR_Kaposi sarcoma",    "hiv",       True),
    ("P3 Nasopharynx – smoking",                 "ASIR_Nasopharynx",       "smoking",   True),
    ("P4 Vulva – smoking",                       "ASIR_Vulva",             "smoking",   True),
    ("P4 Vagina – smoking",                      "ASIR_Vagina",            "smoking",   True),
    ("P4 Penis – smoking",                       "ASIR_Penis",             "smoking",   True),
    ("P5 Multiple myeloma – obesity",            "ASIR_Multiple myeloma",  "obesity",   True),
    ("P5 Multiple myeloma – diabetes",           "ASIR_Multiple myeloma",  "diabetes",  True),
    ("P5 Multiple myeloma – physical inactivity","ASIR_Multiple myeloma",  "inactivity",True),
    ("P6 Hodgkin lymphoma – HIV prevalence",     "ASIR_Hodgkin lymphoma",  "hiv",       True),
    ("P7 Gallbladder – obesity",                 "ASIR_Gallbladder",       "obesity",   True),
    ("P7 Gallbladder – diabetes",                "ASIR_Gallbladder",       "diabetes",  True),
    # Exploratory pairs, excluded from FDR
    ("P4 Vulva – HPV vaccination (exploratory)", "ASIR_Vulva",             "hpv_vacc",  False),
    ("P8 Melanoma – NASA CERES UVI (exploratory)","ASIR_Melanoma of skin", "uv_nasa_uvi", False),
]


def bootstrap_spearman(x, y, n=5000, seed=42):
    rng = np.random.default_rng(seed)
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    if len(x) < 8:
        return np.nan, np.nan, np.nan, len(x)
    rho, _ = stats.spearmanr(x, y)
    boots = []
    N = len(x)
    for _ in range(n):
        idx = rng.integers(0, N, N)
        if len(np.unique(x[idx])) < 3:
            continue
        r, _ = stats.spearmanr(x[idx], y[idx])
        if np.isfinite(r):
            boots.append(r)
    lo, hi = np.percentile(boots, [2.5, 97.5]) if boots else (np.nan, np.nan)
    return rho, lo, hi, N


results = []
for label, asir_col, exp_col, primary in PAIRS:
    sub = df[[asir_col, exp_col, "hdi_value"]].copy()
    sub = sub[np.isfinite(sub[asir_col]) & np.isfinite(sub[exp_col])]
    x = sub[exp_col].values
    y = sub[asir_col].values
    rho, lo, hi, N = bootstrap_spearman(x, y)

    beta = p_beta = r2 = np.nan
    n_reg = 0
    reg = sub[np.isfinite(sub["hdi_value"]) & (sub[asir_col] > 0)].copy()
    if len(reg) >= 10:
        X = sm.add_constant(reg[[exp_col, "hdi_value"]].astype(float))
        Y = np.log(reg[asir_col].astype(float))
        try:
            fit = sm.OLS(Y, X).fit(cov_type="HC3")
            beta = fit.params.get(exp_col, np.nan)
            p_beta = fit.pvalues.get(exp_col, np.nan)
            r2 = fit.rsquared
            n_reg = int(fit.nobs)
        except Exception:
            pass

    results.append({
        "pair": label, "exposure": exp_col, "asir": asir_col,
        "primary": primary, "n_countries": N,
        "spearman_rho": rho, "rho_ci_low": lo, "rho_ci_high": hi,
        "beta_lnASIR": beta, "beta_p": p_beta, "R2": r2, "n_reg": n_reg,
    })

res = pd.DataFrame(results)
mask = res["primary"] & res["beta_p"].notna()
pvals = res.loc[mask, "beta_p"].values
rej, qvals, _, _ = multipletests(pvals, alpha=0.05, method="fdr_bh")
res["q_value"] = np.nan
res.loc[mask, "q_value"] = qvals
res["significant"] = False
res.loc[mask, "significant"] = rej
res.to_csv("analysis_results_v3.csv", index=False, encoding="utf-8-sig")

# HDI strata
strat = []
hdi_labels = {1: "Low", 2: "Medium", 3: "High", 4: "Very high"}
for label, asir_col, exp_col, primary in PAIRS:
    for hg in [1, 2, 3, 4]:
        sub = df[(df["hdi_group"] == hg) & np.isfinite(df[asir_col]) & np.isfinite(df[exp_col])]
        if len(sub) >= 8:
            r, p = stats.spearmanr(sub[exp_col], sub[asir_col])
            strat.append({"pair": label, "hdi_group": hdi_labels.get(hg, hg), "n": len(sub), "rho": r, "p": p})
pd.DataFrame(strat).to_csv("analysis_stratified_v3.csv", index=False, encoding="utf-8-sig")

lines = [
    "# 最终生态学分析结果（GLOBOCAN 2024 + 官方 GBD 2023 石棉 SEV）",
    "",
    "分析日期：2026-12-04",
    "",
    "| 配对 | n | Spearman ρ (95%CI) | β(lnASIR) | p | q(BH) | 显著 |",
    "|---|---:|---|---:|---:|---:|---|",
]
for _, r in res.iterrows():
    rho_s = f"{r['spearman_rho']:.3f} [{r['rho_ci_low']:.3f},{r['rho_ci_high']:.3f}]" if np.isfinite(r["spearman_rho"]) else "NA"
    b_s = f"{r['beta_lnASIR']:.4f}" if np.isfinite(r["beta_lnASIR"]) else "NA"
    p_s = f"{r['beta_p']:.4g}" if np.isfinite(r["beta_p"]) else "NA"
    q_s = f"{r['q_value']:.4g}" if np.isfinite(r["q_value"]) else "—"
    sig = "是" if r["significant"] else "否"
    lines.append(f"| {r['pair']} | {r['n_countries']} | {rho_s} | {b_s} | {p_s} | {q_s} | {sig} |")
open("analysis_summary_v3.md", "w", encoding="utf-8").write("\n".join(lines))
print("\n".join(lines))
print("\nDONE: analysis_results_v3.csv, analysis_stratified_v3.csv, analysis_summary_v3.md")
