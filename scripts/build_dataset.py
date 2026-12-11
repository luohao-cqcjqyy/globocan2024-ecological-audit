# -*- coding: utf-8 -*-
"""构建统一分析数据集：GLOBOCAN 2024 ASIR/ASMR/HDI + WHO GHO 国别暴露。
配对（仅用官方公开可得暴露）：
  P2 卡波西(19)–HIV患病率(MDG_0000000029)
  P3 鼻咽(4)–吸烟(M_Est_cig_curr)
  P4 外阴(21)/阴道(22)/阴茎(26)–吸烟 + HPV疫苗(SDGHPVRECEIVED)
  P5 骨髓瘤(35)–肥胖(NCD_BMI_30A)/糖尿病(NCD_DIABETES_PREVALENCE_CRUDE)/体力活动不足(NCD_PAA)
  P6 霍奇金(33)–HIV患病率
  P7 胆囊(12)–肥胖/糖尿病
  P8 黑色素瘤(16)–UV(UV_1)
  P1 间皮瘤(18)–石棉：GBD需登录，未获取（标注）
输出：analysis_master.csv（长表：每国每癌种一行 + 暴露列）
"""
import pandas as pd, numpy as np, os

OUT = r'C:\Users\63509\WorkBuddy\2026-12-01-23-29-51'
os.chdir(OUT)

# ---------- GCO 主数据 ----------
inc = pd.read_csv('gco2024_incidence.csv')
mort = pd.read_csv('gco2024_mortality.csv')
meta = pd.read_csv('gco2024_popmeta.csv')

# 只保留真实国家（有 ISO3）
meta = meta[meta['country_iso3'].notna()].copy()
code2iso = dict(zip(meta['country'], meta['country_iso3']))
real_codes = set(code2iso)

# 癌种名映射
cancer_names = {18:'Mesothelioma',19:'Kaposi sarcoma',4:'Nasopharynx',21:'Vulva',
                22:'Vagina',26:'Penis',35:'Multiple myeloma',33:'Hodgkin lymphoma',
                12:'Gallbladder',16:'Melanoma of skin'}

# 发病宽表：index=iso3, columns=cancer -> asr
inc = inc[inc['country_code'].isin(real_codes)].copy()
inc['iso3'] = inc['country_code'].map(code2iso)
inc['cancer'] = inc['cancer_code'].map(cancer_names)
asir = inc.pivot_table(index='iso3', columns='cancer', values='asr', aggfunc='first')

# 死亡宽表
mort = mort[mort['country_code'].isin(real_codes)].copy()
mort['iso3'] = mort['country_code'].map(code2iso)
mort['cancer'] = mort['cancer_code'].map(cancer_names)
asmr = mort.pivot_table(index='iso3', columns='cancer', values='asr', aggfunc='first')

# 元数据
m = meta.set_index('country_iso3')[['hdi_value','hdi_group','hdi_label','income_group','method_incidence','method_mortality','label']].copy()
m['hdi_value'] = pd.to_numeric(m['hdi_value'], errors='coerce')

# ---------- WHO GHO 暴露 ----------
def gho_latest(col, alias, dim1='SEX_BTSX', dim2=None, want_year=None):
    """取每个国家最近可得年份的 NumericValue，输出列以 alias 命名。"""
    df = pd.read_csv(f'who_gho_{col}.csv')
    df = df[df['NumericValue'].notna()]
    if dim1 and 'Dim1' in df.columns:
        df = df[df['Dim1'] == dim1]
    if dim2 and 'Dim2' in df.columns:
        df = df[df['Dim2'] == dim2]
    df = df[df['TimeDim'].notna()]
    # 优先取指定年份附近（<=want_year 的最近年份），否则全期最近
    if want_year:
        df = df[df['TimeDim'] <= want_year]
    idx = df.groupby('SpatialDim')['TimeDim'].idxmax()
    out = df.loc[idx, ['SpatialDim','TimeDim','NumericValue']].copy()
    out.columns = ['iso3', f'{alias}_year', alias]
    return out.set_index('iso3')

# 各暴露：目标年份以 2021-2024 为主（与 GLOBOCAN 2024 同期或略早）
exposures = {
    'obesity': gho_latest('NCD_BMI_30A', 'obesity', dim1='SEX_BTSX', want_year=2022),
    'diabetes': gho_latest('NCD_DIABETES_PREVALENCE_CRUDE', 'diabetes', dim1='SEX_BTSX', dim2='AGEGROUP_YEARS18-PLUS', want_year=2022),
    'smoking': gho_latest('M_Est_cig_curr', 'smoking', dim1='SEX_BTSX', want_year=2022),
    'inactivity': gho_latest('NCD_PAA', 'inactivity', dim1='SEX_BTSX', dim2='AGEGROUP_YEARS18-PLUS', want_year=2022),
    'hiv': gho_latest('MDG_0000000029', 'hiv', dim1=None, want_year=2022),
    'hpv_vacc': gho_latest('SDGHPVRECEIVED', 'hpv_vacc', dim1=None, want_year=2023),
    'uv': gho_latest('UV_1', 'uv', dim1=None),
}

# ---------- 合并 ----------
master = m.copy()
for c in cancer_names.values():
    master[f'ASIR_{c}'] = asir.get(c, np.nan)
    master[f'ASMR_{c}'] = asmr.get(c, np.nan)
for name, ex in exposures.items():
    master = master.join(ex, how='left')

master.to_csv('analysis_master.csv', encoding='utf-8-sig')

# ---------- 覆盖度报告 ----------
print('=== 分析数据集 ===')
print('shape', master.shape)
print('columns', len(master.columns))
print('\n=== 各暴露覆盖国家数（有值）===')
for name in exposures:
    col = name
    n = master[col].notna().sum()
    print(f'  {name:12s}: {n}')
print('\n=== 各配对有效国家数（癌种ASIR + 暴露均非缺失）===')
pairs = {
 'P2 Kaposi-HIV': ('ASIR_Kaposi sarcoma','hiv'),
 'P3 Nasopharynx-smoking': ('ASIR_Nasopharynx','smoking'),
 'P4 Vulva-smoking': ('ASIR_Vulva','smoking'),
 'P4 Vagina-smoking': ('ASIR_Vagina','smoking'),
 'P4 Penis-smoking': ('ASIR_Penis','smoking'),
 'P4 Vulva-HPVvacc': ('ASIR_Vulva','hpv_vacc'),
 'P5 Myeloma-obesity': ('ASIR_Multiple myeloma','obesity'),
 'P5 Myeloma-diabetes': ('ASIR_Multiple myeloma','diabetes'),
 'P5 Myeloma-inactivity': ('ASIR_Multiple myeloma','inactivity'),
 'P6 Hodgkin-HIV': ('ASIR_Hodgkin lymphoma','hiv'),
 'P7 Gallbladder-obesity': ('ASIR_Gallbladder','obesity'),
 'P7 Gallbladder-diabetes': ('ASIR_Gallbladder','diabetes'),
 'P8 Melanoma-UV': ('ASIR_Melanoma of skin','uv'),
}
for k,(a,b) in pairs.items():
    n = (master[a].notna() & master[b].notna()).sum()
    print(f'  {k:28s}: {n}')
print('\nDONE -> analysis_master.csv')
