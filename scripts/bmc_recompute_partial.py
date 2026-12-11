"""Recompute the very-high-HDI partial correlation for the BMC manuscript from source data.
全部来自 analysis_master_v3.csv，无任何手工赋值。"""
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv(r"C:/Users/63509/WorkBuddy/2026-12-01-23-29-51/analysis_master_v3.csv")
s = d[(d["hdi_group"] == 4) & np.isfinite(d["ASIR_Mesothelioma"]) &
      np.isfinite(d["gbd_asbestos_sev"]) & np.isfinite(d["hdi_value"])].copy()
n = len(s)
print("very-high HDI subset n =", n)

# 1) SEV–ASIR 原始 Spearman（ρ=0.878 应在此）
rho_sev_asir, p1 = stats.spearmanr(s["gbd_asbestos_sev"], s["ASIR_Mesothelioma"])
# 2) SEV–HDI value Spearman（ρ=0.713 应在此）
rho_sev_hdi, p2 = stats.spearmanr(s["gbd_asbestos_sev"], s["hdi_value"])
# 3) HDI–ASIR
rho_hdi_asir, p3 = stats.spearmanr(s["hdi_value"], s["ASIR_Mesothelioma"])
print(f"SEV–ASIR rho = {rho_sev_asir:.6f} (p={p1:.3g})")
print(f"SEV–HDI  rho = {rho_sev_hdi:.6f} (p={p2:.3g})")
print(f"HDI–ASIR rho = {rho_hdi_asir:.6f} (p={p3:.3g})")

# 4) rank-based partial correlation：对三变量的秩做残差化
r_sev = stats.rankdata(s["gbd_asbestos_sev"])
r_asir = stats.rankdata(s["ASIR_Mesothelioma"])
r_hdi = stats.rankdata(s["hdi_value"])

def residual(y, x):
    X = np.column_stack([np.ones(len(x)), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return y - X @ beta

res_sev = residual(r_sev, r_hdi)
res_asir = residual(r_asir, r_hdi)
rho_partial, p4 = stats.spearmanr(res_sev, res_asir)
# Pearson 版本（rank-residual 后常用 Pearson）
rho_partial_pearson, p4p = stats.pearsonr(res_sev, res_asir)
print(f"partial (rank-residual, Spearman on residuals) rho = {rho_partial:.6f} (p={p4:.3g})")
print(f"partial (rank-residual, Pearson on residuals)  r  = {rho_partial_pearson:.6f} (p={p4p:.3g})")

# 5) 经典 Spearman 偏相关公式：r12.3 = (r12 - r13*r23)/sqrt((1-r13^2)(1-r23^2))
def classic_partial(r12, r13, r23):
    return (r12 - r13*r23)/np.sqrt((1-r13**2)*(1-r23**2))
pc = classic_partial(rho_sev_asir, rho_sev_hdi, rho_hdi_asir)
print(f"classic partial (formula on rho) = {pc:.6f}")

# 6) 稿件声称的 0.750 是"control HDI attenuated but did not remove"，与 0.878 比是衰减
print("\n=== 判定 ===")
print(f"原始 SEV–ASIR rho = {rho_sev_asir:.3f}；偏相关 = {rho_partial:.3f}")
print(f"偏相关相对 SEV–ASIR 是否衰减: {'是' if rho_partial < rho_sev_asir else '否'}")
print(f"Partial rho 0.750 vs 0.713: 0.713 is the SEV-HDI correlation, not the SEV-ASIR correlation")

# 保存
out = pd.DataFrame([dict(
    n=n, rho_sev_asir=rho_sev_asir, p_sev_asir=p1,
    rho_sev_hdi=rho_sev_hdi, p_sev_hdi=p2,
    rho_hdi_asir=rho_hdi_asir, p_hdi_asir=p3,
    partial_rank_spearman=rho_partial, p_partial=p4,
    partial_rank_pearson=rho_partial_pearson, p_partial_pearson=p4p,
    partial_classic_formula=pc)])
out.to_csv(r"C:/Users/63509/WorkBuddy/2026-12-01-23-29-51/bmc_partial_recompute.csv", index=False)
print("\nsaved bmc_partial_recompute.csv")
