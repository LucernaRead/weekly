# 2026-w50-es-fr 校对 round2 报告

- **版**：2026-w50-es-fr（刊期 2026-12-07–2026-12-13，VOL.7，target es，reader fr）
- **校对日期**：2026-12-01
- **核对对象**：sync-A 产物（print / web / .text.md），哈希已验与任务书一致
  - print `La-Lucerna-VOL7-es-fr.pdf`：`d8b113ab304387e9200a985ef68aa025e815454c880525ab2eaeb09494be69c1`（2,093,343 B）
  - web `La-Lucerna-VOL7-es-fr-web.pdf`：`c4afe0e18dd5499e4c7ac8937aa7755480e324295ec1db78f220829ec71fba25`（398,475 B）
  - `2026-w50-es-fr.text.md`：`0e100194d85610d6e93663a8471a35ac432077025d8de8cafd1bde39605cd349`（47,802 B）
- **SOP**：本地 commit 1462daca（git fetch 失败，以本地为准）
- **方法**：150 题逐题独立重推（registry + P8 + print 文本三方对齐）、8 页逐页精读、8 卡逐卡目检、全部日期 `date -d` 核实、事实逐项外部核实、全部门禁只读重跑。round1（2026-12-01，0 阻塞问题）结论未被推翻。
- **本轮未改任何版文件**；未派任何 fix；未跑 `lint --write`；未 `git push`。

## 结论

**未定稿（D3 + BREVES 溢出待填数轮）**

- 阻塞问题 2 项，均为已知项、核心级、填数轮修：D3、BREVES 溢出。
- **新增缺陷 0 项。**新增观察 1 项（O5，人口普查数两官方口径差异——非缺陷，见下；填数轮复核即可）。
- round1 观察 O1–O4 仍在，仍为非阻塞。

## 问题清单

### D3（阻塞，核心级，填数轮修）——《Trinidad》导演归属错

- **页码**：P3 正文。
- **源码**：`content34.py:25`：
  > `f.para("Y en el cine, el puente trae estrenos españoles: el viernes 4 se reestrenan «Dune» y «Dune: Parte Dos» y llegan «Ray Gunn», «Noche de paz 2» y el wéstern «Trinidad», de Paz Vega. El viernes 11 llegan «En nombre de otro», de Oriol Paulo, y la animación española «Jasmine & Jambo».")`
- **正文**：print 文本行 582；`.text.md` 行 451；P3 卡片目检可见。
- **证据**：《Trinidad》导演为 **Laura Alvea 与 José F. Ortuño**；Paz Vega 为演员（饰母亲）。来源：cineconn.es（`Dirección: Laura Alvea, José F. Ortuño`）、audiovisual451、cinerama.es、es.wikipedia.org（José F. Ortuño）。上映日 2026-12-04（周五）无误。
- **影响范围**：仅正文归属句；Q42（«Trinidad» llega el… viernes 4，key B）只考上映日，**不受影响**，答案仍正确。
- **修法**：将 `el wéstern «Trinidad», de Paz Vega` 改为 `el wéstern «Trinidad», de Laura Alvea y José F. Ortuño`（核心级，填数轮在 core-es 修后同步重渲 11 个 es 版）。

### BREVES 溢出（阻塞，核心级，填数轮修）——P1 BREVES 框末行出框

- **页码**：P1 右下 BREVES 框，LA RAE 简讯。
- **源码**：`content12.py:148`：
  > `("LA RAE", "El jueves 3 vota a su director: ¿renueva Muñoz Machado? (Página 3)")`
- **渲染证据**：`svg/p1-portada.svg` 文本元素 `<text x="1461.5" y="2300.4">Muñoz Machado? (Página 3)</text>`；`tools/spill_sweep.py` 测得框 `(1439.5, 1874.0, 422.5, 416.0)`，框底 2290.0，**末行基线超出框底 +10.40px**。P1 卡片目检可见该行贴在框底边缘、压向 QUIZ 分隔线。
- **范围**：已在全部 11 个 es 版 + core-es 实测同一 SPILL（任务书已知）。
- **修法**：核心级——缩短信文（或放大 BREVES 框），填数轮在 core-es 修后同步重渲。

### O5（新增观察，非阻塞）——选民普查数：INE 人口普查 vs Interior 选举日口径

- **页码**：P1 正文。
- **源码**：`content12.py:42`：
  > `Estaban llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero.`
- **核查**：纸面三数**逐字等于 INE 人口普查**（2026-08-01 截止，2026-10-09 发布；La Moncloa / Interior 选举指南 2026-11-27 原样引用）；算术自洽（35,958,711 + 2,769,645 = 38,728,356 ✓）。多家媒体 2026-11-29 同用此口径。
- **另一口径**：Interior 选举日 dossier（2026-11-28 发布会）称 **38,616,949** 名选民（35,953,542 + 2,663,407），低 111,407 人。最高法院 2026-09-10 两 autos（10-12 确认、11-20 扩展至境内）暂停了 163,355 名「ley de nietos」入籍者的投票权（其选票收而不计），可解释总数下调，但 **111,407 ≠ 163,355**，无任何来源明确把两数挂钩；articulo14.es（2026-11-30）谈 CERA 计票时仍用「2,769 百万」海外选民，与纸面一致。
- **判定**：两官方口径并存、定义与时点不同，纸面数字有 INE 官方来源且非编造，**不计为缺陷**。建议填数轮以 JEC / Interior 官方结果发布为准复核一次；如改口径，只改 `content12.py:42` 一行（核心级）。

### round1 观察（承接，仍非阻塞）

- **O1**：P7 读者来信 Marta 段用全角括号 `（ejemplo, escrito por la redacción）`（P7 卡片目检可见）。
- **O2**：Q69 与 Q81 考同一事实（12 月为考试季）。
- **O3**：P6 D 节桥接句缺 «conjugue si nécessaire»，但题干 `sus ___` 已暗示复数。
- **O4**：Q11 的 P8 答案注释措辞略松（"Le jour de la Constitution déplacé au lundi 7"），答案本身正确。

## 门禁结果（全部只读重跑，`-r2b` 后缀日志在 scratch）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff` | rc=0；+427 Latin 字符串（读者解释，预期），+8 CJK 均为 U+3000 |
| `p8.py extract --total 150` | **150/150**，1–150 连续 |
| `p8.py compare` vs live core P8 | **CLEAN**；missing=[]，extra_count=0；keydiff=[137, 138]（翻译方向注释，预期） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 均触发），**0 flags** |
| `boxtitle_check.py` | rc=0；31 标题 / 267 正文行，**0 DEFECT，1 OBSERVE**：P2 标题 `EL PUENTE, COMUNIDAD A COMUNIDAD` 右缘 +102.5px，继承自 core，卡片目检无重叠、无碍阅读 |
| `tools/spill_sweep.py` | rc=1；**恰好 1 SPILL + 81 OBSERVE**——即 BREVES 溢出（上文），其余均为 OBSERVE |
| print / web 文字层 | **逐字节一致**，各 48,827 字节，8/8 页相同；8 页，1462.5 × 2025 pt |
| P8 最小字号（PyMuPDF） | **10.125 pt**（≥ SOP §1.1 下限 9.75 pt） |
| TO-FILL | **22 处**，SVG / .text.md / print / web 四处一致、原样 |
| C-1 | `del 15 al 17` 两处均在；`el 16 y el 17` 全库 0 命中（P4 连续、P1 断行，均为同一串） |
| Q75 | `75. jugar — dejar de + infinitivo` 在列；`jugando` 全库 0 命中 |

## 150 题逐题核验

- Registry 独立重跑（scratch 副本 `regcopy-r2b/`）：TOTAL **150**；A2 47 / B1 75 / B2 28；按页 P1 10、P2–P6 各 18、P7 12、P8 38；Q150 模型文本 99 词（手工数过）。
- `check_keys_r2b.py`：149 个答案键全部在 P8 SVG 与 print 文本命中；Q150 的 "key" 为指向模型文本的指针（预期模式，非缺陷）。
- 150 题答案逐题核对 registry key + 题干 + P8 印刷：**全部正确**。Q75（jugar）正确。
- P7 8 句金句逐句与 P1–P6 原文核对，页码引用正确。

## 日期星期核验（`date -d`，Europe/Madrid）

纸面全部日期与星期一致：12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、11-19 周四、11-21 周六、11-26 周四、11-27 周五、11-29 周日、11-30 周一、10-25 周日、10-30 周五、11-03 周二、11-18 周三、12-01 周二、12-02 周三、11-14 周六、11-16 周一、2027-01-10 周日、2027-01-06 周三。四天桥 12-05（周六）–12-08（周二）✓；12-22 距 11-29 为 24 天 ✓。

## 事实逐项外部核实（2026-12-01，browser.search）

- **RAE**：周四 12-03 投票、无记名、Muñoz Machado 连任需 2/3、未过则下周（12-10）重走程序；Álex Grijelmo 12-13 就任（elnuevodia.com、elfolio.es、diariodia.es）。
- **DLE 第 24 版**：2026-10-30 发布，99,990 条目、约 209,000 义项（rae.es 官方）。
- **GTA VI**：2026-11-19（周四）发售，Vice City（Rockstar 官方）。
- **年度词**：Cambridge `human` 2026-11-18；Collins `mogging` 2026-11-03；Dictionary.com `maxxing` 2026-10-25（该站文章本身落款 10-25；某聚合器的 10-26 为发稿日，纸面 10-25 正确）；Oxford 候选 doomerism / microdrama / post-literate / slopaganda，2026-12-01 公布；FundéuRAE 2025 年度词 `arancel` 2025-12-17 公布。
- **LaLiga J16**：10 场时间全对官方赛程（EFE）：周五 11 Elche–Sevilla 21:00；周六 12 Levante–Alavés 14:00、Villarreal–Rayo 16:15、Málaga–Barcelona 18:30、Betis–Racing 21:00；周日 13 Atlético–Valencia 14:00、Deportivo–Athletic 16:15、Real Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00；周一 14 Espanyol–Celta 21:00。球场名（La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu、Camp Nou）全对。
- **欧冠 MD6（UEFA）**：周二 12-08 Villarreal–Sabah 18:45、Barcelona–Man City 21:00；周三 12-09 Betis–Como 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00（晚场 21:00 CET 为 UEFA 标准，纸面正确）。
- **国王杯**：第二轮 12-01–03，28 场单场淘汰；32 强 12-15–17；4 支超级杯队（Real Madrid、Barça、Atlético、Real Sociedad）32 强首秀；Sestao–Villarreal 周三 12-02 21:00（RFEF/EFE）。
- **29-N 选举**：PP 胜选；Sánchez 致电 Feijóo 祝贺（多源）；纸面 P6 句正确；胜者一致性（PP/Feijóo，KIT §6）成立。临时席位数各源 132–134 不一——正是席位数留 TO-FILL 的原因。18:00 投票率 68.2%（El País 标题；Interior 首报 68.02%，后更新 68.13–68.15%），较 2023 同点（53.13%）高约 15 点——纸面数字有已刊来源。
- **人口普查**：见 O5（纸面三数 = INE 官方人口普查）。
- **马德里灯饰**：2026-11-21（周六）点亮，1400 万+ LED、250+ 点位、Sol 树约 37 m、Cibeles 杉约 22 m（纸面 22.2 m）、Plaza Mayor 市集 104 摊、11-27–12-31。
- **El Gordo 2026**：周二 2026-12-22，Teatro Real，€2,870M（较 2025 +€98M），205 series，€20 décimo，头奖 €400,000，净得 €328,000，100,000 号码，1,807 奖球，全部新球。算术：400,000 − 20%×(400,000−40,000) = 328,000 ✓。
- **Belén**：Palacio Real 12-04–01-10；马德里自治区（Real Casa de Correos）11-26–01-06，500+ 造型、128 m²（纸面「casi 130 m²」✓）；Cibeles 冰场 12-13–01-06（「la pista abre el 13 de diciembre」✓）。
- **Cocoteo FM**：主持 Bad Bunny + RaiNao；Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada」——逐字核实。
- **电影**：周五 12-04 Dune + Dune: Parte Dos 重映、Ray Gunn、Noche de paz 2、Trinidad；周五 12-11 En nombre de otro（Oriol Paulo）、Jasmine & Jambo。
- **桥区划分**：9 个自治区 + Melilla 放假（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja + Melilla），工作日清单（Cataluña、Galicia、País Vasco、C. Valenciana、Baleares、Canarias、Castilla-La Mancha、Navarra、Ceuta）与 BOE 日历逐字一致。
- **算术**：176 + 174 = 350 ✓；35,958,711 + 2,769,645 = 38,728,356 ✓；2026-11-29 → 2026-12-23 = 24 天 ✓。

## 逐卡目检（cards/，1950×2700，8/8）

| 卡 | 结果 |
|---|---|
| P1 portada | 干净；仅 BREVES 末行贴框底（上文 SPILL，目检确认）。C-1「del 15 al 17」可见；插画、五要点、总结、QUIZ 均正常 |
| P2 vida | 干净；P2 标题右缘出奶油框为 core 继承 OBSERVE，无重叠、无碍阅读 |
| P3 cultura | 干净；D3 句「de Paz Vega」渲染可见；Teatro Real 1853 照片 + 公共领域署名正常；练习 29–46 齐全 |
| P4 deporte | 干净；10 场赛程表完整；「del 15 al 17」可见；练习 47–64 齐全 |
| P5 juventud | 干净；Q75 桥接句「après dejar de, on emploie l'infinitif」可见；练习 65–82 齐全 |
| P6 afondo | 干净；350 席图（176/174 柱）、日程图（1/4/24 天）、时间线、结果 TO-FILL 框均正常；练习 83–100 齐全 |
| P7 lengua | 干净；O1 全角括号目检可见；8 金句 + 下周预告正常；练习 101–112 齐全 |
| P8 ejercicios | 干净；A–H 各节 + 150 答案全在页内，无压页脚；模型文本 99 词 + 天鹅笔照片正常 |

**目检结论**：除已知 BREVES 溢出外，无溢出、无重叠、无压页脚、无错图。

## 附注

- `ABSTRACT.txt` 已验：一行法文，无 ASCII 双引号，含 masthead / 目标语 / 真实主题 / A2–B2 / 150 题。
- `.text.md` 标题行 `# 2026-w50-es-fr` 正常；Portada 行 `VOL. 7　SÉPTIMA EDICIÓN` 正常。
- 本报告仅为校对记录；D3 与 BREVES 的修复由填数轮执行，不另派 fix。
