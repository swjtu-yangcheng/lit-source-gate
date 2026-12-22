# lit-source-gate｜文献来源质量闸门

面向学术文献检索的**前置来源准入技能**：在任何论文检索、综述撰写、试验数据提取、模型比较或参考文献推荐开始前，先筛来源、再用内容，避免掠夺性出版社与近五年被 WoS / 中科院 / 高校预警或剔除的期刊进入结果集。

- 基准日期：**2026-12-22**
- 适用：WorkBuddy 自建 skill（`~/.workbuddy/skills/lit-source-gate/`）
- 许可：MIT

## 规则概览

| 级别 | 范围 | 条目数（基准） |
|---|---|---|
| 一级 | 全社永久封禁：Frontiers Media、MDPI、Hindawi、SCIRP、American Scientific Publishers | 5 家 |
| 二级 | 近 5 年 WoS `Editorial De-listing` 与仍在 `On Hold` 的非三大社期刊 | 38 条 |
| 三级 | 近 5 年中科院《国际期刊预警名单》全量非三大社期刊（2021/2023/2024/2025 版） | 42 条 |
| 四级 | 2026 新锐 Under Review 工程刊、国内负面清单高频巨型 OA 刊、高危出版商 | 15 条 + 7 家 |
| 特殊状态 | `eLife`（转 ESCI）、*Journal of Geology* / *Acta Virologica*（正常停刊 Cease） | 3 条 |

另有滚动 5 年动态排除规则、ISSN/出版沿革实体消歧、防误杀（非 Frontiers Media 的同名刊）、反绕过（禁预印本/镜像/摘要/二次转述）、证据不足不降标、输出末尾审计回执与实时更新提示。

## 目录结构

```
lit-source-gate/
├── SKILL.md                      # 强触发描述 + 三步强制工作流
├── MEMORY.md                     # 长期记忆主体（完整规则与分级清单）
├── data/journal-gate.json        # 结构化封禁数据（机检用）
├── scripts/vet_journal.py        # 离线机检：标题/ISSN/DOI/出版商 → BLOCK/REVIEW/PASS
├── scripts/check_updates.py      # 实时更新提示：新鲜度 + 权威源可达性探测
├── references/SOURCES.md         # 一手核查入口
└── references/AUDIT_TEMPLATE.md  # 审计回执与例外处理模板
```

## 用法

```bash
# 每次检索前：实时更新提示
python scripts/check_updates.py --remind
python scripts/check_updates.py --online --write   # 联网探测权威源

# 候选来源逐条/批量过闸
python scripts/vet_journal.py --title "Chemosphere" --issn "0045-6535"
python scripts/vet_journal.py --batch candidates.json --json
```

在 WorkBuddy 中安装：把本目录复制到 `~/.workbuddy/skills/lit-source-gate/` 即可；技能描述覆盖文献检索/综述/参考推荐等触发词，会在检索开始前自动生效。

## 维护原则

- 清单与一手公告同步；新增/解除条目必须注明核实日期与证据 URL，不凭二手传闻修改。
- 联网核查失败、超时或未加载名单，一律标"未核验"，**不得写成"已通过核验"**。
- 每年按"检索日前 5 个公历年"平移滚动窗口；一级全社封禁与大规模撤稿恢复刊（如 *Heliyon*）永久不放行。

> 本清单为个人学术写作来源质量约束，不构成对任何期刊或出版机构的法律评价；最终以 Clarivate MJL、中科院及各单位官方公告为准。
