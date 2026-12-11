"""真实计算：null 结果的 MDES + 12对FDR家族依赖性结构。
全部来自 analysis_master_v3.csv。"""
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv(r"C:/Users/63509/WorkBuddy/2026-12-01-23-29-51/analysis_master_v3.csv")
z_a = stats.norm.ppf(0.975)   # 1.96, alpha=0.05 two-sided
z_b = stats.norm.ppf(0.80)    # 0.8416, power=80%

def mdes_rho(n):
    """Fisher-z 近似：可检测的最小 |rho| (alpha=.05, power=.80)"""
    # 解 rho/sqrt((1-rho^2)/(n-3)) = z_a+z_b
    z = (z_a + z_b) / np.sqrt(n - 3)
    rho = z / np.sqrt(1 + z**2)
    return rho

rows = []
# KS–HIV 分层的 null（high/very-high）
for lab, n in [("KS–HIV low", 32), ("KS–HIV medium", 31),
               ("KS–HIV high", 34), ("KS–HIV very-high", 45),
               ("Meso–SEV low", 33), ("Meso–SEV medium", 37),
               ("Meso–SEV high", 42), ("Meso–SEV very-high", 62)]:
    rows.append(dict(stratum=lab, n=n, MDES_rho80=mdes_rho(n)))
m = pd.DataFrame(rows)
print("=== MDES (alpha=.05, power=.80, Fisher-z approx) ===")
print(m.to_string(index=False))
m.to_csv(r"C:/Users/63509/WorkBuddy/2026-12-01-23-29-51/bmc_mdes.csv", index=False)

# 12对FDR家族的暴露相关性（依赖性结构）
print("\n=== 暴露列检查 ===")
expo_map = {
    "mesothelioma–SEV": "gbd_asbestos_sev",
    "Kaposi–HIV": "hiv",
    "gallbladder–diabetes": "diabetes",
    "nasopharynx–smoking": "smoking",
    "myeloma–obesity": "bmi",
    "myeloma–inactivity": "physical_inactivity",
    "myeloma–diabetes": "diabetes",
    "Hodgkin–HIV": "hiv",
    "gallbladder–obesity": "bmi",
    "vulva–smoking": "smoking",
    "vagina–smoking": "smoking",
    "penis–smoking": "smoking",
}
print("candidate exposure cols in data:", [c for c in d.columns if any(k in c.lower() for k in
      ['hiv','smok','bmi','diabet','inactiv','obes','sev'])])

# 计算共享暴露对之间的 Spearman（用共同国家样本）
def rho_pair(c1, c2):
    s = d[[c1, c2]].dropna()
    if len(s) < 10: return np.nan, len(s)
    r, _ = stats.spearmanr(s[c1], s[c2])
    return r, len(s)

if all(c in d.columns for c in ["hiv", "smoking", "bmi", "diabetes", "physical_inactivity"]):
    checks = [
        ("smoking", "bmi"), ("smoking", "diabetes"),
        ("hiv", "smoking"), ("hiv", "diabetes"),
        ("bmi", "diabetes"), ("bmi", "physical_inactivity"),
    ]
    dep = []
    for a, b in checks:
        r, n = rho_pair(a, b)
        dep.append(dict(exposure_a=a, exposure_b=b, rho=r, n=n))
    depdf = pd.DataFrame(dep)
    print("\n=== 暴露间依赖性（同一批国家） ===")
    print(depdf.to_string(index=False))
    depdf.to_csv(r"C:/Users/63509/WorkBuddy/2026-12-01-23-29-51/bmc_dependence.csv", index=False)
