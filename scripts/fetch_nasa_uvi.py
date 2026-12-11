# -*- coding: utf-8 -*-
"""从 NASA GIBS 官方公开瓦片中提取国别卫星地表 UV 指数（探索性 P8）。

数据源（官方）：
- NASA GIBS WMTS: https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/1.0.0/WMTSCapabilities.xml
- 图层：CERES_Combined_Surface_UV_Index_All_Sky_Monthly（2002-07 至 2021-07，月平均）
- 官方色标：https://gibs.earthdata.nasa.gov/colormaps/v1.3/CERES_Combined_Surface_UV_Index_All_Sky_Monthly.xml
- 国家坐标：World Bank Country API（官方）https://api.worldbank.org/v2/country?format=json&per_page=300

方法说明：GIBS 公开瓦片是按官方色标渲染的 PNG，本脚本用官方色标把像素 RGB 反查为 UV 指数区间中点；
在 World Bank 国家坐标点取样，计算 2005–2021 年四季代表月（1/4/7/10 月；2021 年仅至 7 月）的均值。
该指标是地表 UV 指数（无量纲量度），
不是原方案中的积分红斑剂量，且为国家坐标点采样而非国界面积平均，故仅作探索性 P8。
"""
from __future__ import annotations

import io
import json
import math
import re
import time
import urllib.request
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
TILE_TMPL = (
    "https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/"
    + LAYER
    + "/default/{date}/2km/{zoom}/{row}/{col}.png"
)
COLORMAP_URL = "https://gibs.earthdata.nasa.gov/colormaps/v1.3/CERES_Combined_Surface_UV_Index_All_Sky_Monthly.xml"
ZOOM = 2
MATRIX_W, MATRIX_H = 5, 3
TILE_W, TILE_H = 512, 512
START = date(2005, 1, 1)
END = date(2021, 7, 1)


def fetch_bytes(url: str, retries: int = 3) -> bytes:
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read()
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(1 + attempt)
    raise RuntimeError(f"下载失败: {url}: {last}")


def month_sequence(start: date, end: date) -> list[str]:
    """按四季代表月（1/4/7/10月）取样，兼顾季节覆盖与公开瓦片请求量。"""
    out = []
    for year in range(start.year, end.year + 1):
        for month in (1, 4, 7, 10):
            if (year, month) < (start.year, start.month):
                continue
            if (year, month) > (end.year, end.month):
                continue
            out.append(f"{year:04d}-{month:02d}-01")
    return out


def load_colormap() -> dict[tuple[int, int, int], float]:
    xml = fetch_bytes(COLORMAP_URL)
    root = ET.fromstring(xml)
    cmap = None
    for node in root.findall("ColorMap"):
        if node.attrib.get("title") in ("Surface UV Index All-Sky", "Surface UV Index"):
            cmap = node
            break
    if cmap is None:
        raise RuntimeError("未在官方色标中找到 Surface UV Index")
    mapping = {}
    for entry in cmap.find("Entries").findall("ColorMapEntry"):
        rgb = tuple(int(x) for x in entry.attrib["rgb"].split(","))
        src = entry.attrib.get("sourceValue", "")
        nums = re.findall(r"-?\d+(?:\.\d+)?", src)
        if not nums:
            continue
        lo = float(nums[0])
        hi = float(nums[1]) if len(nums) > 1 else lo
        if math.isinf(lo) or lo < 0:
            lo = 0.0
        if math.isinf(hi):
            hi = lo + 0.5
        mapping[rgb] = (lo + hi) / 2.0
    return mapping


def tile_xy(lat: float, lon: float) -> tuple[int, int, int, int]:
    lon_left, lat_top = -180.0, 90.0
    deg_x, deg_y = 360.0 / MATRIX_W, 180.0 / MATRIX_H
    col = min(MATRIX_W - 1, max(0, int((lon - lon_left) / deg_x)))
    row = min(MATRIX_H - 1, max(0, int((lat_top - lat) / deg_y)))
    x = min(TILE_W - 1, max(0, int(((lon - (lon_left + col * deg_x)) / deg_x) * TILE_W)))
    y = min(TILE_H - 1, max(0, int((((lat_top - row * deg_y) - lat) / deg_y) * TILE_H)))
    return row, col, x, y


def load_country_points() -> pd.DataFrame:
    master = pd.read_csv(OUT / "analysis_master.csv")[["country_iso3", "label"]].drop_duplicates()
    with open(WB_JSON, encoding="utf-8") as f:
        wb = json.load(f)[1]
    pts = pd.DataFrame(
        [
            {
                "country_iso3": r["id"],
                "wb_name": r["name"],
                "latitude": float(r["latitude"]),
                "longitude": float(r["longitude"]),
            }
            for r in wb
            if r.get("latitude") not in (None, "") and r.get("longitude") not in (None, "")
        ]
    )
    out = master.merge(pts, on="country_iso3", how="left")
    return out


def main() -> None:
    cmap = load_colormap()
    countries = load_country_points()
    countries["uvi_value"] = np.nan
    coords = [tile_xy(r.latitude, r.longitude) for r in countries.itertuples() if np.isfinite(r.latitude)]
    valid_idx = [i for i, r in enumerate(countries.itertuples()) if np.isfinite(r.latitude)]
    if len(valid_idx) != len(countries):
        print("缺少坐标国家：", countries.loc[~countries["latitude"].notna(), "country_iso3"].tolist())

    dates = month_sequence(START, END)
    values = np.full((len(countries), len(dates)), np.nan, dtype=float)

    for di, d in enumerate(dates):
        groups: dict[tuple[int, int], list[int]] = {}
        for ci, (row, col, x, y) in zip(valid_idx, coords):
            groups.setdefault((row, col), []).append(ci)
        urls = {k: TILE_TMPL.format(date=d, zoom=ZOOM, row=k[0], col=k[1]) for k in groups}
        images: dict[tuple[int, int], np.ndarray] = {}
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = {ex.submit(fetch_bytes, url): key for key, url in urls.items()}
            for fut in as_completed(futs):
                key = futs[fut]
                try:
                    img = Image.open(io.BytesIO(fut.result())).convert("RGBA")
                    images[key] = np.asarray(img)
                except Exception as exc:  # noqa: BLE001
                    print(f"瓦片失败 {d} {key}: {exc}")
        for key, idxs in groups.items():
            if key not in images:
                continue
            arr = images[key]
            for ci in idxs:
                row, col, x, y = tile_xy(countries.at[ci, "latitude"], countries.at[ci, "longitude"])
                rgba = arr[y, x]
                rgb = tuple(int(v) for v in rgba[:3])
                if rgba[3] == 0 or rgb not in cmap:
                    continue
                values[ci, di] = cmap[rgb]
        if di % 24 == 0 or di == len(dates) - 1:
            ok = np.isfinite(values[:, di]).sum()
            print(f"{d}: 有效国家 {ok}/{len(countries)}", flush=True)

    result = countries.copy()
    result["n_months"] = np.isfinite(values).sum(axis=1)
    result["uvi_mean_2005_2021"] = np.nanmean(values, axis=1)
    result["uvi_sd_2005_2021"] = np.nanstd(values, axis=1)
    result["uvi_source"] = TILE_TMPL
    result["uvi_colormap"] = COLORMAP_URL
    result["uvi_access_date"] = "2026-12-03"
    result.to_csv(OUT / "nasa_ceres_uvi_country.csv", index=False, encoding="utf-8-sig")

    print("\n卫星 UV 指数提取完成：nasa_ceres_uvi_country.csv")
    print(result[["country_iso3", "label", "latitude", "longitude", "n_months", "uvi_mean_2005_2021"]].head(10).to_string(index=False))
    print("\n有效国家数：", int((result["n_months"] > 0).sum()), "/", len(result))


if __name__ == "__main__":
    main()
