# WEEKLY-KIT — 2026-W48 fr-ja（フランス語 × 日本語読者）

## 一、版次

- 目标语：法语（fr）；读者母语：日语（ja）。VOL.5，刊期 2026-11-23（周一）至 2026-11-29（周日）。
- 目录：`~/workspace/weekly-git/production/2026-w48/2026-w48-fr-ja/`
- 印刷 PDF：`La-Lucerna-VOL5-fr-ja.pdf`，20,301,942 B，SHA-256 `0a7c8fe3436fa0db8bdc6e786f8cf7a7382999ef9e3b6b4f70ea9dbd9d894f19`
- 网页 PDF：`La-Lucerna-VOL5-fr-ja-web.pdf`，2,079,801 B，SHA-256 `8b5e7cbe06e2da9b77afe6e1f4f7edc068c59a3c9a8a5262e85703a944dde3f2`（真实文字层 50,130 B）
- 文本导出：`2026-w48-fr-ja.text.md`，49,744 B，SHA-256 `2bb95479ebd91880b4e35dfdbb97f777c5ebbef62fe501937a89b043d30e464c`，41,288 字符，549 条目，150 道练习。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42）；A2 53 / B1 75 / B2 22；134 个等级徽章。
- 渲染内存：抢锁时可用 835MB（`fanout-fr-ja pid=69318 2026-11-17T02:44:01Z avail=835MB`），≥500MB 门通过；render.py rc=0，webpdf.py rc=0。
- 构建：run1 一次通过，零溢出、零修复轮次（本版无 run2）。

## 二、内容

- 法语正文、题目、答案键、数字、事实、日期一字未改（与 core-fr 一致，keys_check 150/150 逐题复核通过）。
- 讲解层全部日语原生重写：词汇框译注（「解説 —」）、Notes（「文法 |」「シャオモの注 |」）、P7 语言栏、练习说明、P8 答案注记、刊头配对徽章与页脚标注。
- 刊头：`フランス語週刊　VOL.5　ブルー軍団とブラックフライデー週間`；页脚：`Le Lucerna　フランス語週刊 VOL.5　本文はフランス語　解説は日本語`。
- 字体：`_D5_READER = "cjk"`；日文无豆腐块，假名/汉字渲染完整。
- F-MAIL：沿用核心版编辑部示例信 + 延期披露，译成日语；未编造新来信，未查邮箱。
- ABSTRACT.txt（一行、日语、无 ASCII 双引号，142 字）：
  > ブルー軍団がネイションズリーグ準々決勝に進出、トリノ決勝は11月22日日曜に終了、ブラックフライデーは11月27日、ストラスブールのクリスマスマーケットが開幕、上院が社会保障予算を採決：日本語読者のためのフランス語週刊——練習問題150題、A2〜B2、2026年11月23日〜29日。

## 三、W47 承诺兑现

- W47 fr-ja 的翻译复用 197 键（逐键比对 core expl，一字未动）；132 键全新翻译（116 变 + 16 新），fresh_ja.py 已核验（缺 0、多 0）。
- 复用值 VOL 陷阱：已逐值检查，无 W47 残留 VOL 号/日期；`chart_note` 日语版不含 VOL 号，安全复用；`n_cloze3` 为变键，新译指向 VOL.6。
- P8 答案注记：24 条复用注记已按 W48 长度重写（OVERRIDE_JA 24 条，均为 n_* 注记缩短；chart_note 日语版不含 VOL 号，安全复用，不在 override 内）。

## 四、构建与复现

- 构建器：`scratch-fanout-fr/build_expl.py ja`（tools/venv/bin/python）：载入 W47 core expl、W48 core expl、W47 fr-ja expl、fresh_ja.py；断言全覆盖、日语无简体中文残留；复制 core `*.py` + `assets/`；按 W48 键序写 expl.py；打 `_D5_READER = "cjk"` 补丁与 render.py 补丁；写 ABSTRACT.txt；py-compile。
- 翻译文件：`scratch-fanout-fr/fresh_ja.py`（FRESH_JA 132、ABSTRACT_JA、HEADER_JA、OVERRIDE_JA 24、PATCHES_JA 1：head_lire 25→23）。
- 导出：`scratch-fanout-fr/export_lang.py`（W48_BUILD_DIR / W48_OUT_MD / W48_LANG=ja），含 P7 Doré 插图 stub-insert 修复。
- 门禁：`scratch-fanout-fr/gates.py ja`。
- expl.py：329 键；197 复用 + 132 新译；CJK 字符（除 U+3000 外）全为日文；U+3000 计 9。
- fix-xmlspace：本版构建时已自动应用（build_expl.py 给 svglib.py 的混合字体 `<text>` 加 `xml:space="preserve"`；模板级缺陷，core-fr 本身 129 处，拉丁六版各 ~25 处待协调员定重建顺序；本版与 ru 一样自带修复）。

## 五、实测门禁输出（gates.py ja，2026-11-17，全 PASS）

- head_check：ja-run1.log PASS（exit 0，零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE）。
- P8：extract 121 注记 how=joined；compare CLEAN，keydiff=[150]。
- occlusion_audit：0 flags（真实审计，非 --selftest）。
- freeze baseline：8/8（Pillow 13.0.0 / FreeType 2.14.3）。
- freeze diff：新增 CJK 2589 字（日文讲解层本身，预期）；gates.py 的 freeze_diff_cjk 检查已按读者语分流（见 §六）。
- check_mcq：PASS（45 个题体、1505 渲染行，0 缺陷、0 未定位）。
- boxtitle：41 titles，395 body lines，0 DEFECT，0 OBSERVE，0 marginal。
- spill：33 boxes，111 candidates，0 SPILL，111 OBSERVE。
- census_quotes：PASS。
- 文字层：print/web 默认 50,130/50,130 B、布局 104,533/104,533 B，词级多重集完全相同。
- P8 最小字号：11.62pt（n=829）≥ 9.75pt。
- pdf_edge_scan：PASS；§1.1：paper / no-gold / no-middot / VOL.5 均 PASS。
- keys_150：PASS（150 题逐题与核心版一致）。
- SVG 哈希（freeze json，前 12 位）：p1 `3bcd236275da`，p2 `01a7f1eae6d0`，p3 `fde10ec80241`，p4 `5f33a0a99345`，p5 `acbd53d89a8c`，p6 `3919feb5e7bd`，p7 `185bb2bbc36b`，p8 `7814ddae133a`。
- run1 日志：P2 col3 1389.75；P7 B1 flow 851.49（Doré 槽 867.49）；P8 battery flow 1484.52；P8 keys flow 2106.15（Hiroshige 图已放置）。

## 六、构建过程 fix 记录

- run1 一次通过：零 HEAD TOO WIDE、零 occlusion flags、零 boxtitle/spill 缺陷。P1 副标题「フランス語週刊　VOL.5　ブルー軍団とブラックフライデー週間」与导读条「準々決勝　日曜はトリノ決勝」宽度均在限内；P7 披露段一次 fits（日语较紧凑，未触发 +2.60px 外溢模式）；P8 keys 流 2106.15，Hiroshige 图直接放置。
- gates.py 工具修复（2026-11-17，本版触发）：freeze_diff_cjk 检查原先只允许新增 U+3000（拉丁版规则），日语版新增 2589 日文字符被误判 FAIL。已改为按读者语分流：ja 须新增平假名/片假名（正向证据），ko 须新增谚文，zh-tw 须新增繁体特有字（80 字集，码点已核实）；拉丁/ru 沿用仅 U+3000。附注：简中串若原样漏入，与核心相同、本就不会出现在 diff 里，防漏靠 fresh 文件核验 + 全文自读，不靠此检查。修复后 gates.py ja 全 PASS；ko/zh-tw 构建时自动适用。

## 七、目视（8 卡全检，零问题）

- P1：副标题在页内，导读条与头条无重叠；「解説 — un quart de finale 準々決勝　brader 安く売りさばく…」空格正常；Atget 图 + 图注在。
- P2：日期表「11月23日月曜日：ブラックウィーク開始」空格正常；「解説 — la Black Week…」空格正常；Bruegel 图在。
- P3：「LES MOTS DE NOËL　クリスマス」 fits；「un sapin — モミの木、クリスマスツリー」 fits；「解説 — un vin chaud ホットワイン…」空格正常；大教堂图在。
- P4：评论员框「« Allez ! » — がんばれ！　« Quelle action ! » — すごいプレー！」空格正常；「À SUIVRE　つづく」 fits；「LES PHRASES DU COMMENTATEUR」无溢出。
- P5：「解説 — une remise 値引き…」空格正常；Méliès 图在；「新しいものを買うか、古いものを直すか。ブラックフライデーの割引は本当にお得？」fits。
- P6：「examiner → examine, voter → vote, changer → change」箭头后空格已恢复（fix-xmlspace 在日语版亦生效）；「注 | prévu 予定　réaliser 実行する。」空格正常；时刻表「LE CALENDRIER　カレンダー（水曜に採決）」fits。
- P7：「BOÎTE À OUTILS　道具箱」 fits；「réduire → a réduit」空格正常；诊所标题「CLINIQUE DES ERREURS　誤り」 fits；披露段在框内；Doré 图在；「LA SEMAINE PROCHAINE　来週　VOL.6」fits。
- P8：页眉标题「EXERCICES & RÉPONSES　練習問題と解答」与「Le Lucerna」间隙明确；Hiroshige 图在；答案区完整（「108. Le Black Friday a lieu vendredi 27 novembre.（事実：ブラックフライデーは27日、26日ではない）」空格正常）。
- 冻结事实完好：P1 导读条 "Dimanche, la finale de Turin."；P7 A2 例句 "Vendredi, nous allons visiter le marché de Strasbourg"；Q16 "Jeudi, nous (visiter) Strasbourg" 原样。

## 八、全文自读（2026-w48-fr-ja.text.md 全文，零问题）

- 日语自然正确，无简体中文残留，无另一母语讲解残留；法语正文与核心一致。
- P8 答案注记尾字母（如 "22. a（remise=値引き a）"）为既定匹配题记法，与核心一致。
- F-MAIL 为编辑部示例 + 披露的日文版，无编造来信。
