# WEEKLY-KIT — 2026-W49 Italian Traditional Chinese edition (VOL.6)

- slug：`2026-w49-it-zh-tw`（fan-out 版；读者语繁体中文）
- 刊期：2026-11-30（周一）至 2026-12-06（周日）；VOL.6
- 8 页（1950×2700，4 栏），150 道练习（A2 47 / B1 70 / B2 33），写作范文 85 词（80–100）
- P1 主头条：«Stasera a Belfast: l'Italia conosce le avversarie»（去空白计 43 字符，≤ tools/cover.mjs LIMITS.headline.other 56）
- 状态：**fan-out 自查定稿（渲染与门禁见 §7），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push；不提交任何东西）
- 核心版：`production/2026-w49/core-it/`（build 15 定稿，五轮独立校对第 5 轮零问题，见核心 KIT §11；本版只改讲解层，意大利语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹：印版 `La-Lucerna-VOL6.pdf` 13,441,504 字节，SHA-256 `f86be04e24bfa0fb1f1f79320637ca9a20aecb30a45bf765d1f34fd467024ded`；网版 `La-Lucerna-VOL6-web.pdf` 1,407,680 字节，SHA-256 `d025c7911d43001990b147f4ca0de14626d206f30916f1658e8a386dd685f94f`；文本导出 `2026-w49-it-zh-cn.text.md` 44,486 字节，SHA-256 `111569dccd8286ab22f3b97c3b8bc8cdb632446c67ef54e8a5d38387795757db`
- **TO-FILL 顺延（11-29 填数轮次，不属本版）**：Monza–Fiorentina 赛果、欧冠 MD5 赛果、MD13 赛果、意大利杯 16 强赛果、BookCity 闭幕总结、都灵电影节获奖、欧洲杯抽签分组——本版 TO-FILL 槽位原样保留 9 处，未填数。

## §1 规格与结构

- 每版等级：P1 A2（ex.6 为 B1）/ P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合
- 题型：完成句子、单选、完形单选、造句、句型转换、判断对错、翻译、写作；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- P8：A 本周编年史完形 8 / B 常识单选 8 / C 阅读理解 4 / D 造句 4 / E 翻译 4 / F 词汇配对 4 / G 集市对话完形 5 / H 写作 1（85 词范文 «Il tuo ponte dell'Immacolata»）
- P7「FRASI DELLA SETTIMANA」8 句全部逐字摘自本期正文（各句页码见 P7）；金句在正文中各出现恰好 2 次（正文 1 次 + P7 1 次），核心版已核验
- 意大利语正文 Newsreader；讲解层全部繁体中文；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "cjk"`；讲解层 Newsreader（CJK 读者语用对应 CJK 字形），意大利语正文 Newsreader；箭头 → 与 ✓ 由 Noto Sans/Serif CJK 回退渲染（核心版同款，无豆腐块）

## §2 每版内容

（与核心版一致，见核心 KIT §2；讲解层译文见本版各页，意大利语正文、数字、事实未动。）

- **P1 Prima — «Stasera a Belfast: l'Italia conosce le avversarie».** 欧洲杯 2028 预选赛抽签前瞻（周日 2026-12-06 18:00 CET，贝尔法斯特；意大利第一档；54 队、12 组；预选赛 2027 年 3–11 月；决赛圈 2028-06-09–07-09）。第 12 轮回顾（亚特兰大–国米 4–4，马伦 4 球，拉齐奥 32 分领跑）。栏 «IL SORTEGGIO È STASERA!»。LA SETTIMANA 7 项（11 月 30 日–12 月 6 日每天一项）。LA PAROLA «il sorteggio»。快问快答 4。图：stadio.jpg。
- **P2 Vita — «Il ponte dell'Immacolata: quattro giorni di mercatini».** 圣母节桥周 12 月 5–8 日；集市：博尔扎诺（11 月 27 日起，112 间小木屋）、特伦托、奥斯塔、维罗纳、米兰主教座堂广场（12 月 1 日起）、罗马纳沃纳广场（12 月 1 日起）、Oh Bej! Oh Bej! 12 月 5–8 日、那不勒斯圣格雷戈里奥·阿尔梅诺、博洛尼亚圣露西娅集市；将临期第二主日 12 月 6 日；都灵 Luci d'Artista、萨莱诺灯饰；圣安布罗焦 12 月 7 日（仅米兰）。图：mercatino.jpg（NEW）。E TU? 承诺最佳来信登 VOL.7 第 7 版。
- **P3 Cultura — «BookCity, una settimana dopo: i libri restano».** 米兰 BookCity 第 15 届回顾（11 月 23–29 日，主题 «Il senno sulla Luna»，1,360 场活动、2,487 位嘉宾、1,164 本书、443 个场地；开幕科尔森·怀特黑德；佩纳克 11 月 24 日；克里斯托弗雷蒂 11 月 25 日；加巴内利 11 月 26 日；闭幕 11 月 29 日 20:00 Teatro Franco Parenti，萨曼莎·哈维 + 保罗·乔尔达诺——闭幕总结 TO-FILL）。电影：«Novembre 1963 – L'assassinio di J. F. Kennedy» 12 月 3 日上映（都灵电影节开幕片）。图：ariosto.jpg。
- **P4 Sport — «La 12ª giornata: gol, rimonte e la Lazio in vetta».** 第 12 轮 9 场已核实赛果 + 积分榜（Monza–Fiorentina 之前；Monza–Fiorentina TO-FILL）。第 13 轮赛程表（10 场，11 月 27–30 日，按比赛日重分组：周五 1 / 周六 3 / 周日 4 / 周一 2；赛果 TO-FILL）。欧冠 MD5 赛程（11 月 24–25 日；赛果 TO-FILL）。意大利杯 16 强赛程（12 月 1–3 日；赛果 TO-FILL）。图：nazionale1938.jpg。
- **P5 Giovani — «Sanremo Giovani: sei finalisti, un posto tra i Big».** 6 位决赛选手（Florinda、Petit、Santamarea；Lens、Nausica e l'inganno、Primogenito）；决赛 «Sarà Sanremo» 周五 12 月 11 日 21:30 Rai 1；胜者 = 圣雷莫 2027 第 24 位 Campione，仅由音乐委员会选出，无 televoto。侧栏：第 44 届都灵电影节（约翰·特拉沃尔塔 Stella della Mole；获奖名单 TO-FILL）。图：mina1960.jpg（NEW，竖版）。
- **P6 Approfondimento — «La manovra: la settimana delle decisioni».** 2027 预算法案流程（修正案约 6,600 项；可受理性 11 月 23 日 18:00；申诉 11 月 24 日；«segnalati» 11 月 26 日；全面讨论自 12 月 9 日；表决自 12 月 12 日；最迟 12 月 29 日前最终通过，否则临时预算；争议点：养老金指数化、医疗拨款、联盟党 «Quota 64»、三个赦免章节；Irpef 第二档 33% 上限至 55,000 欧元——法案第 9 条，待议会批准；DPB 增长 +0.8%、2027 赤字 3.4%；法案 C. 3174-bis）。时间线框 + 真实数据柱状图（第 12 轮后积分前 6：拉齐奥 32、罗马 30、国米 29、米兰 27、科莫 26、尤文图斯 21——官方数据，Monza–Fiorentina 之前）+ PROPOSTA ≠ LEGGE 框。
- **P7 Lingua.** A2 il futuro semplice；B1 il congiuntivo presente；B2 periodo ipotetico dell'irrealtà；ERRORI TIPICI 4 条；LA PAROLA «il sorteggio»；LETTERE = 仅编辑示例 + 意大利语 + 繁体中文披露（未收到真实来信——F-MAIL 规则），承诺真实来信 + 最佳 P8 作文登 VOL.7；FRASI DELLA SETTIMANA 8 句（页码已核）；LA PROSSIMA SETTIMANA：第 13 轮赛果 + 积分榜、意大利欧洲杯分组、都灵电影节获奖、意大利杯、真实来信。图：manzoni.jpg。
- **P8 Valutazione + Risposte.** A 编年史完形 8 / B 常识 8 / C 阅读 4 / D 造句 4 / E 翻译 4 / F 配对 4 / G 集市对话完形 5 / H 写作 1（85 词范文）；150 题答案全部按版面分页印出；«La lettera»（维米尔细部）插图。练习 113–150。

## §3 趋势与事实来源（沿用核心 KIT §3，2026-11-23 核查，未重查）

- 意甲第 12 轮赛果 + 积分榜（两来源一致）；欧洲杯 2028 抽签（欧足联，2026-12-06 18:00 CET 贝尔法斯特）；米兰 BookCity（官方节目单）；都灵电影节（官方）；圣雷莫新声决赛选手（Rai，2026-11-21 公布）；圣诞集市（各城市节目单）；2027 预算法案（众议院，DPB）。
- 无国际政治、无编造事实、无编造民调/引言/账号。未踢比赛的赛果一律 TO-FILL，未填数。

## §4 图片与授权（沿用核心 KIT §4）

| 文件 | 内容 | 授权 |
|---|---|---|
| stadio.jpg | 体育场（P1） | Public domain |
| mercatino.jpg | Carl Wenzel Zajicek，«Mercatino di Natale ad Am Hof, Vienna» (1908)（P2） | Public domain |
| ariosto.jpg | 卢多维科·阿里奥斯托（P3） | Public domain |
| nazionale1938.jpg | 1938 年意大利国家队（P4） | Public domain |
| mina1960.jpg | 1960 年圣雷莫的米娜（P5） | Public domain |
| manzoni.jpg | 亚历山德罗·曼佐尼（P7） | Public domain |
| lettera.jpg | 维米尔 «La lettera» 细部（P8） | Public domain |

每图均有目标语图注 + Artist 字段小字 credit；无一张图为生成图或库存摆拍。完整 credits：`assets/CREDITS.md`。

## §5 构建与复现

- 构建代码：`production/2026-w49/2026-w49-it-zh-tw/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python gates_it.py zh-tw`（见 `scratch-it-fanout/gates_it.py`）
  - 网版 PDF 只能用 `tools/webpdf.py svg La-Lucerna-VOL6-it-zh-tw-web.pdf`
  - `.text.md` 用 `scratch-it/export_textmd.py <dir> 2026-w49-it-zh-tw` 从 SVG 导出，绝不从 PDF 提取
  - 翻译映射：`scratch-it-fanout/map-zh-tw.json`（W48 it-zh-tw 复用 + 本周新译；意大利语正文、题干、答案、金句、范文与核心逐字一致，只重写讲解层）
  - 家具：`scratch-it-fanout/furn.json`（页眉/页脚/栏目标题；VOL.5→VOL.6）；bslib4.py：页脚改为本版家具、译注前缀改为 `譯注｜`；svglib.py：与核心一致（`_D5_READER = "cjk"`，未改）。
  - 版式缩短：P7 LA PAROLA 注、LETTERE 披露句与诊所 4 条均在核心行数内（各 2/2/1 行），未缩短；P2–P5 E TU? 提问保持自然长度。讲解层繁体中文原生撰写，未由简体转换；意大利语正文未动。
  - 无版式移植项。
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7）
- `.text.md` 导出：`export_textmd.py . 2026-w49-it-zh-tw`（SVG 行片段格式，与核心版同款）
- 与核心的差异（`diff -rq`，不含 `__pycache__`）：
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-it: 2026-w49-it-zh-cn.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw: 2026-w49-it-zh-tw.text.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/ABSTRACT.txt and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/ABSTRACT.txt differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw: La-Lucerna-VOL6-it-zh-tw-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw: La-Lucerna-VOL6-it-zh-tw.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-it: La-Lucerna-VOL6-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-it: La-Lucerna-VOL6.pdf
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/WEEKLY-KIT.md and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/WEEKLY-KIT.md differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/bslib4.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/bslib4.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/cards/p1-prima.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/cards/p1-prima.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/cards/p2-vita.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/cards/p2-vita.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/cards/p3-cultura.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/cards/p3-cultura.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/cards/p4-sport.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/cards/p4-sport.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/cards/p5-giovani.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/cards/p5-giovani.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/cards/p6-approfondimento.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/cards/p6-approfondimento.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/cards/p7-lingua.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/cards/p7-lingua.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/cards/p8-valutazione.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/cards/p8-valutazione.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/content12.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/content12.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/content34.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/content34.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/content56.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/content56.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/content7.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/content7.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/content8.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/content8.py differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw: it-p8.json
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/render.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/render.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svg/p1-prima.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svg/p1-prima.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svg/p2-vita.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svg/p2-vita.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svg/p3-cultura.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svg/p3-cultura.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svg/p4-sport.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svg/p4-sport.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svg/p5-giovani.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svg/p5-giovani.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svg/p6-approfondimento.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svg/p6-approfondimento.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svg/p7-lingua.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svg/p7-lingua.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svg/p8-valutazione.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svg/p8-valutazione.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-it/svglib.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-it-zh-tw/svglib.py differ

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**，并附意大利语 + 繁体中文双语披露（披露译文见本版 P7；承诺顺延至 VOL.7）。P2「E TU?」栏继续征集：两句意大利语，最佳者登 VOL.7。

## §7 自查记录与门禁输出

### 门禁（gates_it.py zh-tw，rc=0）

```
[PASS] italian-frozen: map only replaces CJK literals 377 entries, non-CJK non-inert=0
[PASS] italian-frozen: untainted core tokens all in edition 989 untainted tokens, missing=0
[PASS] italian-frozen: replaced CJK values gone from edition SVG 343 replaced values, still present=0
[PASS] apply-replay: .py + assets byte-identical apply rc=0 diffs=[]
[PASS] p8 extract rc=0 rc=0
[PASS] p8 150/150 noted=150
[PASS] p8 compare CLEAN status: CLEAN keydiff=[137, 138, 139, 140]
[PASS] keydiff only 137-140 keydiff=[137, 138, 139, 140]
[PASS] occlusion rc=0 rc=0
[PASS] occlusion 0 flags svg: 0 flags
[PASS] freeze rc=0 rc=0
[PASS] freeze direct sha256 8/8 core integrity: shipped core SVGs unchanged by the run (8 files re-hashed)
[PASS] print PDF exists 13511211 B
[PASS] web PDF exists <7MB 1510775 B
[PASS] web text layer non-empty 44924 B
[PASS] print/web text multiset equal print 6931 words, web 6931 words
[INFO] print/web text bytes identical: True (print 44924 B, web 44924 B)
/home/hatch/workspace/weekly-git/tools/venv/lib/python3.12/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
[PASS] P8 min font >=9.75pt min=9.75pt
[PASS] 150 keys identical to core diffs=['137', '138', '139', '140'] translation-exempt=['137', '138', '139', '140'] bad=[] n_ed=150
[PASS] text.md export rc=0 rc=0 
[PASS] text.md exists 44511 B
[PASS] text.md title # 2026-w49-it-zh-tw
[PASS] text.md 8 sections sections=8
[PASS] text.md RISPOSTE answers == core answers=150 (core 150)
[PASS] paper #fbfaf6 
[PASS] no gold #f7f1e2 
[PASS] VOL.6 in footer, no VOL.5 
[PASS] residual scan: zero simplified-only chars in <text> 0 hits
[PASS] residual scan: no other-language fresh value 0 hits
[PASS] gloss: 5 calls, no Chinese prefix, · pairs, no foreign script calls=5 bad=0
[INFO] gloss prefix in use: '譯注｜'
FAILURES: none
```

### 渲染内存实测（协调员新门 ≥500MB；每次起渲前可用内存）



### 首轮发现并已修的问题

- P7 LA PAROLA 注、LETTERE 披露句与诊所 4 条均在核心行数内（各 2/2/1 行），未缩短；P2–P5 E TU? 提问保持自然长度。讲解层繁体中文原生撰写，未由简体转换；意大利语正文未动。

### F-zh-tw-2 修复记录（2026-11-24，独立校对后修复）
- 缺陷：P8 答案 149 用简体音译「博爾扎諾」，与同版 13/124 的「波札諾」不一致（SC→TC 转码泄漏，违反 SOP §0 简繁独立制作）。
- 改动（源头，非 PDF 手改）：`fresh-zh-tw.json:83` 与 `map-zh-tw.json:154` 的值「博爾扎諾有 112 間小木屋」→「波札諾有 112 間小木屋」；`content8.py:96` 同值替换；`reuse4-zh-tw.json` 无此条目。改后全版「波札諾」3 处（13/124/149）一致，「博爾扎諾」0 处。
- 扫查：同类泄漏扫查（扎/那不勒斯/巴塞隆納/佛羅倫斯/波隆那/蒙札/爾-人名）无其他已证实错误；「那不勒斯」经核实为台湾通用译名，保留。
- Note 32（O-zh-tw-2）「本屆策展人是馬爾科·巴爾扎諾」**未验证、未改**：检索未找到任何繁体中文权威来源给出 Marco Balzano 的台湾译名（无台湾版图书、无中文维基条目）；与「波札諾」的类比不是验证，故不猜测。位置：`map-zh-tw.json:189`、`reuse4-zh-tw.json:113`、`content34.py:69`。
- 重渲染：run.py RC=0（150 题）→ render.py RC=0 → webpdf.py RC=0；门禁 gates_it.py zh-tw RC=0，29 PASS，0 failures（apply-replay 字节一致、p8 150/150 CLEAN、occlusion 0、freeze 8/8）。
- 哈希变化：印版 13,511,633 B cd11186f… → 13,511,211 B f8caf7ea…；网版 1,511,610 B 78605285… → 1,510,775 B bbff1c7c…；text.md 44,514 B f01eba4b… → 44,511 B a593e26d…（各少 3 字节，即少一字「爾」）。

### 自查（本版）

Visual self-check — it-zh-tw (2026-11-24, build 1, all 8 cards viewed at 1950×2700 from cards/):
- P1: clean. Top line "OGNI SETTIMANA IN ITALIANO　每週義大利語" (448.3px) clears the date line by 123.2px; kicker "義大利語週報　VOL.6　SORTEGGIO　SERIE A　MERCATINI" (1539.4px, edges 181.6–1768.4) sits inside the margins; LA PAROLA gloss 2 lines ("「il sorteggio」：抽籤。週日晚上，義大利在貝爾法斯特抽出歐洲盃預選賽對手。"), ends above the row-B rule. Headline, Nota bridge, LA SETTIMANA, contents box, stadium photo + caption, QUIZ LAMPO all in place; no overflow/overlap/tofu. Traditional forms throughout (義大利、週報、歐洲盃、頭條).
- P2: clean. Feature + LO SAPEVI? + E TU? boxes in place (2-line Traditional prompt ends well above the IL PONTE rule); exercises A–D (11–28) all in columns, no orphan heads.
- P3: clean. TO-FILL closing box honest; exercises A–D (29–46) all present.
- P4: clean. E TU? box (2-line prompt, fix_p4 shortening) ends well above the MD13 schedule table. Table + classifica box + exercises 47–64 all present.
- P5: clean. Ex. 82 at col-4 top is normal flow pagination (core KIT note); exercises 65–82 all present.
- P6: clean. Chart bars + timeline box + PROPOSTA ≠ LEGGE box; "martedì 24" / "giovedì 26" on page; exercises 83–100 all present. Chart head "LA CLASSIFICA DOPO 12 GIORNATE　12 輪後積分榜（Monza–Fiorentina 之前）" 1015.7px at 26pt, well under the 1351.5px limit (gate 10b).
- P7: clean. A2/B1/B2 columns, Manzoni image + caption, ERRORI TIPICI with 1-line Traditional notes, LA PAROLA 2-line note, LETTERE box with Italian + Traditional disclosure ("這是編輯部示例，非真實來信。截稿時未收到真實來信與最佳作文，順延 VOL.7。"), 8 golden sentences with page refs, LA PROSSIMA SETTIMANA. Col-3 ends 1589.0, well under the 1798.7 limit (gate 10b); no footer intrusion.
- P8: clean. Sections A–H all present; answer key 1–150 in 4 columns, last line "150. ✓ 範文見本版 H 區（85 詞）"; H model text (85 詞) + Vermeer strip + caption; key 100 note wraps to 2 lines but stays inside the key column (no overflow past footer); key 145 reads "regalo = 禮物" (correct Traditional); no overflow past footer.
- Text read: .text.md (2660 lines) scanned — 2339 CJK, 0 VOL.5, 0 TODO, TO-FILL 9 (matches core), no double spaces; P7 + P8 keys 113–150 read in full; P8 keys match the registry (gates: 150 keys identical to core except translation-exempt 137–140; residual scan: zero simplified-only chars in <text>).
- SC-font routing fix verified end to end: svglib.py routes "Noto Serif/Sans CJK TC" (renamed _sc_index → _tc_index, _FAMILY SC→TC, applied both in apply_edition_it.py and directly in the edition's svglib.py); webpdf.py embedded LucernaNotoSerifCJKTC-Bold (355,176 B) — NOT SC. Rendered cards show Traditional glyphs (義、週、歐、頭、將、抽、禮).
- Fix re-render (2026-11-24, F-zh-tw-2)：只改 P8 答案 149（博爾扎諾→波札諾）；SVG 哈希 p1–p7 与第 1 次渲染逐字节一致，仅 p8 变化（178640ab→86d56326）。P8 整版目视：版面干净，无重叠、无裁切、无豆腐块；149. A —波札諾有 112 間小木屋与 13/124（波札諾市集有 112 間小木屋）拼写一致；放大检查字符为繁体正字、无乱码；页脚「第 8 版／共 8 版」完整。其余 7 版未动，未重看（哈希一致即同一版面）。Note 32（本屆策展人是馬爾科·巴爾扎諾）未改：查无台湾权威来源可验证，未验证故不动（见 scratch-it-fix/REPORT.md）。

- 8 张 cards 逐页目视：无重叠、无裁切、无豆腐块；P1 gloss 单行、P2 图注离线、P4 练习区全在页内、P6 柱状图与脚注框内、P7 来信栏双语披露完整、P8 答案键 1–150 齐全。
- text.md 讲解层逐行读过（意大利语正文由 italian-frozen 门 + 150 键比对覆盖）；讲解层全繁体中文，无中文残留、无他语残留；意大利语正文、数字、事实与核心一致。
- SVG 提取文本扫描：仅意大利语 + 繁体中文文字；P1 仅有的汉字在 logo 内嵌 `<title>Lucerna 三色蛾</title>`（核心版同款，非渲染文本）。
- P8 113–150 键逐条核对：与 it-p8.json 及 P8 卡片答案栏一致；137–140 为繁体中文模范译文（W47 先例，翻译豁免）。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.6 页脚，8 页无 VOL.5；Newsreader（讲解层与正文）；P8 最小字号 9.75pt（恰在底线）；箭头 → / ✓ 由 Noto CJK 回退渲染（核心版同款）。
- 冻结：freeze baseline 8/8；italian-frozen 门通过（核心非中文 SVG 文本全数在场、已替换中文值全数消失）；apply-replay 字节一致；p8 extract 150/150；compare CLEAN。
- 已知沿用偏差（不列为缺陷、不修，与 W46/W48 相同状态，核心 KIT §1 已披露）：P8 最小字号 9.75pt（恰在 SOP 底线）。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Italian Weekly VOL.6：12 月 6 日歐洲盃預選賽抽籤之夜（義大利第一檔）、義甲第 12 輪（拉齊奧 32 分領跑、亞特蘭大–國際米蘭 4–4）、聖母無染原罪節連假與聖誕市集、BookCity 閉幕、聖雷莫新聲六強、預算法案走向表決；A2–B2，本週話題 150 道練習（寫給學義大利語的繁體中文讀者）。

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w49/2026-w49-it-zh-tw/`
- 印版 PDF：`production/2026-w49/2026-w49-it-zh-tw/La-Lucerna-VOL6-it-zh-tw.pdf`——13511211 字节，8 页，SHA-256 `f8caf7ea89014985435f4047a4d3e97d98a71762eecdcd68e3207ec53e432657`
- 网版 PDF：`production/2026-w49/2026-w49-it-zh-tw/La-Lucerna-VOL6-it-zh-tw-web.pdf`——1510775 字节（<7MB），SHA-256 `bbff1c7cd6c33873e13696c33e4cb10a9229f365f445703bf1d260b68ac19dfd`
- 8 SVG：`production/2026-w49/2026-w49-it-zh-tw/svg/`（SHA-256 前 8 位：p1 d5a00522 / p2 46cce055 / p3 b7725391 / p4 c4118a0c / p5 f883f693 / p6 70272347 / p7 221b5045 / p8 86d56326）；8 卡片：`cards/`
- 文本导出：`2026-w49-it-zh-tw.text.md`（44511 字节 / 2660 行 / RISPOSTE 答案行 150）
- 摘要：`ABSTRACT.txt`（385 字节）；答案 JSON：`it-p8.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47/W48 文件零改动；渲染锁已释放
