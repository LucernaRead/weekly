# WEEKLY-KIT — 2026-w52-zh-cn-ja（VOL.9，2026-12-21–27）

简体中文正文冻结（core-zh-cn 独立校对 round 4 FINAL）+ 日语讲解原生撰写。
状态：builder 完成 + 自校 round 1（proofread-round1.md）+ takeover 复核，
待独立校对；未 insert/commit/push，不自封 FINAL。

## 计数（本版实测）
- 8 页，150 题；by page 10/18/18/18/18/18/12/38；
  levels A2 59 / B1 65 / B2 26；by type 完成句子 69 / 单选 49 /
  词汇配对 20 / 完形单选 11 / 写作 1；写作范文 142 字。
- run.py TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE。
- 键抽核 Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、Q122=B。
- 事实限定语保留：哈尔滨 12-16 10:00 开园、298 元至 12-23、
  328 元 12-24 起、冬至 12-22、vivo S70 3399 元起（12-18 开售）。
- TO-FILL 9 处逐字保留（源、SVG、text.md 各恰 9 次，每号 1 次）：
  1 入园客流（2026-12-28）、2 冰雪奇缘主题区名称/开放状态（2026-12-27）、
  3 星光大赏获奖名单/红毯（2026-12-21）、4 贺岁档截至 12-27 票房（2026-12-28）、
  5 CBA 赛果/对阵（2026-12-28）、6 PMGC/PGC 冠军（2026-12-21）、
  7 考研考后反应（2026-12-21）、8 跨年晚会嘉宾（2026-12-31）、
  9 真实来信/第 8 版最佳作文（2026-12-28）。

## 门结果（实测）
- freeze baseline：核心副本重跑 8/8 SVG byte-identical。
- freeze diff --strict-cjk：rc=1 裁定通过——新增 CJK 4,384 字为日语讲解层；
  SC 面 census 证明核心冻结（SC 新增仅家具 简体中文正文 等，
  移除为英文徽章/页脚/讲解层中文片段译出）；JP 面 750 节点、4,357 字。
- p8 compare：core 150 noted / edition 150 noted，CLEAN，
  missing=[] extra_count=0 uncertain=[] keydiff=[]（note-set 相等）。
- occlusion_audit：0 flags（阳性对照 selftest 通过）。
- boxtitle_check：56 titles、714 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep：36 boxes、142 candidates，0 SPILL（142 OBSERVE 为邻框文本）。
- 8 张 cards 全目检：无溢出/重叠/页脚侵入、无 tofu、盒标题齐、图注正确。
- CJK 分层 SC+JP 双层：简中正文 Noto Serif/Sans CJK SC 面、
  日语讲解 JP 面、Latin Newsreader；〜/－ 路由 JP，中文例句留 SC；
  pdffonts 印刷/网页均 SC+JP（serif+sans），无 TC/KR。
- PDF：印刷/网页均 8 页、1462.5×2025pt；pdftotext 两版逐字节相同
  （48,060 B）；flate_to_jpeg q80 + font_dedup；
  网页 vs 印刷 72dpi 渲染差均值 0.000398 ≤0.0005（q80 保留，未用 q85；
  逐页 P1 0.001785、其余 ≤0.000343）。
- 印刷 raw 10,510,594 B → q80 8,385,485 B → font_dedup 1,160,417 B；
  网页 raw 2,557,168 B → q80 1,933,745 B → font_dedup 1,010,283 B。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt）；答案区末行 y=2475.7
  版面单位（底限 2560 内）。
- ABSTRACT 日语单行、无 ASCII 双引号；text.md 首行
  「# Lucerna 簡体字中国語週刊 VOL.9 — ハルビン氷雪大世界第28回開園、冬至、年末年始の映画シーズン」，
  8 个版面节标题齐。
- 渲染锁原子 claim + owner.txt（w52-zh-cn-ja-takeover2，内存门
  available 594MB ≥500MB 后渲染），只释自己锁。

## 核心四 SHA（复算与核心 KIT 一致）
- text 61f6a388d6ebc04b072796e3debc39538646e8abb6cc327f7bcdaa8227f74bf7（44,888 B）
- print b2a6fdb311df028abe65560546b6dc33addb3f9d3057f5f730d41cf71bbe902a（889,824 B）
- web df7ebce1f328cc133e9ebff5cdd64cb79406c1bba047a0770865eeb100fd319d（739,621 B）
- ABSTRACT a911424af79983f7823a471d2efd5f31f0b54bc874b00eeea0d7aca454dabd1a（307 B）

## 本版四 SHA
- text 2026-w52-zh-cn-ja.text.md
  a6f4e00dbcdfac3eb4a26e68e89ef0f4eefdef00680241cd4c36c346ad0468b4（49,248 B）
- print Lucerna-VOL9-zh-cn-ja.pdf
  f03441b25a5f490d8341fed9db8d6cf759e1e5cbdd184449fe750f9e7efeee08（1,160,417 B）
- web Lucerna-VOL9-zh-cn-ja-web.pdf
  ca107396d2f9fa566bc54e5836a56b68877f063f59a29806bb32c96f0576f49a（1,010,283 B）
- ABSTRACT.txt
  a927eef2104089f831ee992906d73ca6d5469353eec34a1a2ca10bca28569d58（412 B）

## 复现
scratch：/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-cn-ja/
（make_map.py→map.json、apply_map.py 两阶段核数后写、patch_libs.py、
fix_*.py、checks.py、render_driver_takeover2.py、门日志、渲染中间件）。
版内：content12/34/56/7/8.py、bslib4.py、svglib.py、run.py、render.py、
dump_reg.py、assets/、svg/（8）、cards/（8）、两 PDF、text.md、ABSTRACT.txt、
SYNC-LOG.md、proofread-round1.md、WEEKLY-KIT.md。
链：run.py → dump_reg.py --textmd →（锁+内存门）render.py + tools/webpdf.py
→ flate_to_jpeg --quality 80 → font_dedup。Python 一律
/home/hatch/workspace/weekly-git/tools/venv/bin/python。
