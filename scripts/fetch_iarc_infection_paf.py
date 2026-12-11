# -*- coding: utf-8 -*-
"""从 IARC GCO 官方“Cancers Attributable to Infections”工具前端数据包中提取官方国别 PAF。

数据源（官方）：
- https://gco.iarc.who.int/causes/infections/home
- https://gco.iarc.who.int/causes/infections/assets/countryData-BNhyCFTH.js
- https://gco.iarc.who.int/causes/infections/assets/chartEngine-YBlq95CU.js
- 论文：Rumgay H et al. Lancet Oncol 2026;27(10):1237-1248. PMID 42805198; PMCID PMC13619544.
说明：前端数据包中的 JSON 为官方工具用于绘图的同一份数据，包含国家 UN M49 代码、性别、病原体、PAF(%)、归因病例数与归因 ASR。
"""
import json
import re
import urllib.request
from pathlib import Path

import pandas as pd

OUT = Path(r"C:\Users\63509\WorkBuddy\2026-12-01-23-29-51")
BASE = "https://gco.iarc.who.int/causes/infections/assets/"
DATA_JS = BASE + "countryData-BNhyCFTH.js"
ENGINE_JS = BASE + "chartEngine-YBlq95CU.js"
META_CSV = OUT / "gco2024_popmeta.csv"


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def main() -> None:
    data_js = fetch_text(DATA_JS)
    engine_js = fetch_text(ENGINE_JS)

    m = re.search(r"JSON\.parse\(`(.*?)`\)", data_js, flags=re.S)
    if not m:
        raise RuntimeError("未在官方数据包中找到 JSON.parse 数据块")
    records = json.loads(m.group(1))

    # 从官方 chartEngine 中提取病原体 id -> label（避免手工编造映射）
    agents = {}
    agent_re = re.compile(
        r"\{id:(\d+),label:`([^`]+)`,short:`[^`]+`,color:(?:null|`[^`]*`),main:!?[01]\}"
    )
    for aid, label in agent_re.findall(engine_js):
        agents[int(aid)] = label
    print("agents:", agents)
    expected = {
        1: "Epstein-Barr virus",
        4: "Kaposi sarcoma-associated herpesvirus",
        8: "Human papillomavirus",
    }
    missing = set(expected) - set(agents)
    if missing:
        raise RuntimeError(f"官方病原体映射缺少 id: {missing}")

    df = pd.DataFrame(records)
    print("columns:", df.columns.tolist())
    df = df[df["sex"] == 0].copy()  # both sexes，与 GCO 发病 ASIR 口径一致
    df = df.rename(columns={"code": "country_code"})
    df["agent_label"] = df["agent"].map(agents)

    meta = pd.read_csv(META_CSV)
    meta = meta[["country", "country_iso3", "label"]].rename(
        columns={"country": "country_code", "label": "country_label"}
    )

    subsets = []
    name_map = {
        "Epstein-Barr virus": "paf_ebv",
        "Kaposi sarcoma-associated herpesvirus": "paf_hhv8",
        "Human papillomavirus": "paf_hpv",
    }
    asr_map = {
        "Epstein-Barr virus": "asr_ebv_attr",
        "Kaposi sarcoma-associated herpesvirus": "asr_hhv8_attr",
        "Human papillomavirus": "asr_hpv_attr",
    }
    for label, col in name_map.items():
        s = df[df["agent_label"] == label][["country_code", "paf", "asr"]].copy()
        s = s.rename(columns={"paf": col, "asr": asr_map[label]})
        subsets.append(s)

    out = meta
    for s in subsets:
        out = out.merge(s, on="country_code", how="left")

    out["paf_source"] = DATA_JS
    out["paf_access_date"] = "2026-12-03"
    out.to_csv(OUT / "iarc_infections_paf_country.csv", index=False, encoding="utf-8-sig")

    print("官方感染归因工具国别 PAF 已保存：iarc_infections_paf_country.csv")
    print(out[["country_iso3", "country_label", "paf_hhv8", "paf_ebv", "paf_hpv"]].head(10).to_string(index=False))
    print("\n覆盖率：")
    for c in ["paf_hhv8", "paf_ebv", "paf_hpv"]:
        print(c, int(out[c].notna().sum()), "/", len(out))


if __name__ == "__main__":
    main()
