NOT FINAL — W52 nl-ru (荷兰语目标 × 俄语读者) 独立校对 round 1，2026-12-15。
只读校对，未改版面/源码；报告为唯一写入。构建方报告按派单所述已丢失，按磁盘现状整轮校。

## 阻断问题（必须修后整轮重校）

### F1. cards/、print PDF、web PDF 全部是 core-nl 中文版拷贝，不是俄语版
- `De-Lucerna-VOL9.pdf` 与 `core-nl/De-Lucerna-VOL9.pdf` 逐字节相同
  （SHA bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe，2,245,521 B）；
  `De-Lucerna-VOL9-web.pdf` 与 core 同样逐字节相同
  （fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507，833,579 B）。
- 8 张 cards/*.png 与 core-nl/cards/ 逐张 md5 相同。
- pdftotext print == web（50,427 B，逐字节相同），但正文是中文讲解：
  「荷兰语周报」出现 9 次，「НИДЕРЛАНДСКИЙ」0 次。pdffonts web 只有
  Newsreader / Noto Sans+Serif CJK SC / UnifrakturMaguntia，无俄语讲解字体面。
- svg/ 8 页则是俄语版（23:54 生成，卡/PDF 时间戳 22:03 为拷贝时刻）。
  即俄语 SVG 从未渲染成卡/PDF。派单四 SHA 中 print/web 两项与磁盘一致，
  但它们核的是 core 中文版文件，不能作为本版交付 SHA。
- 修法：由俄语 svg/ 重渲 8 卡 + print PDF，tools/webpdf.py 出 web PDF 并压 q80，
  复验 pdftotext print==web 且为俄语讲解、pdffonts、渲染差，再报新四 SHA。

### F2. WEEKLY-KIT.md 是 core-nl KIT 的逐字节拷贝，未写本版
- 与 core-nl/WEEKLY-KIT.md md5 相同（58dd5e204584d9553b84a6a74e764ed9，105 行）：
  首行仍是「W52 core-nl … explanation layer Chinese」，四 SHA 是 core 的
  text 0d6a1943…/49,537 B、ABSTRACT 93bce397…/506 B，与本版
  text b0365029…/60,228 B、ABSTRACT a1f12ffe…/835 B 不符；
  无本版渲染/门结果、band sub 实测、俄语字体说明。SYNC-LOG 引「see WEEKLY-KIT」
  的 band 实测在 KIT 里不存在。
- KIT 内计数本身实测无误（见下「已核」），但须补写本版 KIT 后再校。

### F3. P6 图表俄语注缩短丢来源限定
- 荷语 cap：`(bron: NPO Radio 2, top 10 van 7 december)`；
  俄语：`(источник: NPO Radio 2)`，丢「top 10 van 7 december」。
  应为如 `(источник: NPO Radio 2, десятка от 7 декабря)`。
  （core 中文注同样缩短，但俄语对荷语逐句校仍属丢限定。）

### F4. P7 金句 F1 俄译丢两项列举
- 荷语：`zoals sterretjes, knalerwten, trektouwtjes en kleine fonteintjes`；
  俄语：`например бенгальские огни и хлопушки`，丢 trektouwtjes 与
  kleine fonteintjes。金句译文应列全四项。

### F5. P7 读者园地俄语丢「beste pagina-8-teksten」
- 荷语：`nog geen echte brieven of beste pagina-8-teksten binnen`；
  俄语：`Настоящих писем к сдаче номера не поступило`，只剩来信，
  丢「最佳第 8 版文本」。应补如 `ни настоящих писем, ни лучших текстов со с. 8`。

### F6. P7 本周词俄语缩短丢主持人/筹款限定
- 荷语：`de glazen radiostudio van Serious Request, waar dj's een week
  radio maken voor een goed doel`；
  俄语：`студия Serious Request на неделю благотворительного эфира`，
  丢 dj's 一周做广播、为公益目的的具体限定（благотворительного 只剩形容词）。
  应补全，如 `где диджеи неделю ведут эфир ради благотворительности`。

### F7. text.md 残留英文讲解行，与 SVG 俄语不一致
- text.md:1105 `A short note with every answer ✓ marks the model-text task`；
  SVG P8 为俄语 `Краткое пояснение к каждому ответу ✓ — задание с образцом текста`。
  导出桩未随俄语版更新，text.md 是读者面正文，须改俄语并重导出（text SHA 随之变）。

## 已核无误（整轮）

- 四 SHA 复算：text b03650297ed2f264d4228c1964e6247f42a1a202796ebca92e21ca623de26404
  60,228 B ✓；ABSTRACT a1f12ffeca98570e39c7d6bd2a50f7729ed97af0494d5d473f4afaee578284d8
  835 B ✓；print/web 与派单一致但为 core 文件（F1）。
- ABSTRACT：俄语单行（+尾换行）、无 ASCII 双引号，含刊名 De Lucerna VOL.9、
  目标语名、A2–B2、150 题，主题事实（24/25 Dec、Jolene 98→10、6:5、Thialf、
  Winter Efteling、烟花禁令）与正文一致；人称 учите 与全版 вы 一致。
- 荷语冻结：SVG 拉丁 token 新增类型 0（freeze diff 新增 Latin 181 串全为
  run 切分碎片）；TO-FILL 9（P1×2、P2×1、P3×1、P4×3、P6×1、P7×1，text.md 亦 9）；
  首行 `# De Lucerna · VOL.9 — 21–27 December 2026`，刊别俄语、VOL.9、主题
  RADIO TOP 2000 齐；assets 9 文件与 core 逐字节同（sha256 前 12 位逐一对上）。
- 150 题：scratch 副本重跑 dump_reg（未在版目录跑），TOTAL 150，
  A2 47 / B1 71 / B2 32，页分布 10/18/18/18/18/18/12/38，
  题型 64/45/8/7/8/13/4/1，范文 92 词——与 KIT 计数一致；
  与 core 登记表逐题比：页/级别 150/150 同，keydiff 仅 [137, 138, 150]
  （俄语翻译/写作键，合规），139/140 俄语题干、荷语键冻结。
  答案逐题对题面/正文复核（含 43–46、83–87 算术、P8 113–150），无错键；
  P8 note-set 150/150。
- 俄语逐句对荷语（讲解、桥接、家具、band sub、指令、答案注、金句、ABSTRACT）：
  除 F3–F6 外无误译/添事实/时态错；日期星期以 TZ=Europe/Amsterdam date -d
  复核（21 Mon、24 Thu、25 Fri、26 Sat、27 Sun、28 Mon、31 Thu；
  3 Jan Sun、4 Jan Mon、8 Jan Fri、28 Feb Sun；7/14 Mon、15 Tue、18 Fri、20 Sun）。
  人称全版 вы（ты/тебя/твой 0 次；Прочитайте/Заполните/Пришлите/Присылайте 一致）。
  text.md CJK 汉字 0。
- 8 页目检：以俄语 svg/ 自渲 scratch 卡逐页看（版目录 cards 为中文拷贝，见 F1）：
  徽标、页脚行（Страница N из 8）、band sub 右缘、盒右缘均无重叠/溢出；
  图与图注相符。俄语 serif 词距：同基线相邻 run 墨迹间隙全页最小 3.18 px
  （P8 13.5px 字号，正常空格宽），无塌陷；西里尔 serif 实际字面为
  Noto Serif CJK SC（517 个 P8 答案 run），量宽与渲染同面。
- 自跑门：occlusion_audit selftest OK、0 flags、NEW vs core 0；
  boxtitle_check 25 titles / 301 body lines、0 DEFECT / 0 OBSERVE；
  spill_sweep 26 boxes、0 SPILL / 72 OBSERVE；
  p8 compare CLEAN（150=150，keydiff [137, 138]）；
  freeze diff 新增 CJK 9（全 U+3000）、新增 Latin 181（切分碎片）；
  pdftotext print==web 50,427 B（但内容为中文，F1）；两 PDF 均 8 页 1462.5×2025 pt。
  freeze baseline 因 CPU 争用 240 s 超时未出结论（core 完整性另以登记表
  scratch 重跑 + diff 侧证），修复轮须补跑。

## 结论
NOT FINAL。F1/F2 为交付物级阻断（俄语版从未渲染、KIT 未写），F3–F7 为文本问题。
修复后须整轮重校（新卡目检、新四 SHA、pdftotext/pdffonts、KIT 对账）。
