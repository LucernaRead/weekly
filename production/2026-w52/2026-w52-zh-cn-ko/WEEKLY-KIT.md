# WEEKLY-KIT — 2026-w52-zh-cn-ko（VOL.9，2026-12-21–27）

简体中文正文冻结（core-zh-cn FINAL r4）+ 韩语讲解原生重写。
状态：builder 完成 + 自校 round 1（proofread-round1.md），待独立校对；
未 insert/commit/push。

## 计数（本版实测）
- 8 页，150 题；by page 10/18/18/18/18/18/12/38；
  levels A2 59 / B1 65 / B2 26；by type 完成句子 69 / 单选 49 /
  词汇配对 20 / 完形单选 11 / 写作 1；写作模型 142 字。
- run.py TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE。
- 键抽核 Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、Q122=B。
- TO-FILL 9 处逐字保留（源与 text.md 各恰 9 次）：
  1 入园客流（2026-12-28）、2 冰雪奇缘主题区名称/开放状态（2026-12-27）、
  3 星光大赏获奖名单/红毯（2026-12-21）、4 贺岁档截至 12-27 票房（2026-12-28）、
  5 CBA 赛果/对阵（2026-12-28）、6 PMGC/PGC 冠军（2026-12-21）、
  7 考研考后反应（2026-12-21）、8 跨年晚会嘉宾（2026-12-31）、
  9 真实来信/第 8 版最佳作文（2026-12-28）。

## 门结果（实测）
- freeze baseline：核心副本重跑 8/8 SVG byte-identical，核心 SVG 未变。
- freeze diff vs core：新增 CJK 3304 字（唯一 328）逐字裁定全部谚文、
  非谚文 0；新增 Latin 169 串全为碎片（题号键前缀/p. N/CBA·AI·S2·VOL.10/병음 재분절），
  无未译英文句（Photo 署名保留英文）。
- p8 compare：core 150 noted / edition 150 noted，CLEAN，
  missing=[] extra_count=0 uncertain=[] keydiff=[]。
- occlusion_audit：0 flags（selftest 通过）。
- boxtitle_check：100 titles / 867 body lines，0 DEFECT / 0 OBSERVE / 0 marginal
  （初检 P1 日历副行 +1.3px 已缩短修复）。
- spill_sweep：36 boxes，0 SPILL（170 OBSERVE 为邻框文本）。
- 源 diff vs core：纯中文正文删除 0 行（删除行全部讲解层/家具）。
- 渲染锁原子 claim（owner.txt w52-fanout-zh-cn-ko，claim 时 available 756MB ≥500MB），
  只释自己锁；旧 cards 移 scratch 后干净重渲，8 卡全目检：
  无溢出/重叠/页脚侵入、无 tofu、盒标题右缘不贴边、图注正确。
- CJK 分层：Hangul→Noto Serif/Sans CJK KR 面、Han→SC 面、Latin→Newsreader；
  Hangul↔Latin 交界 0.12em pad（Han↔Latin 不 pad，保核心排版）；
  pdffonts 印刷/网页均 SC+KR（serif+sans），无 TC/JP。
- PDF：印刷/网页均 8 页、1462.5×2025pt；pdftotext 两版逐字节相同
  （46,573 B，sha256 3c6aef80…）；flate_to_jpeg q80 + font_dedup；
  网页 vs 印刷 72dpi 渲染差 overall 0.000398 ≤0.0005（q80 保留，未用 q85）。
- P8 答案最小字号 9.975pt；答案区末行 baseline 实测 1892.77pt
  （=2523.7 版面单位，底限 2560 内）。
- ABSTRACT 韩语单行、无 ASCII 双引号；text.md 首行
  「# Lucerna 간체 중국어 주간지 VOL.9 — 하얼빈 빙설대세계 제28회 개장, 동지, 새해 영화 시즌」。

## 核心四 SHA（复算与核心 KIT 一致）
- text 61f6a388d6ebc04b072796e3debc39538646e8abb6cc327f7bcdaa8227f74bf7（44,888 B）
- print b2a6fdb311df028abe65560546b6dc33addb3f9d3057f5f730d41cf71bbe902a（889,824 B）
- web df7ebce1f328cc133e9ebff5cdd64cb79406c1bba047a0770865eeb100fd319d（739,621 B）
- ABSTRACT a911424af79983f7823a471d2efd5f31f0b54bc874b00eeea0d7aca454dabd1a（307 B）

## 本版四 SHA
- text 2026-w52-zh-cn-ko.text.md
  d95f474f557357d9317b63a8f3f75b7018f107e32e4f7cdfa19191f67f0a4829（47,585 B）
- print Lucerna-VOL9-zh-cn-ko.pdf
  c4ef08b392ee89202763709b95b5d68fe2145ed75d3071cf187d79684686dbda（968,964 B）
- web Lucerna-VOL9-zh-cn-ko-web.pdf
  3c443401124819ae1bcc5960c29c3e6968d9f4579ebc5d9c63139a040e870501（818,799 B）
- ABSTRACT.txt
  91252788e75e1b014e01508d9af3498901d6d22c297816e7f3aace5bbf07edeb（427 B）

## 复现
scratch：hidden_files/w52/scratch-fanout-zh-cn-ko/（build_map.py→map.json
285 条/418 处、apply_map.py 两阶段核数后写、patch_svglib.py、patch_pad.py、
patch_paths.py、render_locked.py、门日志）。
版内：content12/34/56/7/8.py、bslib4.py、svglib.py、run.py、render.py、
dump_reg.py、assets/、svg/（8）、cards/（8）、两 PDF、text.md、ABSTRACT.txt、
SYNC-LOG.md、proofread-round1.md。
链：run.py → dump_reg.py --textmd →（锁+内存门）render.py + tools/webpdf.py
→ flate_to_jpeg --quality 80 → font_dedup。Python 一律 tools/venv/bin/python。
