# -*- coding: utf-8 -*-
"""从 WHO GHO OData API 拉取国别暴露数据（官方）。
指标：肥胖 NCD_BMI_30A、糖尿病 NCD_DIABETES_PREVALENCE_CRUDE、
当前吸烟 M_Est_cig_curr、每日吸烟 M_Est_tob_daily、体力活动（待查代码）。
输出：who_gho_<code>.csv
"""
import urllib.request, json, csv, os, time

BASE = 'https://ghoapi.azureedge.net/api/'
OUT = r'C:\Users\63509\WorkBuddy\2026-12-01-23-29-51'

def get(path, timeout=90, retries=3):
    u = BASE + path
    for i in range(retries):
        try:
            req = urllib.request.Request(u, headers={'User-Agent':'Mozilla/5.0'})
            r = urllib.request.urlopen(req, timeout=timeout)
            return json.loads(r.read().decode('utf-8','replace'))
        except Exception as e:
            if i == retries-1: raise
            time.sleep(2*(i+1))

os.chdir(OUT)

# 先查体力活动指标代码（用 URL 编码避免控制字符错误）
import urllib.parse
for kw in ['physical inactivity','insufficient physical activity','physical activity']:
    q = urllib.parse.quote(f"contains(IndicatorName,'{kw}')")
    d = get(f'Indicator?$filter={q}&$format=json')
    vals = d.get('value',[])
    print(f'--- {kw}: {len(vals)}')
    for v in vals[:15]:
        print('  ',v.get('IndicatorCode'),'|',v.get('IndicatorName'))

# 目标指标代码
codes = ['NCD_BMI_30A','NCD_DIABETES_PREVALENCE_CRUDE','M_Est_cig_curr','M_Est_tob_daily']

fields = ['IndicatorCode','SpatialDim','TimeDim','Dim1','Dim2','Value','NumericValue','Low','High']
for code in codes:
    try:
        d = get(f'{code}?$format=json')
        vals = d.get('value',[])
        # 只保留国家级
        rows = [v for v in vals if v.get('SpatialDimType')=='COUNTRY']
        with open(f'who_gho_{code}.csv','w',newline='',encoding='utf-8-sig') as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
            w.writeheader()
            for v in rows:
                w.writerow({k:v.get(k,'') for k in fields})
        # 年份范围
        years = sorted(set(v.get('TimeDim') for v in rows if v.get('TimeDim')))
        print(f'{code}: {len(rows)} country rows, years {years[0] if years else "-"}..{years[-1] if years else "-"}')
    except Exception as e:
        print(code,'ERR',type(e).__name__,str(e)[:100])
print('DONE')
