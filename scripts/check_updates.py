#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Live update reminder for the journal quality gate.

Never claims "verified up to date" merely because a page failed to load.
Offline mode (default / --remind): freshness, rolling 5-year window, focus list.
Online mode (--online): probes authoritative sources with short timeouts and
reports reachability + keywords requiring human review, not a clean bill.

Usage:
    python check_updates.py --remind
    python check_updates.py --online --write
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "journal-gate.json"
STATUS = ROOT / "data" / "update_status.json"
STALE_DAYS = 90
ONLINE_TIMEOUT = 8

KEYWORDS = ["On Hold", "de-listed", "delisted", "预警", "撤稿", "Under Review", "黑名单"]


def probe(url: str, timeout: int = ONLINE_TIMEOUT) -> dict:
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (lit-source-gate update check)",
        "Accept": "text/html,application/json,*/*",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(400_000).decode("utf-8", errors="ignore")
            hits = [k for k in KEYWORDS if k.lower() in raw.lower()]
            return {"url": url, "status": "reachable", "http_code": resp.status,
                    "keywords_seen": hits, "verdict": "需人工复核命中关键词" if hits else "可达（未做内容判定）"}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": "http_error", "http_code": e.code,
                "verdict": "未核验：页面返回 HTTP 错误"}
    except Exception as e:
        return {"url": url, "status": "unreachable", "error": type(e).__name__,
                "verdict": "未核验：网络不可达/超时，不得写为已通过核验"}


def main() -> int:
    ap = argparse.ArgumentParser(description="Journal gate live update reminder.")
    ap.add_argument("--remind", action="store_true", help="short offline reminder (default)")
    ap.add_argument("--online", action="store_true", help="probe authoritative sources")
    ap.add_argument("--write", action="store_true", help="write data/update_status.json")
    args = ap.parse_args()

    data = json.loads(DATA.read_text(encoding="utf-8"))
    today = dt.date.today()
    verified = dt.date.fromisoformat(data["last_verified"])
    age = (today - verified).days
    baseline_year = int(data["baseline_date"][:4])
    window_start = today.year - data.get("rolling_window_years", 5)

    lines = [
        f"【lit-source-gate 实时更新提示】今天 {today.isoformat()}｜清单基准 {data['baseline_date']}｜上次核验 {data['last_verified']}",
        f"内置清单：全社封禁 {len(data['publishers_banned'])} 家｜逐刊 {len(data['journals'])} 条（BLOCK "
        f"{sum(1 for j in data['journals'] if j.get('decision') == 'BLOCK')} / 特殊状态 "
        f"{sum(1 for j in data['journals'] if j.get('decision') != 'BLOCK')}）｜高危出版商 {len(data['high_risk_publishers'])} 家",
        f"滚动 5 年窗口：{window_start}–{today.year}（Editorial De-listing / On Hold / 中科院预警 / 新锐 Under Review / 高校负面清单）",
    ]
    if age > STALE_DAYS:
        lines.append(f"⚠️ 清单已过期 {age} 天（阈值 {STALE_DAYS} 天）：必须先联网复核 Clarivate MJL、Retraction Watch、新锐 Under Review 及国内高校公告，再采用检索结果。")
    else:
        lines.append(f"✅ 清单新鲜度：距上次核验 {age} 天（≤{STALE_DAYS} 天）；候选刊仍须逐条联网核实 DOI/出版商/最新状态。")
    if today.year > baseline_year:
        lines.append("⏰ 已进入新公历年：滚动窗口已平移，须补查新增剔除/预警条目；一级全社封禁与大规模撤稿恢复刊（如 Heliyon）永久不放行。")
    lines.append("🔎 土木工程重点核查：西南交通大学、同济大学、清华大学、哈尔滨工业大学等公开负面清单与新锐 Under Review 动态。")

    report = {"checked_at": today.isoformat(), "last_verified": data["last_verified"],
              "age_days": age, "stale": age > STALE_DAYS, "rolling_window": [window_start, today.year],
              "reminders": lines, "online_probes": []}

    if args.online:
        lines.append("— 联网探测（仅判可达性与关键词，不等同于清单已更新）—")
        for src in data.get("update_sources", []):
            res = probe(src["url"])
            res["name"] = src["name"]
            res["what"] = src.get("what", "")
            report["online_probes"].append(res)
            lines.append(f"  {res['name']}: {res['status']} {res['verdict']}")
        lines.append("⚠️ 任何 unreachable / http_error / 未加载名单均按“未核验”处理；新增风险先列“待核”并回报本人确认后再改表。")

    print("\n".join(lines))
    if args.write:
        STATUS.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[written] {STATUS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
