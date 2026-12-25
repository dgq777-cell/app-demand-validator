# app-demand-validator

> 上架前需求验证与 ASO 前置 Skill — 在写第一行代码之前，先确认「有人搜、有人要、有人付钱」。

A reusable Agent Skill for validating app ideas before writing code: complaint-pool mining → App Store three-metric scan → negative-review clustering → willingness-to-pay interview → ASO-first keyword planning.

## 为什么需要它

AI 把 App 开发成本压到很低之后，最常见的失败不再是「做不出来」，而是「做出来了没人用」。这个技能把一次公开方法论蒸馏成 **1 个入口 + 6 张能力卡 + 2 个可执行脚本**，让需求验证有证据、有判停条件、可复现。

## 六项原子能力

| 能力卡 | 一句话规则 |
|---|---|
| [动手前三问门槛](references/capabilities/three-question-gate.md) | 「用户真需要吗 / 现有解法不够好吗 / 有人付钱吗」，三问无证据不开工 |
| [抱怨池找需求](references/capabilities/complaint-pool-mining.md) | 「有没有一个 App 可以」先看联想词、翻评论区、逛 Reddit 许愿板块 |
| [应用商店三指标扫描](references/capabilities/store-three-metric-scan.md) | 评分人数看需求，平均分 + 更新时间看供给，分出红海与隐藏机会 |
| [竞品差评聚类](references/capabilities/review-mining.md) | 拉头部竞品最近最多 500 条评论聚类，区分产品痛点与变现取舍 |
| [付费意愿访谈](references/capabilities/willingness-to-pay-check.md) | 先问现有解决方式与已发生付费行为，再问收费意愿 |
| [ASO 前置](references/capabilities/aso-first.md) | 用同一份搜索词证据决定做什么、叫什么、主打哪个词 |

## 安装

### WorkBuddy

把整个目录复制到用户技能目录，重启或刷新会话即可：

```bash
git clone https://github.com/dgq777-cell/app-demand-validator.git
cp -R app-demand-validator ~/.workbuddy/skills/app-demand-validator
```

也可以从本仓库 Releases 页下载 ZIP 发布包，解压到 `~/.workbuddy/skills/`。

### 其他兼容 `SKILL.md` 的 Agent

本技能遵循通用的 `SKILL.md` + `references/` + `scripts/` 结构，入口文件为 [`SKILL.md`](SKILL.md)，按需加载能力卡即可，不依赖特定运行时。

## 使用方式

装好后直接用自然语言触发：

- 「我想做个 XX App，值不值得做？」
- 「帮我查一下『倒计时』关键词的竞品三指标，是不是红海？」
- 「这个 App 的差评里最集中的不满是什么，有没有差异化切口？」
- 「上架前怎么起名字、布关键词？」

技能会先读 `SKILL.md` 的路由表，按意图加载 1 张能力卡（跨域最多 2 张），再按卡内步骤执行。

## 配套脚本（零依赖，仅用 Python 3 标准库）

两个脚本走苹果免注册的公开接口，不需要 API Key。

```bash
# 1) 按关键词扫描竞品三指标与象限判读
python3 scripts/app_store_scan.py --term "倒计时" --country cn --top 10
python3 scripts/app_store_scan.py --term "habit tracker" --country us --limit 200 --top 10 --json out.json

# 2) 按 trackId 抓取公开 RSS 评论（1–10 页，约 500 条），统计评分分布与差评主题
python3 scripts/review_miner.py --id 1181028777 --country cn --pages 10
python3 scripts/review_miner.py --id 1181028777 --json reviews.json
```

实测示例：

- `--term "倒计时" --country cn` 取回 185 个 App，第一名「倒数日 · Days Matter」277.7 万评分、4.83 分、3 天前更新 → 判为红海。
- `--id 1181028777 --country cn --pages 2` 抓取 99 条评论，1–2 星差评 17.2%，「广告/误触」9 次、「收费/订阅」4 次。

## 边界与判停

- 三问任一问无证据时，停止开发计划，先补齐对应调研。
- 关键词落入「人数多、分数高、持续更新」红海且无细分切口时，明确建议换词或放弃。
- 目标用户无任何已发生的付费行为且只口头表态时，判付费验证未通过。
- 苹果公开接口不可用时如实说明并改为人工填表，**不得编造竞品数据**。

方法论本身的局限见 [`references/overview.md`](references/overview.md) 的「批判」章节与 [`docs/distillation-notes.md`](docs/distillation-notes.md)。

## 来源与许可

- 方法论来源：公开短视频《做 App 之前怎么提前找到有人搜、有人要的需求，而且怎么在做 App 之前就开始构思自己的 ASO》（《日子盒》App 作者，2026-11）。本仓库是**方法论蒸馏与独立重述**，不包含原视频逐字稿或视听素材，原方法著作权归原作者所有。
- 蒸馏工具：仓颉 Skill RIA-TV++ 流水线（`cangjie-tools v2.5.0`，single 变体，6 个能力单元）。
- 仓库代码与文档采用 [MIT License](LICENSE)；脚本仅调用苹果公开接口，使用者应自行遵守相关平台服务条款与频率限制。
- 本技能提供决策辅助，不构成商业成功保证。「有人搜」不等于「能留住、能变现」。
