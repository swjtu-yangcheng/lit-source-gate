# 长期记忆｜学术文献检索来源质量闸门（基准日期：2026-12-22）

> 适用范围：杨成（西南交通大学）的**一切**文献检索、综述撰写、试验数据提取、模型比较、结论归纳与参考文献推荐任务。
> 生效原则：**先筛来源，再使用内容**。除非本人明确为某次任务书面解除限制，否则本文件全部条款为硬性约束，优先级高于"查全率""信息完整度"等一般要求。
> 配套技能：`lit-source-gate`（本目录）；机检数据：`data/journal-gate.json`；长期记忆指针已写入用户级 `MEMORY.md`。

## 一、核心执行指令（长期记忆主体）

1. **正向优先与默认门槛**
   - 英文文献优先选用传统权威出版社（Elsevier、Springer Nature、Wiley、Taylor & Francis、ASCE、IEEE、ICE、SAGE、Nature/Science 子刊等）旗下的**非纯 OA（传统订阅或混合模式）、JCR Q1–Q2、口碑稳定的经典期刊**。
   - 中文文献原则上仅采信**北大中文核心、CSSCI、CSCD、EI 收录期刊或中国科技期刊卓越行动计划入选期刊**；默认排除无严格同行评审的普刊、非核心旬刊及汉斯出版社（Hans Publishers）旗下期刊，不将普通休闲/地方杂志作为学术依据。

2. **三大出版社永久整社封禁（最高优先级）**
   - 永久排除 **Frontiers Media、MDPI、Hindawi** 旗下全部期刊，不限学科、年份、分区、引用次数与新创刊。
   - 核查现任及历史出版商与并购沿革：原 Hindawi 并入 Wiley 后停刊、更名或保留的遗留刊物一并排除，但**不得扩大到 Wiley 其他正常刊物**。
   - **防误杀**：仅凭刊名含 "Frontiers" 或平台域名不能定案（例如 *Frontiers of Structural and Civil Engineering*、*Organic Chemistry Frontiers*、*Inorganic Chemistry Frontiers* 均非 Frontiers Media，严禁误杀）。DOI 前缀 `10.3389`、`10.3390`、`10.1155` 仅作初筛线索，须核实出版商。

3. **滚动 5 年动态排除规则（面向 2027 年及以后）**
   - 对其余期刊，以实际检索日向前回溯 5 个公历年（含首尾两日）。凡在窗口内存在以下任一记录，整刊排除：
     - 被 Clarivate Web of Science 核心合集因质量/学术诚信问题剔除（`Editorial De-listing`，**不含正常停刊 `Cease` 或更名续刊**）；
     - 处于 Web of Science `On Hold` 状态（若在窗口内曾因大规模撤稿/论文工厂被 On Hold 后恢复，如 *Heliyon*，仍默认排除；若仅因短时行政复核恢复且无大规模撤稿记录，或像 *eLife* 因出版模式变更转入 ESCI，则标明状态交由本人决定，不按论文工厂一刀切）；
     - 列入中科院《国际期刊预警名单》（注：中科院已于 2026-03-27 正式停更分区表与预警名单，2025 版为最终官方版）；
     - 列入 2026 年起动态更新的"新锐分区 Under Review"名单，或国内主流高校/科研院所明确公布的"黑名单/不予认定/不予报销版面费"负面清单（**注意甄别高校宽泛初筛的"低风险/提醒"表，严禁误杀公认中科院一区顶刊**）。

4. **实体消歧与匹配规范**
   - 先按 **ISSN / eISSN / ISSN-L** 核实期刊身份，再比对规范刊名、标准缩写与主办/出版沿革（统一大小写、空格、`&` 与 `and`）。
   - 不得按标题子串、作者单位或参考文献中的他刊名称模糊匹配；中文刊同名须核对主办单位。

5. **联网补查与反幻觉边界**
   - 每次检索除核对下方内置清单外，对候选期刊若发现疑似高 APC 纯 OA、特刊灌水、异常撤稿或 2026 年后新风险，应联网核查 Clarivate Master Journal List (MJL)、Retraction Watch、新锐动态标记及国内高校（土木工程任务重点关注西南交通大学、同济大学、清华大学、哈尔滨工业大学及相关学科院校）公开公告。
   - **严禁把网页打不开、查不到历史记录或未加载名单写成"已通过核验"**；证据存疑或仅有二手传闻的条目，归入"待核"而非"通过"。仅被 JCR 抑制 IF、个别论文撤稿或未进某单位白名单，不能单独等同于预警/On Hold。

6. **反绕过原则**
   - 被排除或待核来源的文章，不得用于支撑正文论点、表格、图形、计算参数、极值、统计样本或参考文献。
   - 严禁通过**预印本（arXiv/SSRN/Research Square 等）、镜像、搜索摘要、作者存档或二次转述**绕过排除；仅允许借其追溯独立原始出处，且必须核验合规原文后方可使用。
   - 若本人明确要求"审查指定论文"或"调研某预警期刊本身"，可作为审查对象列示，但须显式标注其风险身份。

7. **证据不足不降标**
   - 剔除黑名单后若证据不足，扩大检索至合规传统期刊、国际权威学会会议论文集、原始试验报告、硕博学位论文及现行技术标准/规范，并标明来源类型，**不得擅自降低期刊门槛**。
   - 若某关键极值或"全球纪录"仅见于被排除来源，改报合规证据可支持的范围，不宣称全局极值。

8. **输出末尾轻量审计回执**
   - 文献综述、数据提取或参数对比类任务末尾，用 1–2 行简报：`核查日期 | 检索覆盖范围 | 已排除/待核条目数（按 DOI 或题名去重，无统计写"未统计"）| 关键证据缺口`。

9. **实时更新提示（2026-12-22 补充）**
   - 每次启动文献检索前，运行 `scripts/check_updates.py --remind`，输出清单新鲜度与当期核查提示：
     - 距 `last_verified` 超过 **90 天** → 醒目提示 `⚠️ 清单已过期 X 天，必须先联网复核 MJL / Retraction Watch / 高校公告`；
     - 距基准日期进入新的公历年 → 提示滚动 5 年窗口已平移，按新窗口重新判定；
     - 涉及土木工程领域 → 提示核查西南交大、同济、清华、哈工大等最新负面清单与新锐 Under Review 动态。
   - 任何联网核查失败、超时或页面未加载，一律输出"离线/未核验"提示，**不得宣称"已通过实时核验"**；新增风险条目先按"待核"处理并回报本人确认后再并入 `data/journal-gate.json`。

## 二、一级封禁：全社一票否决（5 家）

以下出版社旗下**全部期刊**一律排除（下方逐刊表不再重复列出其旗下单刊）：
- **Frontiers Media**（全系列，不含非 Frontiers Media 出版的含 Frontiers 刊名期刊）
- **MDPI**（全系列）
- **Hindawi**（含转入 Wiley 的原 Hindawi 遗留期刊，不波及 Wiley 本部期刊）
- **SCIRP (Scientific Research Publishing / 科研出版社)**（全系列）
- **American Scientific Publishers (ASP)**（2024 中科院集中预警 6 刊，全系列）

## 三、二级封禁：近 5 年 WoS 确认剔除与仍在 On Hold 的非三大社期刊（2022–2026.12）

### 3.1 确认因质量/诚信被 WoS 剔除（Editorial De-listing，不含正常停刊 Cease）

**【工程 / 力学 / 材料 / 环境 / 能源 / 地学】**
- *Mechanics of Advanced Materials and Structures* (`1537-6494 / 1537-6532`, Taylor & Francis, 2025.06 On Hold → 2026.04 剔除 SCIE)
- *Science of the Total Environment* (STOTEN, Elsevier, 2024.10 On Hold → 2025.11 剔除)
- *Chemosphere* (Elsevier, 2024.12 剔除)
- *Results in Physics* (Elsevier, 2025.11 剔除)
- *Journal of Molecular Liquids* (Elsevier, 2024.09 On Hold → 2025.12 剔除)
- *Environmental Science and Pollution Research* (`0944-1344`, Springer Nature, 2024.10 剔除；兼 2024 中科院预警)
- *Applied Nanoscience* (Springer, 2023.03 剔除)
- *Journal of Renewable Materials* (Tech Science Press, 2023.03 剔除)
- *Fresenius Environmental Bulletin* (Parlar Scientific Publications, 2023.03 剔除)
- *Przeglad Elektrotechniczny* (Sigma-NOT, 2025.12 剔除)
- *Arabian Journal of Geosciences* (Springer Nature, 2021 剔除，持续缺席 SCIE/Scopus)

**【计算机 / 人工智能】**
- *Multimedia Tools and Applications* (`1380-7501`, Springer Nature, 2024.10 剔除；兼 2024 中科院预警)
- *Neural Computing and Applications* (`0941-0643 / 1433-3058`, Springer Nature, 2024 剔除 SCIE)

**【医学 / 生物 / 农林 / 心理】**
- *Computers in Biology and Medicine* (Elsevier, 2025.11 剔除)
- *Cureus* (*Cureus Journal of Medical Science*, Springer Nature, 2025.10 剔除)
- *Bioengineered* (`2165-5979`, Taylor & Francis, 2025.05 剔除；兼 2024 中科院预警)
- *European Review for Medical and Pharmacological Sciences* (Verduci Editore, 2023.03 剔除)
- *World Journal of Clinical Cases* (`2307-8960`, Baishideng, 2023 剔除；兼 2021/2023 中科院预警)
- *Annals of Palliative Medicine* (`2224-5820`, AME, 2023.03 剔除；兼 2021 中科院预警)
- *Annals of Translational Medicine* (AME, 2023.03 剔除)
- *Minerva Pediatrics* (Edizioni Minerva Medica, 2024.10 剔除)
- *Food Science and Technology* (`0101-2061`, SBCTA, 2023.03 剔除；兼 2023 中科院预警)
- *Advancements in Life Sciences* (2025.12 剔除)
- *TPM – Testing, Psychometrics, Methodology in Applied Psychology* (2025.12 剔除)

### 3.2 截至 2026 年底仍处于 WoS "On Hold" 状态（高危，约 85% 最终被剔除）

**【工程 / 计算机 / 能源 / 光学】**
- *Alexandria Engineering Journal* (`1110-0168 / 2090-2670`, Elsevier, 2026.06 On Hold，同期被 Scopus 剔除)
- *IEEE Transactions on Intelligent Vehicles* (`2379-8858 / 2379-8904`, IEEE, 2024.07 起 On Hold)
- *Soft Computing* (`1432-7643 / 1433-7479`, Springer Nature, 2024 年起 On Hold，大规模撤稿)
- *Journal of Intelligent & Fuzzy Systems* (`1064-1246 / 1875-8967`, Sage/原 IOS Press, 2024.04 起 On Hold，撤稿超 1500 篇)
- *Optical and Quantum Electronics* (`0306-8919 / 1572-817X`, Springer Nature, 2024.09 起 On Hold，撤稿超 200 篇)
- *Biomass Conversion and Biorefinery* (`2190-6815`, Springer Nature, 2026 在列 On Hold)

**【医学 / 药学 / 毒理】**
- *Biomedicine & Pharmacotherapy* (`0753-3322 / 1950-6007`, Elsevier, 2024.10 起 On Hold)
- *Environmental Toxicology* (`1520-4081 / 1522-7278`, Wiley, 2024.05 起 On Hold)
- *International Journal of Surgery* (`1743-9191 / 1743-9159`) 及同集团 IJSPG 其余 5 刊（*Annals of Medicine and Surgery* `2049-0801`、*International Journal of Surgery Case Reports* `2210-2612`、*International Journal of Surgery Open* `2405-8572`、*International Journal of Surgery Protocols* `2468-3574`、*International Journal of Surgery-Oncology* `2471-3864`，Wolters Kluwer/IJSPG, 2026.03 起 On Hold）

## 四、三级封禁：近 5 年中科院《国际期刊预警名单》全量非三大社期刊（2021/2023/2024/2025 版，已与第三节去重）

**【工程技术 / 材料 / 化学 / 能源 / 数学】**
- *Computers & Electrical Engineering* (`0045-7906`, Elsevier, 2025 论文工厂)
- *Wireless Personal Communications* (`0929-6212`, Springer, 2025 论文工厂)
- *Numerical Heat Transfer Part A-Applications* (`1040-7782`, Taylor & Francis, 2025 论文工厂)
- *Natural Resources Forum* (`0165-0203`, Wiley, 2025 论文工厂)
- *Fuel* (`0016-2361`, Elsevier, 2024 引用操纵)
- *CMES-Computer Modeling in Engineering & Sciences* (`1526-1492`, Tech Science Press, 2024 国人占比畸高)
- *Textile Research Journal* (`0040-5175`, SAGE, 2023 中)
- *Journal of Industrial and Management Optimization* (`1547-5816`, AIMS Press, 2023 中)
- *Energy Reports* (`2352-4847`, Elsevier, 2023 低)
- *Inorganic and Nano-Metal Chemistry* (`2470-1556`, Taylor & Francis, 2023 高)
- *Journal of Structural Chemistry* (`0022-4766`, Springer/Pleiades, 2023 高)
- *International Journal of Electrochemical Science* (`1452-3981`, ESG/Elsevier, 2023 中)
- *Mathematical Biosciences and Engineering* (`1547-1063`, AIMS Press, 2024 国人占比畸高)
- *AIMS Mathematics* (`2473-6988`, AIMS Press, 2021 低)

**【计算机科学 / 经济学】**
- *Scalable Computing-Practice and Experience* (`1895-1767`, 2025 论文工厂)
- *Connection Science* (`0954-0091`, Taylor & Francis, 2024 论文工厂)
- *Microprocessors and Microsystems* (`0141-9331`, Elsevier, 2021 高/2023 高)
- *International Journal of Control Automation and Systems* (`1598-6446`, Springer, 2023 中)
- *Economic Research-Ekonomska Istrazivanja* (`1331-677X`, Taylor & Francis, 2023 低)

**【医学 / 生物学】**
- *Radiologia Medica* (`0033-8362`, Springer, 2024 引用操纵)
- *Psychiatria Danubina* (`0353-5053`, 2023 高/2024 论文工厂)
- *Alternative Therapies in Health and Medicine* (`1078-6791`, 2024 国人占比畸高)
- *Experimental and Therapeutic Medicine* (`1792-0981`, Spandidos, 2024 国人占比畸高)
- *Tropical Journal of Pharmaceutical Research* (`1596-5996`, 2024 国人占比畸高)
- *Pharmazie* (`0031-7144`, Govi-Verlag, 2021 高/2023 高)
- *Acta Medica Mediterranea* (`0393-6384`, 2023 中)
- *American Journal of Translational Research* (`1943-8141`, e-Century, 2023 中)
- *Journal of Clinical Laboratory Analysis* (`0887-8013`, Wiley, 2023 中)
- *BioFactors* (`0951-6433`, Wiley, 2021 高)
- *Mitochondrial DNA Part B-Resources* (`2380-2359`, Taylor & Francis, 2021 中)
- *Molecular Therapy-Nucleic Acids* (`2162-2531`, Cell Press/Elsevier, 2021 高)
- *Experimental and Molecular Pathology* (`0014-4800`, Elsevier, 2021 高)
- *Journal of Cellular and Molecular Medicine* (`1582-1838`, Wiley, 2021 中)
- *Molecular Medicine Reports* (`1791-2997`, Spandidos, 2021 中)
- *Journal of International Medical Research* (`0300-0605`, SAGE, 2021 中)
- *Journal of Cancer* (`1837-9664`, Ivyspring, 2021 中)
- *Medical Science Monitor* (`1234-1010`, ISI, 2021 中)
- *Aging-US* (`1945-4589`, Impact Journals, 2021 中)
- *OncoTargets and Therapy* (`1178-6930`, Dove/Taylor & Francis, 2021 中)
- *Cancer Management and Research* (`1179-1322`, Dove/Taylor & Francis, 2021 中)
- *Cancer Cell International* (`1475-2867`, BMC/Springer Nature, 2021 中)
- *International Journal of General Medicine* (`1178-7074`, Dove/Taylor & Francis, 2021 低)

## 五、四级默认排除：2026 新锐动态预警工程刊、国内高频争议巨刊与高危出版商

1. **2026 新锐分区 "Under Review" 工程/土木/计算相关高频风险刊（默认排除，检索前核实最新状态）**：
   - *Civil and Environmental Engineering* (`1336-5835 / 2199-6512`)
   - *Journal of Earthquake and Tsunami* (`1793-4311 / 1793-7116`)
   - *Journal of Computational Methods in Sciences and Engineering* (`1472-7978 / 1875-8983`)
   - *International Journal of Engineering and Geosciences* (`2548-0960`)
   - *International Journal of Power and Energy Systems* (`1078-3466 / 1710-2243`)
   - *Jordan Journal of Mechanical and Industrial Engineering* (`1995-6665`)
   - *Engineering Letters* (`1816-093X / 1816-0948`)
   - *TeMA-Journal of Land Use Mobility and Environment* (`1970-9889 / 1970-9870`)
   - *Transactions of FAMENA* (`1333-1124`)
2. **国内高校/三甲医院负面清单高频点名的综合/巨型 OA 刊（默认排除）**：
   - *Heliyon* (`2405-8440`, Elsevier/Cell Press；2024.09–2026.05 长期 On Hold 并整改撤稿 687 篇，虽已恢复检索但争议极大)
   - *PLoS ONE* (PLOS)
   - *Scientific Reports* (Springer Nature)
   - *IEEE Access* (IEEE；曾列 2020 中科院中预警)
   - *Medicine* (Baltimore, Wolters Kluwer；曾列 2020 中科院高预警)
   - *CMC-Computers Materials & Continua* (Tech Science Press)
3. **高危小型/争议出版商（旗下其余期刊默认回避，须逐刊核验）**：
   - **Spandidos Publications**（如 *Oncology Letters*、*Oncology Reports*、*International Journal of Molecular Medicine* 等）
   - **e-Century Publishing**（如 *International Journal of Clinical and Experimental Pathology*、*International Journal of Clinical and Experimental Medicine* 等）
   - **Baishideng Publishing Group（百世登）**、**Tech Science Press (TSP)**、**AME Publishing Company**、**Dove Medical Press**、**AIMS Press**
4. **特殊状态区分（不按学术不端一刀切）**：
   - *eLife* (`2050-084X`)：2024.11 因"先发表后评审"模式移出 SCIE 转入 ESCI（无 IF），非论文工厂问题，按任务是否硬性要求 SCIE 分区决定取舍。
   - *Journal of Geology* (`0022-1376`)、*Acta Virologica* (`0001-723X`)：2026.08 移出 WoS 系因正常停刊（`Cease`），其历史文献可正常引用。

---
*维护约定：本文件与 `data/journal-gate.json` 保持同步；新增/解除条目须注明核实日期、证据 URL 与依据，不得凭二手传闻修改。*
