#!/usr/bin/env python3
"""按关键词扫描苹果公开搜索接口，输出竞品三指标表与象限判读。

用法:
    python3 app_store_scan.py --term "倒计时" --country cn --top 10
    python3 app_store_scan.py --term "habit tracker" --country us --limit 200 --top 10 --json out.json
"""

from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API = "https://itunes.apple.com/search"


def fetch(term: str, country: str, limit: int) -> list[dict]:
    url = API + "?" + urllib.parse.urlencode(
        {"term": term, "country": country, "entity": "software", "limit": min(limit, 200)}
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)
    seen, rows = set(), []
    for item in data.get("results", []):
        tid = item.get("trackId")
        if tid in seen:
            continue
        seen.add(tid)
        rows.append(item)
    return rows


def days_since(iso: str | None) -> int | None:
    if not iso:
        return None
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        return (datetime.now(timezone.utc) - dt).days
    except ValueError:
        return None


def classify(ratings: int, avg: float | None, days: int | None) -> str:
    if ratings < 1000:
        return "需求可能太小 / 新品"
    stale = days is not None and days > 180
    low = avg is not None and avg < 4.3
    if low or stale:
        return "机会区：人数多但低分或久未更新"
    return "红海：需求真但头部锁死"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--term", required=True, help="搜索关键词")
    ap.add_argument("--country", default="cn", help="地区代码，默认 cn")
    ap.add_argument("--limit", type=int, default=200, help="最多拉取条数，上限 200")
    ap.add_argument("--top", type=int, default=10, help="表格显示前 N 名")
    ap.add_argument("--json", dest="json_out", help="可选：保存完整结构化结果")
    args = ap.parse_args()

    try:
        rows = fetch(args.term, args.country, args.limit)
    except Exception as exc:  # noqa: BLE001
        print(f"[错误] 无法访问苹果公开接口：{exc}")
        print("请检查网络，或改为人工填表；不得编造数据。")
        return 1

    if not rows:
        print(f"[结果] 关键词「{args.term}」在 {args.country} 区无返回。")
        return 0

    top = rows[: args.top]
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    print(f"# 竞品三指标扫描：{args.term}（{args.country} 区，{today}，共取 {len(rows)} 个）")
    print()
    print("| # | App | 评分人数 | 平均分 | 最近更新 | 距今天数 | 判读 |")
    print("|---|---|---:|---:|---|---:|---|")
    records = []
    for i, r in enumerate(top, 1):
        ratings = int(r.get("userRatingCount") or 0)
        avg = r.get("averageUserRating")
        updated = r.get("currentVersionReleaseDate")
        days = days_since(updated)
        verdict = classify(ratings, avg, days)
        name = str(r.get("trackName") or "").replace("|", "／")
        print(
            f"| {i} | {name} | {ratings:,} | {avg:.2f}" if isinstance(avg, (int, float))
            else f"| {i} | {name} | {ratings:,} | —",
            end="",
        )
        print(f" | {(updated or '')[:10]} | {days if days is not None else '—'} | {verdict} |")
        records.append(
            {
                "rank": i,
                "trackId": r.get("trackId"),
                "trackName": r.get("trackName"),
                "userRatingCount": ratings,
                "averageUserRating": avg,
                "currentVersionReleaseDate": updated,
                "days_since_update": days,
                "verdict": verdict,
            }
        )

    opp = sum(1 for x in records if x["verdict"].startswith("机会区"))
    red = sum(1 for x in records if x["verdict"].startswith("红海"))
    print()
    print(f"小结：前 {len(records)} 名中 机会区 {opp} 个 / 红海 {red} 个 / 需求过小 {len(records) - opp - red} 个。")
    print("口径：苹果公开搜索接口按相关性返回，不等同于精确榜单名次；评分人数是累积值，不等于活跃用户数。")
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump({"term": args.term, "country": args.country, "collected_at": today, "records": records},
                      f, ensure_ascii=False, indent=2)
        print(f"已保存：{args.json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
