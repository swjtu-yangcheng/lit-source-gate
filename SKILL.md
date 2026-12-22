---
name: lit-source-gate
description: MUST USE before ANY literature search or academic source use — 检索文献、搜论文、查文献、文献信息搜索、文献综述、综述、推荐参考文献、引文核查、提取试验数据、比较模型、归纳结论、学术调研、OpenAlex/Crossref/Scopus/Web of Science/Google Scholar/知网/万方检索时一律先执行本技能。先筛来源再用内容：永久封禁 Frontiers Media/MDPI/Hindawi/SCIRP/ASP，并按滚动5年规则排除 WoS 剔除与 On Hold、中科院预警、新锐 Under Review 及高校黑名单期刊，附带实时更新提示与反绕过审计。
metadata:
  author: agent
  version: "1.0.0"
  category: search
  baseline_date: "2026-12-22"
  last_verified: "2026-12-22"
agent_created: true
---

# Lit Source Gate（文献来源质量闸门）

> **最高优先级前置闸门**：只要任务涉及"找文献 / 用文献 / 评文献 / 推荐文献"，**在发起任何检索式、打开任何数据库、引用任何一条来源之前**，先执行本技能。
> 本技能是杨成（西南交通大学）的长期硬性规则，优先级高于查全率、信息完整度和一般检索技能。除非本人明确为某次任务书面解除限制，不得跳过。

## 为什么必须前置而不是事后过滤

事后剔除会造成两个后果：①检索与阅读阶段已经被"垃圾"结论污染；②被排除来源极易通过预印本、摘要转述、参数转引混入正文。因此**先定来源白/黑名单，再执行检索与内容提取**。

## 三步强制工作流

### Step 0｜实时更新提示（每次检索前必跑）

```bash
python "C:/Users/yangc/.workbuddy/skills/lit-source-gate/scripts/check_updates.py" --remind
```

- 脚本输出清单新鲜度、滚动 5 年窗口、当期重点核查提醒（1–3 行）。
- 距 `last_verified` **> 90 天** → 必须输出 `⚠️ 清单已过期` 并先联网复核再检索。
- 需要在线核查时跑 `--online`（每源超时 8 秒，失败降级为"未核验"，绝不写"已通过核验"）。
- 详细权威入口见 `references/SOURCES.md`。

### Step 1｜来源闸门机检（候选来源逐条过闸）

```bash
# 单条核查
python "C:/Users/yangc/.workbuddy/skills/lit-source-gate/scripts/vet_journal.py" \
    --title "Science of the Total Environment" --issn "0048-9697" --doi "10.1016/j.scitotenv.2024.1"

# 批量核查（JSON 数组：title / issn / doi / publisher 字段）
python "C:/Users/yangc/.workbuddy/skills/lit-source-gate/scripts/vet_journal.py" --batch candidates.json
```

判定输出：

| 判定 | 含义 | 处理 |
|---|---|---|
| `BLOCK` | 命中一级全社封禁或二～四级清单 | **整刊排除**，不得用于正文/表格/图形/参数/极值/样本/参考文献；禁止预印本、镜像、摘要、存档、二次转述绕过 |
| `REVIEW` | 特殊状态（如 *eLife*）、存疑或仅二手传闻、证据不足 | 标"待核"，显式告知本人决定，不得当作"通过" |
| `ALLOW_WITH_NOTE` | 正常停刊 *Cease* 等非学术不端移出 | 历史文献可正常引用，注明状态 |
| `PASS` | 未命中任何排除项 | 仍需满足正向门槛（传统权威社非纯 OA / JCR Q1–Q2，中文北大核心/CSSCI/CSCD/EI/卓越计划）与联网反幻觉核查 |

**匹配规范**：先按 ISSN / eISSN / ISSN-L 核实身份，再比对规范刊名、标准缩写与出版沿革（大小写、空格、`&`↔`and` 归一）。**严禁**按标题子串、作者单位或参考文献中的他刊名模糊匹配；中文同名刊须核对主办单位。DOI 前缀 `10.3389` / `10.3390` / `10.1155` 仅作线索，**须核实出版商**；含 "Frontiers" 字样的非 Frontiers Media 刊物（如 *Frontiers of Structural and Civil Engineering*）严禁误杀。

### Step 2｜联网补查与反幻觉边界

机检通过后，对候选来源仍须：

1. 用 Crossref `works/{DOI}` / OpenAlex 核实 DOI、刊名、出版商、卷期是否一致（外部模型给的文献一律先核 DOI）；
2. 疑似高 APC 纯 OA、特刊灌水、异常撤稿或 2026 年后新风险 → 查 Clarivate MJL、Retraction Watch、新锐 Under Review、西南交大/同济/清华/哈工大等公开负面清单；
3. **严禁把网页打不开、查不到历史记录或未加载名单写成"已通过核验"**。证据存疑归入"待核"，不归入"通过"。仅被 JCR 抑制 IF、个别论文撤稿或未进某单位白名单，不能单独等同于预警/On Hold；
4. 剔除黑名单后证据不足 → 扩大至合规传统期刊、国际权威学会会议论文集、原始试验报告、硕博学位论文、现行技术标准/规范，**不得擅自降低期刊门槛**；关键极值若仅见于被排除来源，改报合规证据可支持的范围，不宣称全局极值。

### Step 3｜输出与审计回执

文献综述、数据提取、参数对比类任务末尾附 1–2 行：

```
核查日期 | 检索覆盖范围 | 已排除/待核条目数（按 DOI 或题名去重，无统计写"未统计"）| 关键证据缺口
```

完整回执模板与例外处理见 `references/AUDIT_TEMPLATE.md`；完整长期记忆正文与分级清单见 `MEMORY.md`；机检结构化清单见 `data/journal-gate.json`（基准 2026-12-22，共 95 条 BLOCK + 3 条特殊状态、5 家全社封禁、7 家高危出版商）。

## 与其他技能的协同顺序

```
lit-source-gate（Step 0–1 前置闸门）
    ↓ 通过
web-harvest-pro / ars-deep-research / 各类数据库检索（执行检索与引文滚雪球）
    ↓ 产出候选
lit-source-gate（Step 1 批量复核 + Step 2 反幻觉）
    ↓ 合规
写作 / 数据提取 / 参数对比 + 审计回执
```

`ref-antihallucination` 只管引用著录真伪，`lit-source-gate` 管**来源资质准入**；二者叠用，不可互相替代。

## 清单维护与实时更新

- 新增/解除某刊：在 `data/journal-gate.json` 与 `MEMORY.md` 同步增改，必须写明**核实日期、证据 URL、依据级别**；严禁凭二手传闻改表。
- 刷新核验日期：跑 `python scripts/check_updates.py --online --write` 查看各权威源可达性与提示，人工确认后再更新 `last_verified`。
- 滚动 5 年窗口：每年 1 月 1 日自动按"检索日向前 5 个公历年"重新判定，历史久于窗口的剔除/On Hold 条目可转"待核"复评，但**一级全社封禁与 Heliyon 类大规模撤稿恢复刊永久不放行**。
- 若本人明确要求"审查指定论文"或"调研某预警期刊本身"，可作为审查对象列示，但须显式标注风险身份。
