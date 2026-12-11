"""
石棉暴露代理 vs 间皮瘤 ASIR 生态学分析
暴露：UN Comtrade HS2524 石棉净进口量（官方），按 GCO 人口标准化为人均公斤
主分析：2000 年人均进口（覆盖86国，匹配石棉潜伏期）；敏感性：1995/2010 年
结局：GLOBOCAN 2024 间皮瘤 ASIR（id=18）
方法：Spearman 相关 + ln(ASIR)~ln(暴露)+HDI 校正回归 + BH-FDR
"""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
import pandas as pd, numpy as np
from scipy import stats
import statsmodels.api as sm

meta = pd.read_csv('gco2024_popmeta.csv')
inc = pd.read_csv('gco2024_incidence.csv')
com = pd.read_csv('comtrade_asbestos_imports.csv')

# 间皮瘤 ASIR（code 18）
meso = inc[(inc['cancer_code'] == 18) & (inc['sex'] == 0)].copy()
meso = meso[['country_code', 'asr']].rename(columns={'asr': 'ASIR_meso'})
# 人口（取 code 18 的 total_pop）
pop = inc[(inc['cancer_code'] == 18) & (inc['sex'] == 0)][['country_code', 'total_pop']].drop_duplicates()

# HDI
hdi = meta[['country', 'hdi_value', 'hdi_group', 'country_iso3', 'label']].rename(
    columns={'country': 'country_code', 'label': 'country_name'})

def year_proxy(y):
    """人均石棉进口（kg/人），取该年净进口总量/GCO人口。"""
    c = com[com['year'] == y][['reporter_code', 'net_weight_kg']].rename(
        columns={'reporter_code': 'country_code'})
    df = c.merge(pop, on='country_code').merge(meso, on='country_code').merge(hdi, on='country_code')
    df['asbestos_kg_pc'] = df['net_weight_kg'] / df['total_pop']
    # 仅保留进口量>0 且 ASIR>0 的国家（0 值不参与暴露-结局相关与对数回归）
    df = df[(df['net_weight_kg'] > 0) & (df['ASIR_meso'] > 0)].copy()
    return df

def analyze(df, label):
    n = len(df)
    rho, p = stats.spearmanr(df['asbestos_kg_pc'], df['ASIR_meso'])
    # ln-ln 回归 + HDI 校正
    x = np.log(df['asbestos_kg_pc'].replace(0, np.nan))
    y = np.log(df['ASIR_meso'].replace(0, np.nan))
    ok = x.notna() & y.notna() & df['hdi_value'].notna()
    X = sm.add_constant(pd.DataFrame({'ln_asbestos': x[ok], 'hdi': df['hdi_value'][ok]}))
    model = sm.OLS(y[ok], X).fit(cov_type='HC3')
    print(f'=== {label} (n={n}) ===')
    print(f'  Spearman rho = {rho:.3f}, p = {p:.5f}')
    print(f'  ln-ln adj HDI: beta_lnAsbestos = {model.params["ln_asbestos"]:.3f}, '
          f'p = {model.pvalues["ln_asbestos"]:.4f}, R2 = {model.rsquared:.3f}, n_model = {int(ok.sum())}')
    # HDI 分层
    for g in [1, 2, 3, 4]:
        sub = df[df['hdi_group'] == g]
        if len(sub) >= 8:
            r, pv = stats.spearmanr(sub['asbestos_kg_pc'], sub['ASIR_meso'])
            print(f'  HDI group {g}: n={len(sub)}, rho={r:.3f}, p={pv:.4f}')
    return {'label': label, 'n': n, 'rho': rho, 'p': p,
            'beta': model.params['ln_asbestos'], 'beta_p': model.pvalues['ln_asbestos']}

def main():
    rows = []
    for y in [2000, 1995, 2010, 2022]:
        df = year_proxy(y)
        if len(df) >= 10:
            rows.append(analyze(df, f'asbestos import {y}'))
        print()
    out = pd.DataFrame(rows)
    out.to_csv('asbestos_analysis_results.csv', index=False)
    print('saved asbestos_analysis_results.csv')

if __name__ == '__main__':
    main()
