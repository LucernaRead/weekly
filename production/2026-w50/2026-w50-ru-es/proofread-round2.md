# proofread-round2 — 2026-w50-ru-es

**FINAL — 定稿（零问题）。** 独立校对 round2，fix2 后全量重校。

- 版：2026-w50-ru-es（ru-fanout-A；刊期 2026-12-07–2026-12-13，VOL.7）
- 校对对象：fix2 后三产物（2026-12-05 21:37–21:42 UTC 渲染）
- 校对时间：2026-12-05（UTC 22:xx–23:xx，由 parent 派单；本报告所用时间均为 UTC）
- 方法：只读盘上产物，未重渲染，未用渲染锁；gates.py 与全部 post-render 门禁独立复跑；8 张卡逐张目检；P7 引文手工核验；事实独立复核（外部信源抽查）；fix2 宣称逐项独立量测。
- 未改动任何产品文件（三产物 SHA 校对前后一致，见 §1）；未 commit、未 push、未跑 lint --write、未碰推循环/stash/他人锁。验证中间件在 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ru-es-round2-fix2/`（check 日志、diff/p8/edge/spill JSON、pdftotext 输出、量测脚本、裁图）。

## §1 三产物实测 SHA / 大小与任务书比对

| 产物 | 实测大小 | 实测 SHA-256 | 任务书 | 比对 |
|---|---|---|---|---|
| print PDF `Lucerna-VOL7-ru-es.pdf` | 20,552,507 B | `8e6246b543543c8500fe47c98b932472d4f4c251a50148d9992dc39490ede036` | 20,552,507 B / `8e6246b5…de036` | ✓ 一致 |
| web PDF `Lucerna-VOL7-ru-es-web.pdf` | 2,840,605 B | `aad2ff743f61b3a8fe2adea8d7a704bcfaa1fe960943b317c7ec238da6c449fa` | 2,840,605 B / `aad2ff74…c449fa` | ✓ 一致 |
| .text.md `2026-w50-ru-es.text.md` | 63,816 B | `c6933ec0c14f52863cb07c0dc4c3e1740f947c54d462da83435d4f59cc94a052` | 63,816 B / `c6933ec0…a052` | ✓ 一致 |

三产物 SHA 与大小逐项一致，可以开始校对，未触发“任一不符立即停报”。校对全程结束后复核：三产物 SHA 仍与上表一致（check 脚本 §1 重导出 text.md 后逐字节相同，§10 复哈希一致）。

## §2 门禁结果（独立复跑，逐项数字）

- **gates.py：17/17 PASS，rc=0。** 0 same-baseline collisions；0 page-frame crossings（min margins L/R/T/B = 47.0 / 18.2 / 35.0 / 32.0）；P1 top-strip gap 138.5px；TO-FILL 8；P6 chart-label coverage 0.0% ×4；gloss 21 项全存活；footer + page line 8/8；无 VOL.6/5/4 残留；P1 headline 48 字符（≤56）；images + credits 4/4；readers corner 四项全真；P7 quotes clear of preview box（max baseline 2372.67 < 2404）。
  - 例外说明：gates.py 其中一项 `P7 quotes 2x + page tag + note on P7` 显示 `0 quotes; []`——其正则 `[^»]+` 匹配不到含内层 `»` 的引文（如 `«Зенит» — …`），该项实际是空跑通过。已用正确解析独立验证：8 条引文全部 2×（源页 + P7 附注 + 页码标签），见 §5。属门禁工具弱点，见 §9 O-2，非本版缺陷。
  - 附注：margins 底边本轮为 32.0，与 FIX2-LOG 一致；round1 复跑为 31.0，系 1px PIL 舍入差，无门禁影响（见 §9 O-3）。
- **§1 text.md：** 用正确标题（`VOL.7 · Russian text · Spanish explanations`）重导出，与产品逐字节相同（63,816 B，SHA 不变）；8 pages；284 blocks；44 个 `## ` 标题；答案 1–150 齐全（无缺失）；`Фото:` 0=0、`Картина:` 0=0、`Emparejamiento` 5=5、`Страница N` refs 8=8（均与 core 一致）。
- **§2 freeze baseline：8/8 SVGs byte-identical**（core 哈希与产品哈希逐页相同，repointed: none；p1 72a107e1、p2 a032b42c、p3 132d9ddc、p4 f86c405a，其余逐页 OK）。build-copy 已按惯例删除。
- **§3 freeze diff：removed=671 added=334，bad_removed=11 bad_added=0 → FAIL（1 个 distinct FAIL，日志里出现两次，见 §9 O-7）。** 11 条见 §4 裁决（假阳性，NOT blocking）。
- **§4 p8 compare：CLEAN 150/150**（core 150 noted / edition 150 noted；missing=[] extra=0 keydiff=[]）。
- **§5 occlusion audit：selftest OK（6 类 planted 全触发，clean 对照静默）；0 flags**（round1 的 1 LINEX flag 已消除）。
- **§6 boxtitle：0 DEFECT, 1 OBSERVE**（66 titles，741 body lines）→ PASS。OBSERVE 为 P1 [BODY] `2026 ` +16.7px，core 同值，系 core 继承，见 §9 O-4。
- **§7 print/web 文字层：print=web=57,882 B，plain 与 -layout 均逐字节相同；逐页 8/8 相同**（P1 6516 / P2 6658 / P3 5983 / P4 6669 / P5 5604 / P6 6105 / P7 6523 / P8 13824 B）；TO-FILL 8；两 PDF 各 8 页。相对 fix1 的 57,884 B 少 2 B：24pt 标题在 pdftotext 里提为一行、27pt 提为两行所致，属提取差异，.text.md 逐字节未变（见 §3）。
- **§8 P8 min font：9.75pt**（max 34.5pt，spans=998；≥9.75pt 下限）；每页 max text y 均为 1971.4pt。
- **§9 pdf edge scan：8 pages，0 TOUCH，0 NEAR**（min dist：top 54.0 / bottom 53.6 / left 65.9 / right 44.6–66.2 pt）。
- **spill_sweep.py：0 SPILL / 198 OBSERVE，rc=0。**（35 boxes；P2 词框 gloss `casitas, dulces y recuerdos` 在框内。）
- **ABSTRACT.txt：280 B**，SHA `0a917096394fd5983f2625f63f666ba6651790fed73eb63852b7b2e316b3866c`，与 KIT 一致；西语摘要，内容与本版一致（VOL.7、Spartak–Dinamo 德比 6.12、三首映 10.12、莫斯科冰场与集市、GTA VI 与 AI agents、150 练习）。
- **Registry 150 条：** run.py `TOTAL exercises: 150`（A2 46 / B1 79 / B2 25；按页 10/18/18/18/18/18/12/38；按型 Completar 54 / Opción múltiple 55 / Emparejamiento 20 / Frases 12 / Transformación 4 / Parafrasear 4 / Redacción 1）；p8 compare 150/150；text.md 答案 1–150 齐全。三方一致。范文 89 词（独立数词，80–100 范围内）。

## §3 fix2 核实结果（round1 的 2 项 BLOCKING 逐项复核）

### 3-1 P1 LINEX（round1 B-1）—— 已修好，三重验证通过

- **(a) SVG 几何：** `<line x1="88" y1="1880" x2="1862.0" y2="1880" stroke-width="1.2">`，线框 y ∈ [1879.4, 1880.6]。gloss 行 2 `la misma ciudad.`（基线 1869.95，19pt Newsreader）实测 ink box (1439.5, 1855.95, 1586.25, 1870.45)：ink 底 1870.45，距线顶 1879.4 有 **8.95px 净空**（距线心 1880 为 9.55px，与 FIX2-LOG 一致）。上一行 gloss（基线 1844.3，ink 底 1849.3）无影响。下行：图片顶 y=1886，距线底 1880.6 有 **5.4px 净空**（与 FIX2-LOG 一致）。
- **(b) 低于 gloss 墨水底缘：** 见 (a)，线在 gloss ink 底之下 9.55px（线心计），非贴合、非擦碰。
- **(c) 裁图目检：** `crop-p1-gloss-line.png`（右栏 gloss 区）与 `crop-p1-line-full.png`（全宽线区）均可见：细线在 `la misma ciudad.` 下方留有明显白空，横贯整页、不碰任何文字；线下为照片/天气框/КОРОТКО 框，+12px 下移后无碰撞（gates 0 collisions 佐证）。
- **结论：B-1 已修好。** FIX2-LOG 的全部量测数字（ink 底 1870.45、9.55px、5.4px、iy 1886）本轮逐项复现。

### 3-2 P1 boxtitle（round1 B-2）—— 已修好

- 实测几何：标题词级切分 4 run，y=628，**24pt** bold（`О` x=1461.5 / `ЧЁМ` x=1486.2 / `ПИШУТ` x=1545.4 / `LOS MEDIOS` x=1662.7，Newsreader）；末 run `LOS MEDIOS` ink 右缘 **1826.45**；cream 框 (1439.5, 588.0, 422.5, 700.0)，右缘 1862.0 → **框内净空 35.55px**（与 FIX2-LOG 的预测 1826.5 / 35.5px 一致）。左起 1461.5（框左 +22px 缩进），左右均在框内。
- 目检：`crop-p1-boxtitle.png` 可见 `О ЧЁМ ПИШУТ　LOS MEDIOS` 完整在奶油框内，右缘留白清晰；与同页另两框标题同为 24pt。
- **结论：B-2 已修好。** boxtitle 工具 0 DEFECT 佐证。
- 附注：fix 字符串按位置 + print PDF pdftotext + text.md 词序验证（任务书提示的 scan_svg.py 固定字符串断言对词级切分 `<text>` 是假阴性，本轮未用它作结论依据）：print PDF P1 文本含 `О ЧЁМ ПИШУТ LOS MEDIOS`（单行提取）与 `la misma ciudad.`；text.md 词序一致。

### 3-3 FIX2-LOG 一致性

FIX2-LOG 的缺陷根因、修法（仅 content12.py：L68 27pt→24pt、L109 横线 1856→1880、下行 +12px：iy 1874→1886、f2 1874→1886、КОРОТКО 框 1874→1886、标题 1914→1926、byy 1944→1956、qy 2312→2324）、重渲染经过（锁 attempt 1 超时 90 分钟、attempt 2 取锁、内存 1171MB）、门禁数字、三产物 SHA 均与盘上产物及本轮复跑一致；无出入。text.md SHA 自 fix1 未变（`c6933ec0…a052`），确为零文本改动。

## §4 §3 diff adjudication：bad_removed=11 —— 假阳性，NOT blocking（独立再裁决）

- 现象：adjudicate_diff_A.py 报 11 条 BAD-REMOVED（`141. b — `、`142. a — `、`143. d — `、`144. c — `、`25. b — `、`28. a — `、`41. a — «`、`75. b — `、`76. d — `、`77. a — `、`78. c — `），bad_added=0；与 round1/fix2 的 11 条逐字相同。
- 独立证据（本轮重新量测，非复用 round1 结论）：
  - diff JSON（`diff-2026-w50-ru-es.json`）中 11 条确在 p8 `removed_strings` 里，removed 总数 671 / added 334 与 FIX2-LOG 一致。
  - 11 条碎片在 core P8 SVG 里各为独立 `<text>` 元素，其后同一基线紧跟续词：`141. b — ` + `дерби` + `— b`；`25. b — ` + `Парк` + `— b`；`28. a — ` + `Петербург` + `— a`；`41. a — «` + `Вечера` + `» — a`；`75. b — ` + `стрим`；`76. d — ` + `мем`；`77. a — ` + `саундтрек`；`78. c — ` + `агент`；`142./143./144.` 同理——确为 core 侧 wrap-split 的行头。
  - 本版对应行把完整钥匙留在同一行（diff `added_strings` 含 `141. b — derbi b`、`25. b — parque Gorki b`、`28. a — San Petersburgo a`、`41. a — «Veladas» a`、`75. b — stream b` 等），钥匙内容完整，只是换行位置不同。
  - 判词器代码已读：`KEY_PREFIX = ^\d+\.\s[A-Z]\s—\s?`（adjudicate_diff_A.py:27）只认大写选项字母，小写 a/b/c/d 必然落出 wrap-split 规则。
  - 权威钥匙比对 p8 compare **CLEAN 150/150**（本轮复跑），钥匙逐字节等同 core；text.md 附录答案 1–150 与题内 key 逐项一致（本轮通读核对）。
- 裁决：**假阳性，不 blocking。** 修复应在共享工具 adjudicate_diff_A.py（`KEY_PREFIX` → `[A-Za-z]`），不在本版。与 round1 §4-1 结论一致，但本轮证据全部重新量测。

## §5 P7 引文手工核验（AST/逐条，gates.py 该项为空跑）

8 条引文逐条核验（源页 + P7 附注 + 页码标签），方法：content7.py 的 quotes 列表（AST 级来源）→ text.md 按 `## Page N` 分页全文匹配 → print PDF P7 文本复核：

| # | 引文 | 源页 | P7 | 附注+页码标签 |
|---|---|---|---|---|
| Q1 | «Зенит» — первый после 16 туров | P1 ✓ | ✓ | El Zenit lidera: 34 puntos. (Страница 1) ✓ |
| Q2 | 10 декабря — день трёх премьер | P1 ✓ | ✓ | Tres estrenos en un día… (Страница 1) ✓ |
| Q3 | Самый длинный каток — в Коломенском | P2 ✓ | ✓ | La pista de Kolómenskoye mide 1,7 kilómetros. (Страница 2) ✓ |
| Q4 | «Ёлки 13» — тринадцатая часть главного новогоднего фильма страны | P3 ✓ | ✓ | Las películas de «Yolki» ya tienen 16 años. (Страница 3) ✓ |
| Q5 | Глушенков забил два гола | P4 ✓ | ✓ | El doblete de Glushenkov contra el CSKA. (Страница 4) ✓ |
| Q6 | Играть можно только на PS5 и Xbox | P5 ✓ | ✓ | Solo se puede jugar en consolas. (Страница 5) ✓ |
| Q7 | GigaChat 4 сам планирует работу | P6 ✓ | ✓ | La red neuronal trabaja sola. (Страница 6) ✓ |
| Q8 | 12 декабря — обычный рабочий день | P2 ✓ | ✓ | El sábado, a trabajar. (Страница 2) ✓ |

- 8/8 全部 2× + 附注 + 页码标签；8 条引文逐字见于 core text.md 对应源页（正文冻结，未改动）。
- 附注：pdftotext 按页提取时 Q1/Q8 的源页匹配曾因跨栏块顺序交错而误报失败，text.md（构建顺序）与 core 对照证实两句均在源页原文中，属提取顺序伪影、非内容问题。
- P7 卡目检：8 条引文 + 附注 + 页码标签全部在版，距预览框无压线（gates：max baseline 2372.67 < 2404）。

## §6 全版事实核查（独立复核）

- **星期/日期（`date -d`，Europe/Moscow）：** 4.12 周五 ✓、5.12 周六 ✓、6.12 周日 ✓（德比 6.12 17:00）、7.12 周一 ✓（刊期首日）、10.12 周四 ✓（ЧЕТВЕРГ, 10 ДЕКАБРЯ）、12.12 周六 ✓（День Конституции，工作日）、13.12 周日 ✓；16 轮 28–30.11 为周六–周一 ✓；17 轮表星期标签 Пт 04.12 / Сб 05.12 / Вс 06.12 全对 ✓；Masha 阅读文星期与日期全对（10.12 周四、11.12 周五、12.12 周六、13.12 周日）✓。
- **RPL 16 轮（外部信源抽查，sports.ru / championat.com）：** ЦСКА–«Зенит» 1:4（Глушенков 40'、81' 双响）✓；«Зенит» 34 分、37 球（联赛最多）、11 胜 1 平 4 负 ✓；«Динамо»–«Крылья» 0:0（57' Касерес 红牌，十人守平）、«Динамо» 33 分第二 ✓；«Рубин»–«Акрон» 3:0 ✓；«Балтика»–«Ахмат» 1:0 ✓；«Ростов»–«Краснодар» 1:1 ✓；«Локомотив»–«Динамо» Мх 2:1（赛季首个主场胜利）✓；«Оренбург»–«Родина» 1:2 ✓；8 场共 17 球与版内 7 场已定比分之和一致 ✓。«Факел»–«Спартак» 30.11 仍为 TO-FILL（按设计，7.12 填）。
- **AI 新闻（外部信源抽查）：** GigaChat 4 于 11 月 26 日 AI Journey 发布（多步任务、调用工具、1M 上下文、MIT 开源权重）✓；Яндекс Пин 11 月 24 日发布，19 990 ₽，录音 + 会议摘要 + «Действуй!» agent ✓；GTA VI 2026 年 11 月 19 日发售、仅 PS5/Xbox、无 PC 版 ✓。
- **图表/算术：** P6 练习数据 32+28+22+18=100 ✓；周 7–13.12：6 个工作日 + 1 个休息日（13 日）✓；«Зенит» 11×3+1=34 ✓；«Ёлки» 首部 2010 年 → 16 年 ✓；ex 83/84/85/86/87 key 与图表一致 ✓。
- **练习答案逐题复核：** text.md 全文通读，150 题 key 逐项对题面/原文/图表验算：编号连续 1–150；匹配题 25–28 / 39–42 / 57–60 / 75–78 / 141–144 的选项与 key 一致；动词变位（ex 34–38、61–64、72、89–91、97–100、106、109–112）性数/时态正确；诊所 4 项纠错正确（с + 造格、на каток 宾格、по + 与格、日期属格）；ex 120 用过去时 `было` 正确（德比 6.12 已赛，刊期 7.12 起）。无错 key。
- **ex 69 说明（非 blocking，见 §9 O-1）：** key B «Зима в сердце» 经外部信源核实为真（该曲确曾登顶 Яндекс Музыки топ-чарт），但答案不在本期正文/图表中推导；core round 3 已 flagged（R3-L2）、round 4 改题干为过去时 `была №1` 后关闭。本版为冻结 core 内容，不重开。
- **讲解层对照正文：** gloss 词（дерби、сеанс、базар、подарок、новелла、премьера、состав、саундтрек、бронировать、резюме、домашка、рецепт、поручить、экономить、благотворительный、единственная、отобраться、повелительное наклонение）均真实出现在正文里；西语注释与俄语词义一致；未发现讲解层引入正文外事实。
- **页脚/家具：** 8 页页脚 `Página N de 8` 齐全；band 副标题 7 处全为俄语（与 round1 一致）；masthead VOL.7 + 刊期 7–13.12.2026 ✓；无 VOL.6/5/4 残留（gates）。

## §7 逐页核对结果（8 张卡逐张目检）

- **P1：** 干净。头条、导读、17 轮、Quiz 1–10、天气、СЛОВО НЕДЕЛИ、КОРОТКО 俱全；Red Square 图 + credit；**round1 的两处 blocking 均已修好**（§3-1、§3-2）；页脚 `Página 1 de 8`。TO-FILL 3 处（设计状态，见 §8）。
- **P2：** 干净。词框 каток/ярмарка/подарок/сеанс 均在框内，gloss 单行无溢出；练习 11–28；rink 图 + credit；页脚 `Página 2 de 8`。
- **P3：** 干净。练习 29–46；中部右栏大片留白为 frozen core 版式（非缺陷）。页脚 `Página 3 de 8`。
- **P4：** 干净。16/17 轮表、football1912 图 + credit、练习 47–64；KHL 框在版；TO-FILL 3 处（设计状态）。页脚 `Página 4 de 8`。
- **P5：** 干净。练习 65–82；三框（GTA VI: КОРОТКО / ИИ-АГЕНТЫ НЕДЕЛИ / ПЕСНИ ДЕКАБРЯ）均在框内，无排名标记（ex 69 见 §6/§9 O-1）；按设计无图。页脚 `Página 5 de 8`。
- **P6：** 干净。图表标签 32%/28%/22%/18% 均在柱外、无遮盖；日历条 7–13 着色正确（12 淡绿、13 黄、7–11 浅色）；练习 83–100。页脚 `Página 6 de 8`。
- **P7：** 干净。读者信**恰为 1 封**（REPLACEMENT，非 addition）：编辑示例信逐字在版 + 西语披露逐字在版 + 承诺转 VOL.8；8 条引文全部 2×（见 §5）；Pushkin 肖像 + credit；练习 101–112；`СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.8)` band 在版。页脚 `Página 7 de 8`。
- **P8：** 干净。fix1 标题与右注记间隙清晰（gates 0 collisions）；练习 113–150；答案 1–150 四栏齐全（p8 compare CLEAN 150/150）；Morozko 插图 + 说明 + credit，与页脚无冲突；范文 89 词。页脚 `Página 8 de 8`。
- **.text.md 与 PDF 内容一致性：** 逐项抽查 11 个标志串（P1 头条、P8 B 式标题、P7 信、P7 西语披露、P8/P7 band 副标题、页脚、引文 Q1/Q8、model essay 标记）——PDF 全 11 项在版；text.md 10 项在版，缺 2 项为版式家具（P8 右注记、页脚），与 core text.md 同样缺失一致，属导出定义（正文 + 练习，不含家具），非缺陷；PDF 文本行首答案号 1–150 齐全；TO-FILL 两边各 8。

## §8 TO-FILL 8 处（按设计留空，非问题）

1. «Факел»–«Спартак» 30.11 比分（P1 段 1 + P4 段 2 + P4 16 轮表）。
2. 17 轮 4–6.12 全部 8 场比分 + 17 轮后积分榜（P1 段 2 + P4 结尾段）。
3. Гран-при决赛 10–13.12 结果（VOL.7 仅预告，结果进 VOL.8）。
4. «Ёлки 13» + «Щелкунчик» 10.12 票房/评论（VOL.7 仅预告，进 VOL.8）。
5. «Московские сезоны» 35 场地自 12.12——7.12 按 mos.ru 复核日期（次级信源冲突未决，见 §9 O-6）。
6. KHL 积分榜——全表复核（仅已核实的德比 1:5 + 赛程入版）。
7. 莫斯科天气预报 7–13.12（P1 天气框占位，7.12 查）。
8. «Город неравнодушных» 5–6.12 结果（P6 待 7.12 确认）。另 M4：7.12 填项 2 时 P1 副标题、ex 4、ex 55、ex 64 四处未来时改过去时（ex 64 key «начнётся» → «начался»），见 §9 O-5。

## §9 其他发现的问题（逐项分级）

### Blocking（0 项）
- 无。round1 的 2 项 blocking（B-1 LINEX、B-2 boxtitle）均已修好并独立证实（§3）。

### Minor（0 项）
- 无。

### Observation（7 项）
- **O-1 — ex 69 «№1 в чарте»答案不在本期推导：** key B «Зима в сердце» 为真（外部信源证实该曲确登顶 Яндекс Музыки топ-чарт），但本期正文/图表未给排名，读者无法从本期推出。core round 3 已 flag（R3-L2，低）、round 4 改题干为过去时后关闭；属冻结 core 内容、非 fan-out 缺陷，不重开、不 blocking。
- **O-2 — gates.py P7 引文检查空跑：** 正则 `[^»]+` 匹配不到含内层 `»` 的引文，该项显示 `0 quotes` 却 PASS。本轮已用正确解析独立验证 8/8 通过。建议修 gates.py 的引文正则（共享工具）。
- **O-3 — margins 底边 1px 出入：** round1 复跑 31.0，本轮与 FIX2-LOG 均为 32.0。PIL 舍入差，无门禁影响。
- **O-4 — P1 [BODY] OBSERVE `2026 ` +16.7px：** 与 core 同值，core 继承，非缺陷。
- **O-5 — M4 四处未来时待 7.12 改过去时：** P1 副标题、ex 4、ex 55、ex 64（key «начнётся» → «начался»），与 TO-FILL #2 同步做；属生产日计划，非本轮缺陷。
- **O-6 — R3-M1 «Московские сезоны»日期待 mos.ru 定夺：** 12.12–11.01 与 11.12–10.01 两说未决，7.12 按 mos.ru 定；若改期，P1/P2 正文 + ex 146 key 须同步改。属生产日计划，非本轮缺陷。
- **O-7 — check 脚本打印的 `CHECK rc=0` 不可信：** `FAIL` 标志在 `{ ... } | tee` 子 shell 里丢失，脚本实际以 rc=0 退出；本轮以 FAIL 行计数为准：**2 行 FAIL，实为同一 distinct FAIL（diff adjudication bad_removed=11）的 tee 回显**，已独立裁决为假阳性（§4）。

## 定稿结论

**定稿（零问题）。** fix2 的 2 项 P1 缺陷（LINEX 遮挡、`LOS MEDIOS` 超框）均已修好并经三重验证独立证实；gates.py 17/17 PASS；freeze 8/8、p8 150/150、occlusion 0 flags、boxtitle 0 DEFECT、spill 0/198、文字层 8/8、edge 0 TOUCH / 0 NEAR、P8 最小字号 9.75pt 全部复跑通过；§3 diff 的 bad_removed=11 独立再裁决为假阳性；P7 8 条引文手工核验全部 2×；全版事实独立复核通过（星期、RPL 比分、AI 新闻均经外部信源抽查证实）；8 张卡逐张目检干净；150 题答案逐题复核无错。**本版可定稿、可入仓。**TO-FILL 8 处按设计留空，7.12 生产日填（§8）。

本报告为独立校对（round2）：全部数字均为本轮独立复跑/实测，非转述 fix2 日志；fix2 宣称与 round1 遗留已逐项核实，结论如上。
