# -*- coding: utf-8 -*-
"""从 NASA GIBS 官方瓦片重新提取月度 UVI，构建 4 个暴露窗口（问题8）。
复用 fetch_nasa_uvi.py 的已验证取样逻辑；数据全部来自官方 GIBS 瓦片+官方色标+World Bank 坐标。
输出 nasa_ceres_uvi_windows.csv，含每国 4 窗口均值与每月原始值矩阵。"""
import io, json, math, re, time, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image

OUT = Path(r"C:\Users\63509\WorkBuddy\2026-12-01-23-29-51")
WB_JSON = Path(r"C:\Users\63509\AppData\Local\Temp\wb_countries.json")
LAYER = "CERES_Combined_Surface_UV_Index_All_Sky_Monthly"
TILE_TMPL = ("https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/" + LAYER
             + "/default/{date}/2km/{zoom}/{row}/{col}.png")
COLORMAP_URL = ("https://gibs.earthdata.nasa.gov/colormaps/v1.3/"
                + LAYER + ".xml")
ZOOM = 2; MATRIX_W, MATRIX_H = 5, 3; TILE_W, TILE_H = 512, 512
START, END = date(2005, 1, 1), date(2021, 7, 1)


def fetch_bytes(url, retries=3):
    last = None
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read()
        except Exception as e:
            last = e; time.sleep(1 + a)
    raise RuntimeError(f"{url}: {last}")


def month_sequence():
    out = []
    for y in range(START.year, END.year + 1):
        for mth in (1, 4, 7, 10):
            if (y, mth) < (START.year, START.month): continue
            if (y, mth) > (END.year, END.month): continue
            out.append(f"{y:04d}-{mth:02d}-01")
    return out


def load_colormap():
    root = ET.fromstring(fetch_bytes(COLORMAP_URL))
    cmap = None
    for node in root.findall("ColorMap"):
        if node.attrib.get("title") in ("Surface UV Index All-Sky", "Surface UV Index"):
            cmap = node; break
    if cmap is None: raise RuntimeError("no Surface UV Index colormap")
    mp = {}
    for e in cmap.find("Entries").findall("ColorMapEntry"):
        rgb = tuple(int(x) for x in e.attrib["rgb"].split(","))
        nums = re.findall(r"-?\d+(?:\.\d+)?", e.attrib.get("sourceValue", ""))
        if not nums: continue
        lo = float(nums[0]); hi = float(nums[1]) if len(nums) > 1 else lo
        if math.isinf(lo) or lo < 0: lo = 0.0
        if math.isinf(hi): hi = lo + 0.5
        mp[rgb] = (lo + hi) / 2.0
    return mp


def tile_xy(lat, lon):
    lon_left, lat_top = -180.0, 90.0
    deg_x, deg_y = 360.0 / MATRIX_W, 180.0 / MATRIX_H
    col = min(MATRIX_W-1, max(0, int((lon-lon_left)/deg_x)))
    row = min(MATRIX_H-1, max(0, int((lat_top-lat)/deg_y)))
    x = min(TILE_W-1, max(0, int(((lon-(lon_left+col*deg_x))/deg_x)*TILE_W)))
    y = min(TILE_H-1, max(0, int((((lat_top-row*deg_y)-lat)/deg_y)*TILE_H)))
    return row, col, x, y


def main():
    cmap = load_colormap()
    master = pd.read_csv(OUT / "analysis_master.csv")[["country_iso3", "label"]].drop_duplicates()
    wb = json.load(open(WB_JSON, encoding="utf-8"))[1]
    pts = pd.DataFrame([{"country_iso3": r["id"], "latitude": float(r["latitude"]),
                         "longitude": float(r["longitude"])} for r in wb
                        if r.get("latitude") not in (None, "") and r.get("longitude") not in (None, "")])
    countries = master.merge(pts, on="country_iso3", how="left")
    valid = [i for i, r in enumerate(countries.itertuples()) if np.isfinite(r.latitude)]
    coords = [tile_xy(r.latitude, r.longitude) for r in countries.itertuples() if np.isfinite(r.latitude)]
    dates = month_sequence()
    values = np.full((len(countries), len(dates)), np.nan)
    print("dates:", len(dates), "countries:", len(countries), flush=True)
    for di, d in enumerate(dates):
        groups = {}
        for ci, (row, col, x, y) in zip(valid, coords):
            groups.setdefault((row, col), []).append(ci)
        urls = {k: TILE_TMPL.format(date=d, zoom=ZOOM, row=k[0], col=k[1]) for k in groups}
        images = {}
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = {ex.submit(fetch_bytes, url): key for key, url in urls.items()}
            for fut in as_completed(futs):
                key = futs[fut]
                try:
                    images[key] = np.asarray(Image.open(io.BytesIO(fut.result())).convert("RGBA"))
                except Exception as e:
                    print("tile fail", d, key, e, flush=True)
        for key, idxs in groups.items():
            if key not in images: continue
            arr = images[key]
            for ci in idxs:
                row, col, x, y = tile_xy(countries.at[ci,"latitude"], countries.at[ci,"longitude"])
                rgba = arr[y, x]; rgb = tuple(int(v) for v in rgba[:3])
                if rgba[3] == 0 or rgb not in cmap: continue
                values[ci, di] = cmap[rgb]
        if di % 20 == 0 or di == len(dates)-1:
            print(d, "valid", int(np.isfinite(values[:,di]).sum()), flush=True)

    result = counties = countries.copy()
    def win_mean(y0, y1):
        cols = [i for i, d in enumerate(dates) if y0 <= int(d[:4]) <= y1]
        with np.errstate(invalid="ignore"):
            return np.nanmean(values[:, cols], axis=1)
    result["uvi_2005_2010"] = win_mean(2005, 2010)
    result["uvi_2011_2015"] = win_mean(2011, 2015)
    result["uvi_2016_2021"] = win_mean(2016, 2021)
    result["uvi_2005_2021"] = win_mean(2005, 2021)
    result["n_months"] = np.isfinite(values).sum(axis=1)
    result["uvi_windows_access_date"] = "2026-12-04"
    out = OUT / "nasa_ceres_uvi_windows.csv"
    result.to_csv(out, index=False, encoding="utf-8-sig")
    # 月度矩阵另存，便于复核
    np.save(OUT / "uvi_monthly_matrix.npy", values)
    pd.DataFrame({"date": dates}).to_csv(OUT / "uvi_monthly_dates.csv", index=False)
    print("saved", out)
    print(result[["country_iso3","uvi_2005_2010","uvi_2011_2015","uvi_2016_2021","uvi_2005_2021","n_months"]].head(8).to_string(index=False))


if __name__ == "__main__":
    main()
