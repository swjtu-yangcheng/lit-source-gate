# 权威核查入口与更新来源

所有联网补查必须优先使用以下一手入口；**严禁把网页打不开、查不到历史记录或未加载名单写成"已通过核验"**。

## 国际一手来源

| 来源 | 入口 | 核查内容 |
|---|---|---|
| Clarivate Master Journal List (MJL) | https://mjl.clarivate.com/ | SCIE/ESCI 收录、On Hold、Editorial De-listing 状态（**以核心合集状态为准，不含正常 Cease 与更名续刊**） |
| Clarivate 官方博客/公告 | https://clarivate.com/blog/ | 季度撤稿、On Hold、剔除公告 |
| Crossref REST API | https://api.crossref.org/works/{DOI} | DOI 真伪、刊名、出版商、卷期（反幻觉必查） |
| OpenAlex API | https://api.openalex.org/works/ | ISSN/DOI 交叉核对、引文滚雪球 |
| Retraction Watch / Database | https://retractionwatch.com/retraction-watch-database-user-guide/ | 异常撤稿、论文工厂线索 |
| COPE / DOAJ 反掠夺性核查 | https://publicationethics.org/ / https://doaj.org/ | 出版伦理会员、APC 与同行评审机制（辅助，不替代 MJL） |

## 国内一手来源

| 来源 | 入口 | 核查内容 |
|---|---|---|
| 中国科学院文献情报中心 | https://www.is.ac.cn/ | 《国际期刊预警名单》——**2025 版为最终官方版，2026-03-27 起停更分区表与预警名单** |
| 新锐分区 Under Review | https://www.xinrui.io/ | 2026 起动态更新的工程刊风险标记（检索前核最新状态） |
| 西南交通大学科研公告 | https://www.swjtu.edu.cn/ | 校内期刊负面清单、不予认定、不予报销版面费公告（土木工程任务重点） |
| 同济大学 / 清华大学 / 哈尔滨工业大学科研院公告 | 各校官网科研院栏目 | 负面清单交叉验证 |
| 国家新闻出版署 / 中国知网期刊导航 | https://www.nppa.gov.cn/ / https://navi.cnki.net/ | 中文刊 CN 号、主办单位、核心收录核验 |

## 反误杀提醒

- 刊名含 "Frontiers" 不等于 Frontiers Media：*Frontiers of Structural and Civil Engineering*、*Organic Chemistry Frontiers*、*Inorganic Chemistry Frontiers* 均**非** Frontiers Media。
- DOI 前缀 `10.3389` / `10.3390` / `10.1155` 仅为初筛线索，必须核实出版商；Hindawi 遗留刊并入 Wiley 后须单独甄别，不得波及 Wiley 本部正常刊物。
- 高校宽泛初筛的"低风险/提醒"表不能等同于黑名单；严禁误杀公认中科院一区顶刊。
- `Cease`（正常停刊）与 `Editorial De-listing`（质量/诚信剔除）性质不同；仅被 JCR 抑制 IF、个别论文撤稿或未进某单位白名单，不能单独等同于预警/On Hold。
