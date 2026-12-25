---
name: app-demand-validator
description: |
  在动手开发 App、小程序或 AI 应用之前，通过「抱怨池找需求 → 应用商店三指标竞品扫描 → 竞品差评聚类 → 付费意愿访谈 → ASO 关键词前置」五步法验证需求真伪与切入机会，并输出结构化决策报告。适用于用户提出想做某个应用、询问某个点子有没有人需要/值不值得做/能不能挤进赛道、如何做上架前调研与 ASO、或需要分析竞品评分与差评等场景；不适用于已有明确验证数据后的编码实现、上架后投放买量，或纯信息查询。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.app-demand-validator
  cangjie.capability-count: 6
  cangjie.entrypoint-count: 1
---
# 做 App 之前怎么提前找到有人搜、有人要的需求（含 ASO 前置） — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 已有明确需求证据、只要求写代码或实现功能
- 上架后的投放买量、ASA 竞价、刷评与违规关键词优化
- App 变现模式与定价体系的完整设计（视频仅作预告，未展开）
- 合规审批、隐私政策、版号与支付通道等法务/工程细节

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 不是你觉得，是用户觉得：先拿搜索联想词、评论与付费行为作证据，再决定要不要做。
2. 三指标判赛道：评分人数看需求体量，平均分与最近更新时间看供给质量，三者组合区分红海与隐藏机会。
3. 差评定切口：把头部竞品最近最多 500 条评论聚类，区分「可产品化解决的痛点」与「变现模式取舍」。
4. 付费看行为：先问目标用户现在怎么解决、有没有花钱，再问收费意愿；用户提供证据，不替你做决定。
5. ASO 前置：把找需求时收集的搜索词直接用于命名、副标题与关键词布局，让选品自带获客路径。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 评估某个 App 或小程序点子值不值得做；判断要不要开工；多个候选需求如何取舍 | references/capabilities/three-question-gate.md | references/capabilities/complaint-pool-mining.md、references/capabilities/store-three-metric-scan.md、references/capabilities/willingness-to-pay-check.md |
| 不知道做什么 App 找需求；找用户真实搜索词与抱怨；收集 ASO 原始关键词 | references/capabilities/complaint-pool-mining.md | references/capabilities/store-three-metric-scan.md、references/capabilities/aso-first.md |
| 查竞品评分人数平均分与更新时间；判断赛道是否红海；批量拉取某关键词下 App 数据 | references/capabilities/store-three-metric-scan.md | references/capabilities/review-mining.md、references/capabilities/aso-first.md、references/capabilities/complaint-pool-mining.md |
| 分析竞品差评找差异化；聚类应用商店评论；用户最不满什么 | references/capabilities/review-mining.md | references/capabilities/store-three-metric-scan.md、references/capabilities/willingness-to-pay-check.md |
| 验证是否有人愿意付钱；定价前做用户访谈；判断要不要做付费产品 | references/capabilities/willingness-to-pay-check.md | references/capabilities/three-question-gate.md、references/capabilities/review-mining.md |
| 上架前构思 ASO 与关键词；用搜索热度与竞争壁垒排需求优先级；App 名称与副标题怎么起 | references/capabilities/aso-first.md | references/capabilities/complaint-pool-mining.md、references/capabilities/store-three-metric-scan.md |

**非能力类查询**：
- 书名/作者/章节/整书概览 → references/overview.md
- 术语解释 → references/glossary.md
- 决策规则速查（不需要原文依据时） → references/cheatsheet.md
- 完整意图与关键词索引（本表未覆盖的意图先查这里） → references/capability-index.md

## 加载规则

- 每次任务先读本文件，再按路由表加载 **1** 张能力卡；任务明确跨域时最多加载 2 张。
- 概览/书名类问题不加载能力卡，用「核心原则」与 overview.md 回答。
- 路由表与 capability-index.md 都无法命中的意图，明确告知超出本书范围，不要硬套。

## 边界与判停

- 三问任一问无证据时，停止开发计划，先补齐对应调研
- 关键词落入「人数多、分数高、持续更新」红海且无细分切口时，明确建议换词或放弃
- 目标用户无任何已发生的付费行为且只口头表态时，判付费验证未通过
- 苹果公开接口不可用时如实说明并改为人工填表，不得编造竞品数据
