"""
拉取 UN Comtrade 官方石棉（HS2524）贸易数据，构建国别石棉暴露代理。
数据源：comtradeapi.un.org（联合国商品贸易统计数据库，官方公开 API）
指标：HS2524 石棉进口量（flowCode=M, partnerCode=0=世界），净重 netWgt（公斤）
暴露代理：历史累计/峰值人均净进口量（滞后于发病，匹配 30-40 年潜伏期）
"""
import urllib.request, json, time, csv, sys

BASE = 'https://comtradeapi.un.org/public/v1/preview/C/A/HS'
YEARS = [1992, 1995, 2000, 2005, 2010, 2015, 2020, 2022]
HEADERS = {'User-Agent': 'Mozilla/5.0'}

def fetch(year):
    """拉取某年全部国家的石棉进口（从世界）。"""
    url = f'{BASE}?period={year}&cmdCode=2524&flowCode=M&partnerCode=0'
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            d = json.loads(urllib.request.urlopen(req, timeout=90).read().decode('utf-8', 'replace'))
            rows = d.get('data', [])
            # 每个 reporter 应只有一条（partner=0 世界）；去重取 netWgt
            out = {}
            for r in rows:
                rc = r.get('reporterCode')
                nw = r.get('netWgt')
                if rc and nw and nw > 0:
                    out[int(rc)] = float(nw)
            return out, d.get('count')
        except Exception as e:
            print(f'  [{year}] attempt {attempt+1}: {type(e).__name__} {e}', file=sys.stderr)
            time.sleep(3)
    return {}, 0

def main():
    all_data = {}
    for y in YEARS:
        data, cnt = fetch(y)
        all_data[y] = data
        print(f'year {y}: count={cnt}, with netWgt={len(data)}')
        time.sleep(1)

    # 保存长表
    with open('comtrade_asbestos_imports.csv', 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(['reporter_code', 'year', 'net_weight_kg', 'net_weight_tonnes'])
        for y in YEARS:
            for rc, nw in sorted(all_data[y].items()):
                w.writerow([rc, y, nw, nw / 1000])
    print('saved comtrade_asbestos_imports.csv')

    # 汇总各年覆盖国家交集（与 GCO 匹配需 M49）
    meta = list(csv.DictReader(open('gco2024_popmeta.csv', encoding='utf-8-sig')))
    gco_codes = set(int(m['country']) for m in meta)
    for y in YEARS:
        matched = set(all_data[y]) & gco_codes
        print(f'year {y}: matched to GCO = {len(matched)}')

if __name__ == '__main__':
    main()
