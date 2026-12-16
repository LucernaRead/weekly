# WEEKLY-KIT — 2026-w52-ru-zh-tw (Lucerna VOL.9)

Target Russian, reader Traditional Chinese. Week 2026-12-21–2026-12-27.
Lead: New Year countdown — main Kremlin tree decorated by 22 Dec,
Kremlin children's tree 25 Dec, 28–30 Dec still work/school.
Explanation layer authored natively in Traditional Chinese (Taiwan usage)
from the Russian core — not converted from Simplified. Russian body frozen.
Not inserted/committed/pushed; awaiting independent proofread.

## Core (core-ru FINAL round4, verified on disk 2026-12-15)
- text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5` 74,591B
- print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2` 596,250B
- web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba` 569,015B
- ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc` 700B

## Edition deliverables (measured)
- text `45f21cfa2729fd85fa61f39c4b3e50a9c17c89203aafcd291eeddccd0805c6a3` 69,290B (`2026-w52-ru-zh-tw.text.md`, first line Lucerna俄語週報VOL.9 · 新年倒數週：俄語正文 · 繁體中文講解）
- print `2d3edd534e90cc64fa633c388b0781567934664af79381c8ba1c5c194451fc39` 1,126,913B (`Lucerna-VOL9-ru-zh-tw.pdf`, 8 pages)
- web `4c5b9b55655919b95ad4d6297aa731337286cc164b88bd486d37ae785af95895` 1,029,378B (`Lucerna-VOL9-ru-zh-tw.web.pdf`, 8 pages, text layer)
- ABSTRACT `f5deb426c1bfd43593bf8a8b4351d8e86dee9beed03d298a617501f3225976bc` 488B (single line Traditional, no ASCII double quote; 克里姆林宮主新年樹的裝飾應於12月22日完成 / 克里姆林宮兒童主新年樹 / 只能記名購票)
- Sources content12/34/56/7/8.py + bslib4.py + svglib.py + render.py, assets/, 8 SVG, 8 cards, proofread-round1.md, SYNC-LOG.md, this KIT.

## Exercises
TOTAL 150; by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38};
levels A2 41 / B1 84 / B2 25; types 補全句子 54 / 選擇題 55 / 連線配對 20 /
組句 12 / 改寫句子 4 / 換一種說法 4 / 作文 1; model essay 84 words.
P8 note-set 150/150, keydiff=[] (p8 compare CLEAN).

## Translation scope
Map + two-phase exact-count apply (scratch map.json / apply_map.py):
furniture, masthead badge 俄語正文　繁體中文講解， footer
Lucerna　俄語週報 VOL.9　正文俄語　講解繁體中文 + 第N版／共8版， band
subtitles, gloss boxes （譯註｜), vocab, instructions, type labels, golden
phrase glosses + 第N版， P8 answer notes (150). Source diff vs core
symmetric, explanation lines only (content12 70/70, content34 72/72,
content56 86/86, content7 46/46, content8 54/54, bslib4 3/7, render 2/2,
svglib 7/35 TC face + CJK line-break rules). No Russian body line changed.
TC font layer only: svglib `_tc_index`; pdffonts print NotoSerifCJKtc /
NotoSansCJKtc, web Lucerna…CJKTC, emb/sub/uni yes; no SC/JP/KR faces.
Cyrillic word spacing correct in text layer; tight small-line spacing
inherited from core (core round4 observation). CJK↔Latin seams checked on
cards (Lucerna編輯部 byline as set; gloss colons mid-line).

## TO-FILL (19, verbatim in SVG / text.md / pdftotext, as core)
P1 main-tree decoration 22 Dec verify; P1 Moscow weather 21–27 Dec;
P2 tree-market opening day; P2 GUM-rink holiday prices; P3 Nutcracker
lowest price + auction; P3 Navka ice Nutcracker reviews/box office;
P3 Ёлки 13 box office; P3 Зима в Простоквашино box office;
P4 figure-skating champions (article) + GP Final / Channel One Cup;
P4 results table champions ×4 + medallists; P4 KHL scores 22/24 Dec
(table + text) + standings; P4 Динамо—Спартак 15 Dec score;
P5 Ded Moroz train stop times. Nothing invented.

## Gates (logs in scratch-fanout-ru-zh-tw/)
- run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- check_core: golden 8, BAD 0, gloss fails 0, same-baseline collisions 0
  (orphan line-start list is gloss-segment splitting, cards clean).
- freeze baseline 8/8 core SVGs byte-identical; freeze diff rc=0,
  added CJK 2,383 chars (reader layer), added Latin 59 strings.
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: selftest OK, 0 flags. boxtitle_check: 80 titles,
  815 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill_sweep: 39 boxes, 183 candidates, 0 SPILL, 183 OBSERVE.
- pdftotext print = web byte-identical, 63,545B each (re-verified
  2026-12-15 takeover2); TO-FILL 19 in extracted text.
- Web flate q80 render diff (72dpi gray, mean abs/255, raw vs final,
  measured 2026-12-15 under render lock, MemAvailable 1,601,228kB):
  p1 0.000363, p2 0.000135, p3–p6 0, p7 0.000344, p8 0.000149 —
  max 0.000363 ≤ 0.0005.
- P8 min font 9.75pt; last baseline above footer rule 1918.1pt
  (page 2025pt). Print raw 4,766,601B → flate q80 2,396,709B →
  font-dedup 1,126,913B. Web raw 1,810,770B → flate q80 1,029,378B.
- Weekdays date -d Europe/Moscow verified (21 Mon … 27 Sun, 31 Thu,
  1 Jan Fri, 7 Jan Thu, 11 Jan Mon, 6 Feb 2027 Sat).
- Cards P1–P8 viewed full (builder + takeover2): no overflow/overlap/
  footer intrusion/clipping; images match captions/credits.

## Build / repro
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
run.py → dump_reg → ru_textmd export → render.py (under render lock,
MemAvailable ≥500MB; claim 2026-12-15T06:33:32Z avail 718,100kB, own
lock released) → tools/webpdf.py → flate_to_jpeg q80 (print+web) →
font_dedup (print). Scratch: hidden_files/w52/scratch-fanout-ru-zh-tw/.

## Known shortfalls
P8 answer font at 9.75pt floor (as core). 19 TO-FILL pending by press
date. Independent proofread still required (SOP §8); not FINAL.

## Round2 independent-proof fix (2026-12-15, not FINAL)
Fixed all 5 findings + same-class sweep: P1 caption 城裡的十二月;
ёлка as 新年樹 throughout (P1 Q2 主新年樹, P2 vocab, P3 《Ёлки》 gloss
《新年樹》, P7 Q102/P8-102, ABSTRACT; no 聖誕樹 left, 25 Dec workday /
7 Jan Christmas kept); ABSTRACT 主/克里姆林宮 qualifiers + 應於 modal;
P6 chart subtitle 四人份 denominator; нишевый 面向一小群人的 (bridge/
Q105/Q107/P8-105,107). Captions, qualifiers/modals/denominators,
Traditional-only (465-char sweep), person, CJK seams rechecked.
Rebuilt run TOTAL 150; occlusion 0; boxtitle 80/815 0/0; spill 0;
p8 CLEAN keydiff=[]; freeze added CJK 2,383; check_core BAD 0/gloss 0;
pdftotext print=web 63,545B, TO-FILL 19; pdffonts TC only;
web q80 diff max 0.000363 ≤0.0005 (p1 .000363 p2 .000135 p7 .000344
p8 .000149); render lock own claim/release, MemAvailable 1,060,168kB;
8 cards viewed (badge/footer/image right edge clean, VOL.10 unbroken).
Awaiting fresh independent proofread; not inserted/committed/pushed.
