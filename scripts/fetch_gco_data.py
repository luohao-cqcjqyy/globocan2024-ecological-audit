# -*- coding: utf-8 -*-
"""从 IARC GCO canapi 拉取 GLOBOCAN 2024 全量官方数据，构建分析主数据集。
数据源：https://canapi.iarc.who.int/api/globocan/v3/2024/
输出：gco2024_incidence.csv, gco2024_mortality.csv, gco2024_popmeta.csv
"""
import urllib.request, json, csv, time, os

BASE = 'https://canapi.iarc.who.int/api/globocan/v3/2024/'
OUT = r'C:\Users\63509\WorkBuddy\2026-12-01-23-29-51'
os.chdir(OUT)

def get(path, timeout=120, retries=3):
    u = BASE + path
    for i in range(retries):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            r = urllib.request.urlopen(req, timeout=timeout)
            return json.loads(r.read().decode('utf-8', 'replace'))
        except Exception as e:
            if i == retries - 1:
                raise
            time.sleep(2 * (i + 1))

# 1) 人口元数据（含 HDI、建模方法）
pops = get('meta/populations/all/')
pop_fields = ['country','label','short_label','country_iso3','continent_code','area_label',
              'hdi_value','hdi_group','hdi_label','income_group','income_label',
              'method_incidence','method_mortality','who_region']
with open('gco2024_popmeta.csv','w',newline='',encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=pop_fields, extrasaction='ignore')
    w.writeheader()
    for p in pops:
        w.writerow({k:p.get(k,'') for k in pop_fields})
print('popmeta rows:', len(pops))

# 2) 癌种元数据
cancers = get('meta/cancers/all/')
with open('gco2024_cancers.csv','w',newline='',encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=['id','label','ICD'], extrasaction='ignore')
    w.writeheader()
    for c in cancers:
        w.writerow({'id':c.get('id'),'label':c.get('label'),'ICD':c.get('ICD','')})

# 目标癌种 id（方案所需）
target_ids = [18,19,4,21,22,26,35,33,12,16]  # 间皮瘤/卡波西/鼻咽/外阴/阴道/阴茎/骨髓瘤/霍奇金/胆囊/黑色素瘤
fields = ['country_code','sex','type','cancer_code','total','total_pop','asr','crude_rate','cum_risk_74','ui_low','ui_high']

def fetch_all(typ, fname):
    rows = []
    for cid in target_ids:
        # type: 0=发病 1=死亡; sex=0 两性; population=all
        data = get(f'data/rate/{typ}/0/all/{cid}/')
        dataset = data.get('dataset', data) if isinstance(data, dict) else data
        for r in dataset:
            ui = r.get('ui', {}) or {}
            rows.append({
                'country_code': r.get('country_code'), 'sex': r.get('sex'),
                'type': r.get('type'), 'cancer_code': r.get('cancer_code'),
                'total': r.get('total'), 'total_pop': r.get('total_pop'),
                'asr': r.get('asr'), 'crude_rate': r.get('crude_rate'),
                'cum_risk_74': r.get('cum_risk_74'),
                'ui_low': ui.get('low'), 'ui_high': ui.get('high'),
            })
        print(f'type={typ} cancer={cid}: {len(dataset)} rows')
    with open(fname,'w',newline='',encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(fname, 'total rows:', len(rows))

fetch_all(0, 'gco2024_incidence.csv')
fetch_all(1, 'gco2024_mortality.csv')
print('DONE')
