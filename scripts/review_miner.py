#!/usr/bin/env python3
"""抓取苹果公开 RSS 评论（最多 10 页约 500 条），统计评分分布与差评主题。

用法:
    python3 review_miner.py --id 1181028777 --country cn --pages 10
    python3 review_miner.py --id 1181028777 --json reviews.json
"""

from __future__ import annotations

import argparse
import json
import re
import urllib.error
import urllib.request
from collections import Counter

TOPICS = {
    "广告/误触": ["广告", "开屏", "摇一摇", "弹窗", "跳转", "推送", "推荐"],
    "收费/订阅": ["会员", "收费", "订阅", "扣费", "付费", "买断", "太贵", "自动续费"],
    "崩溃/卡顿": ["闪退", "崩溃", "卡顿", "打不开", "卡死", "加载", "慢"],
    "更新后变差": ["以前好用", "更新后", "越更新", "后来", "改版", "老版本"],
    "功能缺失/建议": ["希望", "建议", "能不能加", "没有", "缺少", "不支持"],
    "隐私/登录/同步": ["隐私", "权限", "登录", "同步", "账号", "数据丢失"],
}


def fetch_page(track_id: str, country: str, page: int) -> list[dict]:
    url = f"https://itunes.apple.com/{country}/rss/customerreviews/page={page}/id={track_id}/sortBy=mostRecent/json"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)
    entries = data.get("feed", {}).get("entry", [])
    if isinstance(entries, dict):
        entries = [entries]
    out = []
    for e in entries:
        rating = e.get("im:rating", {}).get("label")
        if rating is None:
            continue  # 跳过 App 元数据条目
        out.append(
            {
                "id": e.get("id", {}).get("label"),
                "rating": int(rating),
                "title": e.get("title", {}).get("label", ""),
                "content": e.get("content", {}).get("label", ""),
                "author": e.get("author", {}).get("name", {}).get("label", ""),
                "updated": e.get("updated", {}).get("label", ""),
            }
        )
    return out


def bucket(text: str) -> list[str]:
    return [name for name, kws in TOPICS.items() if any(k in text for k in kws)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--id", required=True, help="App 的 trackId（可用 app_store_scan.py --json 获取）")
    ap.add_argument("--country", default="cn", help="地区代码，默认 cn")
    ap.add_argument("--pages", type=int, default=10, help="抓取页数，1–10，默认 10")
    ap.add_argument("--json", dest="json_out", help="可选：保存评论明细")
    args = ap.parse_args()

    reviews, seen = [], set()
    errors = 0
    for page in range(1, max(1, min(args.pages, 10)) + 1):
        try:
            batch = fetch_page(args.id, args.country, page)
        except (urllib.error.HTTPError, urllib.error.URLError, Exception) as exc:  # noqa: BLE001
            errors += 1
            if page == 1:
                print(f"[错误] 无法访问评论 RSS：{exc}")
                print("请检查 trackId 与网络，或由用户提供评论原文；不得编造评论。")
                return 1
            break
        if not batch:
            break
        for r in batch:
            key = r["id"] or (r["author"], r["updated"], r["title"])
            if key in seen:
                continue
            seen.add(key)
            reviews.append(r)

    if not reviews:
        print("[结果] 未获取到评论。")
        return 0

    dist = Counter(r["rating"] for r in reviews)
    low = [r for r in reviews if r["rating"] <= 2]
    topic_hits = Counter()
    for r in low:
        for t in bucket(r["title"] + " " + r["content"]):
            topic_hits[t] += 1

    print(f"# 竞品评论差评聚类：trackId={args.id}（{args.country} 区）")
    print()
    print(f"共 {len(reviews)} 条评论（{args.pages} 页上限内，抓取中断 {errors} 次）")
    print("评分分布：" + " / ".join(f"{s}星 {dist.get(s, 0)}" for s in range(1, 6)))
    print(f"1–2 星差评：{len(low)} 条（{len(low) / len(reviews):.1%}）")
    print()
    print("## 差评主题（1–2 星内命中次数，可多选）")
    for name, cnt in topic_hits.most_common():
        print(f"- {name}: {cnt}")
    print()
    print("## 代表性差评（最多 12 条）")
    for r in low[:12]:
        text = re.sub(r"\s+", " ", (r["title"] + "：" + r["content"])).strip()
        print(f"- [{r['rating']}星] {text[:180]}")
    print()
    print("判读提醒：区分「可产品化解决的痛点」与「变现模式取舍」，不要把高频差评直接等同于单一功能需求。")
    print("口径：RSS 偏向近期评论，最多约 500 条，长尾历史差评可能缺失。")
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump({"trackId": args.id, "country": args.country, "reviews": reviews}, f, ensure_ascii=False, indent=2)
        print(f"已保存：{args.json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
