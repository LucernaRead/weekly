FINAL — 2027-w01-nl-ko 独立校对 round 2 零问题（TO-FILL 9 处为设计内，不阻塞）。
对象：text ff510961e25fe585d8d4776692c5e2e4fc947966f185e3d14c197c266eb5083c（52,952 B），与派单一致。
核心 nl text 6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee（49,933 B）自算一致。

## 四 SHA 复核（自算，与 KIT 全同）
- text ff510961…083c 52,952 B；print f4a3a33efd1d5138766c1507c1efd9dd4803a58465e824028048ee3f324ef016 887,402 B
- web cb644e15a8b6a3d5366f6702302602788c50424d01fc25f7134ca368d5b42d41 702,119 B
- ABSTRACT 9999260d8606188f8457da36469770b27e77a40dc3db17e6492257b69b496aa8 544 B（韩语单行、无 ASCII 双引号）

## 全文精读（P1–P8 text.md 全量 + 8 卡逐版看图）
- 荷兰语核心层与核心版一致（freeze diff 新增 Latin 83 串均为韩荷交界断行碎片/家具本地化，无核心句改动）；
  拼写/变位/标点/重复词/截断句无问题；目录页码、级别徽章、跨版引用（pagina 2–8）全对。
- 讲解层全韩语原生（해요체）：text 汉字残留 0、中文标点 0；刊头徽章「네덜란드어 본문, 한국어 해설 —
  한국어 독자를 위한 판」可见，页脚配对标注 1–8/8 페이지；各 gloss 词条均带韩语释义且词头真实见于正文
  （kerstvakantie/wekker/voornemen/ritme/schooltas/sportschool/volhouden、Driekoningen/ster/kroon/boon/
  gracht、EK/sprint/winterstop/veldrijden/topper、Mol/saboteren/hint/verdenking/volhouden、
  minimumloon/bruto/eigen risico/zorgtoeslag/salderen 逐项核过）。
- 韩语释义与正文/答案逐项对照无误译（如 IkPas=건너뛰다、raming=추정치、0027 代码名、의료 본인부담금）；
  改述键 137/138 与题面不逐字相同，按裁决合法；139/140 反向翻译题面韩语、键荷兰语正确。
- 8 图（运河/oliebollen/运河/veldrijden/伦敦雪/Binnenhof/猫/钢笔）与图注相符，出处 CC0/公版标注齐；
  无溢出、重叠、压页脚；韩荷交界空格无吃字（目检 + KIT seam 扫描 min gap 0.84pt）。

## 答案与题量（逐题复核 1–150）
- scratch 副本 dump_reg：TOTAL 150，页分布 10/18/18/18/18/18/12/38，A2 46/B1 72/B2 32，编号 1–150 连续；
  题型 문장 완성64/객관식45/빈칸 객관식13/단어 짝짓기8/문장 만들기8/참·거짓7/번역4/쓰기1。
- 与核心注册表比：n/page/level 全同，键仅 137/138（译韩）+150 标签 differ，notes 148 differ（韩语）。
- 验算：15.29×87.5%=13.38、×75%=11.47、×62.5%=9.56；11.47×10=114.70、8.99×10=89.90；17−6=11；
  16:30–23:00=6.5h；范文 81 词（80–100 内）。P7 金句 8 条与 P1–P6 原文逐字核过（各出现≥2 次含金句栏）。

## 事实与日期（新查来源，不信 KIT 自述）
- date -d（Europe/Amsterdam）：2026-12-19 周六、12-24 周四、12-27 周日、2027-01-02 周六、01-03 周日、
  01-04 周一、01-06 周三、01-08 周五、01-09 周六、01-10 周日、01-16 周六、01-17 周日、01-31 周日，全对。
- 新查 corroborate：最低时薪 15.29（ was 14.99）、eigen risico 385→400、zorgtoeslag 上限 140、平均保费
  169 标 raming（panloomai.nl/rutanl.com）；Wie is de Mol? S27 1/2 首播、1/9 第2集 20:30 NPO 1、英格兰
  伦敦–布莱顿–康沃尔、0027、10 位候选人名单、MolTalk 新主持（wanneerishet.com/canalplus.nl）；
  EK Thialf 1/8–10、每类 3 席共 12、KNSB 最迟 1/4 定选（sportzine.nl）；Eredivisie 第18轮 9 场日期时刻
  含 Feyenoord–PSV 1/10 14:30、ADO–Telstar 同刻（kpn.com）；Light Festival 第15届至 1/17、16:30–23:00
  （amsterdamlightfestival.com）；圣诞假 12/19–1/3。Serious Request 18.647.121 已填（T2），与核心一致。
- W53 承诺兑现：1/4 开学（P1/P2）、1/8 Eredivisie+EK（P1/P4）、无自备烟花跨年夜回顾槽（P1/P6 TO-FILL T1）、
  读者来信无真信→编辑示例+披露+顺延 VOL.12（P7），逐条兑现、无编造来信。

## TO-FILL 与机械门（自跑）
- TO-FILL 9 处（T1×3、T3–T8）与 KIT 清单一致：text 9、pdftotext print 9、web 9；无答案依赖之。
- occlusion_audit svg：selftest OK，0 flags。boxtitle_check：36 titles/448 body lines，0 DEFECT/0 OBSERVE。
- spill_sweep：26 boxes，0 SPILL（127 OBSERVE）。p8 compare：CLEAN，150/150 noted，missing=[] extra=0，
  keydiff=[137,138]。freeze diff：added CJK 3,178（韩语讲解层），added Latin 83（交界碎片，已裁定）。
- pdfinfo 双 PDF 均 8 页 1462.5×2025pt；pdftotext print=web 逐字节同（53,672 B，>0）。
- pdffonts print/web：CJK 仅 Noto Serif/Sans CJK KR，无 SC/TC/JP 面；全部 embedded/subset/ToUnicode。
- run.py 未在版目录跑（注册表核查在 /tmp scratch 副本）；未发布、未 git、未改任何版文件。
 结论：FINAL，零问题。
