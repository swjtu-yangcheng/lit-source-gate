#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Offline journal quality gate.

Check a candidate journal (title / ISSN / DOI / publisher) against the
structured blacklist in data/journal-gate.json before it enters a literature
search or a reference list.

Usage:
    python vet_journal.py --title "Chemosphere" --issn "0045-6535"
    python vet_journal.py --batch candidates.json [--json]
    python vet_journal.py --doi "10.3390/..." --publisher "MDPI"

Exit code: 0 = no BLOCK verdict; 1 = at least one BLOCK verdict.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "journal-gate.json"
STALE_DAYS = 90

ISSN_RE = re.compile(r"\b\d{4}-\d{3}[\dXx]\b")
DOI_PREFIX_RE = re.compile(r"^\s*10\.\d{4,9}/")


def norm_title(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "").lower()
    s = s.replace("&", " and ")
    s = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_issn(s: str) -> str:
    s = (s or "").strip().upper().replace("ISSN", "").replace(" ", "")
    if "-" not in s and len(s) == 8:
        s = s[:4] + "-" + s[4:]
    return s


def norm_pub(s: str) -> str:
    return norm_title(s or "")


def load_data(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def freshness_notice(data: dict, today: dt.date) -> str | None:
    try:
        verified = dt.date.fromisoformat(data.get("last_verified", ""))
    except ValueError:
        return "⚠️ 清单缺少有效 last_verified，视为未核验，请先联网复核。"
    age = (today - verified).days
    if age > STALE_DAYS:
        return (f"⚠️ 实时更新提示：清单距上次核验已 {age} 天（>{STALE_DAYS} 天），"
                "必须先联网复核 Clarivate MJL / Retraction Watch / 新锐 Under Review / 高校负面清单后，再使用检索结果。")
    window = today.year - data.get("rolling_window_years", 5)
    if today.year > int((data.get("baseline_date") or "2026-12-22")[:4]):
        return (f"⏰ 滚动窗口提示：当前 5 年窗口为 {window}–{today.year}，"
                "新年度风险条目请联网补查；一级全社封禁与大规模撤稿恢复刊永久不放行。")
    return None


def build_index(data: dict):
    by_issn: dict[str, list[dict]] = {}
    by_title: dict[str, list[dict]] = {}
    for j in data.get("journals", []):
        for issn in j.get("issn", []):
            by_issn.setdefault(norm_issn(issn), []).append(j)
        by_title.setdefault(norm_title(j["title"]), []).append(j)
        # common short alias / parenthetical alias
        for alias in re.findall(r"\*([^*]+)\*", j["title"]):
            by_title.setdefault(norm_title(alias), []).append(j)
    by_title.setdefault("stoten", []).append(
        {"title": "Science of the Total Environment", "tier": 2,
         "status": "delisted", "decision": "BLOCK", "date": "2025.11",
         "reason": "STOTEN 缩写命中：2024.10 On Hold → 2025.11 剔除"}
    )
    return by_issn, by_title


def vet_one(item: dict, data: dict, by_issn: dict, by_title: dict) -> dict:
    title = item.get("title") or ""
    issn = item.get("issn") or ""
    doi = item.get("doi") or ""
    publisher = item.get("publisher") or ""
    nt = norm_title(title)
    ni = norm_issn(issn) if issn else ""
    npub = norm_pub(publisher)
    hits: list[dict] = []

    # 0) False-positive guard for "Frontiers" in non-Frontiers-Media titles
    guard = [g for g in data.get("false_positive_guard", []) if norm_title(g["title"]) == nt]
    guarded = bool(guard)

    # 1) Tier-1 whole-publisher ban
    for p in data.get("publishers_banned", []):
        aliases = [p["name"]] + p.get("aliases", [])
        if npub and any(norm_pub(a) in npub or npub == norm_pub(a) for a in aliases):
            hits.append({"kind": "publisher_ban", "tier": p["tier"],
                         "rule": p["name"], "note": p.get("note", "")})
        elif not guarded and "frontiers" in nt and p["name"] == "Frontiers Media":
            # Only an unverified hint: DOI prefix or bare keyword never convicts
            if any(doi.lower().startswith(pref) for pref in p.get("doi_prefixes", [])):
                hits.append({"kind": "doi_hint", "tier": 1, "rule": "Frontiers Media",
                             "note": "DOI 前缀线索，须核实出版商（防误杀）"})

    # 2) Exact ISSN match
    if ni and ni in by_issn:
        for j in by_issn[ni]:
            hits.append({"kind": "issn", "tier": j["tier"], "rule": j["title"],
                         "status": j["status"], "date": j.get("date", ""),
                         "reason": j.get("reason", "")})

    # 3) Exact normalized title match
    if nt and nt in by_title:
        for j in by_title[nt]:
            if not any(h.get("rule") == j["title"] for h in hits):
                hits.append({"kind": "title", "tier": j["tier"], "rule": j["title"],
                             "status": j["status"], "date": j.get("date", ""),
                             "reason": j.get("reason", "")})

    # 4) DOI prefix hint (never conclusive on its own)
    doi_hints = []
    for pref, note in data.get("doi_prefix_hints", {}).items():
        if doi.lower().startswith(pref):
            doi_hints.append(f"{pref}: {note}")

    # 5) High-risk publisher watch
    high_risk = []
    for p in data.get("high_risk_publishers", []):
        names = [p["name"]] + p.get("aliases", [])
        if npub and any(norm_pub(n) in npub or npub == norm_pub(n) for n in names):
            high_risk.append(p["name"])

    decision_by_title = {j["title"]: j.get("decision", "BLOCK") for j in data["journals"]}
    block_hits, review_hits, allow_hits = [], [], []
    for h in hits:
        if h["kind"] == "doi_hint":
            continue
        d = decision_by_title.get(h["rule"], "BLOCK")
        if d == "BLOCK":
            block_hits.append(h)
        elif d == "ALLOW_WITH_NOTE":
            allow_hits.append(h)
        elif d == "REVIEW":
            review_hits.append(h)

    if guard and not any(h["kind"] == "issn" for h in hits):
        verdict = "PASS"
        reason = "误杀防护命中：非 Frontiers Media 刊物，仅凭刊名关键词不予封禁"
    elif block_hits:
        verdict = "BLOCK"
        reason = "；".join(
            f"[{h['kind']}/T{h['tier']}] {h['rule']} "
            + (h.get("reason", "") or h.get("date", ""))
            for h in block_hits
        )
    elif review_hits:
        verdict = "REVIEW"
        reason = "；".join(f"[{h['kind']}/T{h['tier']}] {h['rule']} {h.get('reason','')}".strip()
                          for h in review_hits)
    elif allow_hits:
        verdict = "ALLOW_WITH_NOTE"
        reason = "；".join(f"[{h['kind']}/T{h['tier']}] {h['rule']} {h.get('reason','')}".strip()
                          for h in allow_hits)
    elif doi_hints or high_risk:
        verdict = "REVIEW"
        reason = "；".join(doi_hints + [f"高危出版商待逐刊核验：{n}" for n in high_risk])
    else:
        verdict = "PASS"
        reason = "未命中内置清单；仍须满足正向门槛并联网核实出版商/DOI/最新状态，不得把查不到写成已通过核验"

    return {
        "input": item,
        "verdict": verdict,
        "reason": reason,
        "hits": hits,
        "doi_hints": doi_hints,
        "high_risk_publishers": high_risk,
        "false_positive_guard": guard[0]["note"] if guard else None,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Journal quality gate (offline).")
    ap.add_argument("--title", default="")
    ap.add_argument("--issn", default="")
    ap.add_argument("--doi", default="")
    ap.add_argument("--publisher", default="")
    ap.add_argument("--batch", help="JSON array of candidate dicts")
    ap.add_argument("--data", default=str(DATA))
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--no-notice", action="store_true")
    args = ap.parse_args()

    data = load_data(Path(args.data))
    by_issn, by_title = build_index(data)

    if args.batch:
        items = json.loads(Path(args.batch).read_text(encoding="utf-8"))
        if isinstance(items, dict):
            items = items.get("candidates", [])
    elif args.title or args.issn or args.doi or args.publisher:
        items = [{"title": args.title, "issn": args.issn, "doi": args.doi, "publisher": args.publisher}]
    else:
        ap.error("provide --title/--issn/--doi/--publisher or --batch")

    results = [vet_one(it, data, by_issn, by_title) for it in items]
    notice = None if args.no_notice else freshness_notice(data, dt.date.today())
    blocked = sum(1 for r in results if r["verdict"] == "BLOCK")
    review = sum(1 for r in results if r["verdict"] == "REVIEW")

    if args.json:
        print(json.dumps({"results": results, "notice": notice,
                          "summary": {"total": len(results), "blocked": blocked, "review": review}},
                         ensure_ascii=False, indent=2))
    else:
        for r in results:
            label = r["input"].get("title") or r["input"].get("issn") or r["input"].get("doi") or "?"
            print(f"[{r['verdict']}] {label}\n    {r['reason']}")
        print(f"\n汇总：{len(results)} 条候选 | BLOCK {blocked} | REVIEW {review} | "
              f"PASS/附条件 {len(results) - blocked - review}")
        if notice:
            print(notice)
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
