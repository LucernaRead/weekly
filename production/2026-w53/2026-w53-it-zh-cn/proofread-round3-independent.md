FINAL

# Independent proofread round 3 — 2026-w53-it-zh-cn (VOL.10, Italian body frozen, Simplified Chinese explanations)

Date: 2026-12-22. Whole-round re-proofread after round-2 NOT FINAL
(8 kinsoku instances) fix. SOP + brief-proofreader read in full;
edition WEEKLY-KIT (incl. FIX log) + round-2 report, core-it
WEEKLY-KIT (core FINAL round 6) read. All 8 cards viewed in full,
full text/answers rechecked, mechanical gates re-run by me (logs in
`hidden_files/w53/scratch-proof3-it-zh-cn-ind/`, QC dir `qc/` there,
non-f names). run.py/registry only in scratch copies, never in the
edition dir. No edition file modified except this report; not published.
Zero problems found.

## Round-2 eight kinsoku instances — each closed (cards + SVG visual lines)

1. P1 gloss: now `倒数：十、九、八……一直数到午夜。` — no line starts
   with `、`.
2. P1 IN BREVE MANOVRA: `参议院必须在12月31日前批准这部法律。` then
   `（第6版）` on its own line — no line-end `（`.
3. P1 IN BREVE SANREMO: `25位歌手，25首新歌：音乐节2月举行。` then
   `（第5版）` — same, closed.
4. P2 E TU?: `用意大利语写两句寄编辑部：佳作将刊登在VOL.11（第7版
   《读者来信》）。` — no orphaned `）。` line.
5. P5 Mina caption: `Mina在1960年的圣雷莫音乐节：2027年Campioni组
   （成名歌手组）将有25位，歌曲尚保密。` — no line-start `：`.
6. P7 A2 Nota: ends `…a mezzogiorno。` on the same line — no lone `。`.
7. P7 LA PAROLA: `12月31日周四，广场或家里：见第1版。` — no lone `。`.
8. P7 LETTERE: `编辑部示例：没有真正的来信及时到达。寄来你们的信吧：
   佳作将刊登在VOL.11。` — no line-start `。`.

Whole-issue kinsoku scan (my visual-line reconstruction from all
8 SVGs, text nodes grouped by baseline within column, sorted by x):
0 Chinese line-start forbidden punctuation, 0 line-end opening
brackets, 0 punctuation-only lines. The only line-initial marks are
the frozen Italian `·` gloss/option separator and `—` dash-style
answer/PAGINA separators (present identically in the core, U+00B7
excluded as in the fix scan) — not Chinese kinsoku defects.

## Four SHA recomputed (verbatim match with KIT)

- text 50,317 B `8afc816b130ea05b41f9097f4e9d5c958f8a63034ad1568139272c66d5682936`
- print 676,617 B `baa44d9da6a6d5360421c06c3c1f5ca897a8f9341d53311abaa2344f8d3143c2`
- web 770,968 B `ee5349f47cb62dbf2019de418e6d6a430f8563c90c4e56a55cd2b5e93d893d03`
- ABSTRACT 444 B `f198aba5fde48381ae81ea5d66b5bb564d3f71ca3c4411d75fa88cae570ee519`

Both PDFs 8 pages, 1462.5×2025 pt. pdftotext print vs web
byte-identical (plain 50,997 B, -layout 110,800 B, cmp clean).

## Checks that passed

- Italian freeze zero drift: freeze.py baseline 8/8 core SVGs
  byte-identical, core integrity re-hash unchanged; freeze diff
  core→edition added CJK 2,774 (Simplified explanation layer),
  added Latin 294 adjudicated (Italian headwords/credits quoted in
  Chinese notes, furniture, P8 key rewrap — no new Italian core
  text); removed strings are the Italian explanation
  layer/captions/furniture/P8-note rewrap only. Scratch-copy rebuild:
  run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE,
  8/8 SVGs byte-identical to shipped. Registry vs core:
  n/page/level/key identical 150/150 except no. 150 open-task label
  translated; types translated only （完成句子62/单选61/词汇配对12/
  造句7/判断对错3/找错误4/写作1); by page {1:10,2:18,3:18,4:18,5:18,
  6:18,7:12,8:38}, by level A2 46/B1 71/B2 33, model 88 words.
- Explanation layer all Simplified Chinese, native frame per W52
  （译注｜, 正文意大利语　讲解简体中文， 第N版／共8版 every page);
  Traditional-only probe {} in .text.md, kana/hangul/cyrillic 0, no
  Italian explanation residue (Nota —/SPIEGAZIONI/Le risposte sono/
  dominio pubblico/Foto:/Completa con/Leggi la pagina/Testo modello
  all 0; ESERCIZI band + Pagina 1–6 frasi labels per W52 precedent).
  Qualifiers kept: P8-51 台伯河跳水预计在1月1日中午（尚待确认）,
  P6 译注 付印时最终投票尚未结束…不写结果， 91% scoped to
  整个假期出行的人 (notes 14/87/123), 582＋679＝1261（两个不同
  平均数之和）, letters disclosure 没有真正的来信及时到达.
  P7 Nota keeps BOTH triggers: text.md `spero che` ×6,
  `è bello che` ×2, both printed in the B1 Nota box.
- Fonts: pdffonts print/web Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK SC only, no TC/JP/KR; SVG census Newsreader 1945 /
  Noto Serif CJK SC 359 / Noto Sans CJK SC 324 /
  UnifrakturMaguntia 1; CJK-containing nodes on a non-SC face: 0.
- Answers three-way 150/150: scratch registry keys = P8 printed keys
  = .text.md answer lines 1–150 (no. 150 ✓ open task in both printed
  forms); p8.py compare CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (P8 note-set equality).
  All 150 rechecked against stems/articles/chart (incl. 57.78−33.27=
  24.51, 582+679=1261). P8 min answer font 9.75 pt.
- Gates self-run: occlusion_audit selftest OK, 0 flags;
  boxtitle_check 24 titles/239 body lines, 0 DEFECT/0 OBSERVE;
  spill_sweep 29 boxes, 0 SPILL/124 OBSERVE (head/band adjacency,
  core-identical geometry); pdf_edge_scan 8 pages, 0 TOUCH/0 NEAR;
  style_check paper #fbfaf6, badges 141 Latin-only, no fill mismatch
  (off-palette fills are chart/moth colours, as core).
- TO-FILL 11 occurrences in .text.md, pdftotext print and web, same
  contexts and order as core (P1×2, P3, P4×5, P5, P6×2), nothing
  pre-written; reader-letters promise rolled to VOL.11 with disclosure.
- .text.md internal semantics grep all 0: saved,/exercises so far/
  TOTAL/MODEL words/flow[, serif/sans standalone, hex colours, font
  names, SOP/proofread/lint/scratch, 2026-w53/W53/TODO/cover/
  placeholder/registry/freeze/occlusion; duplicated long lines none.
- Excerpt in KIT verbatim vs donor it-en frontmatter
  (`Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A
  Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco
  Liorni.`), exercises=150; ABSTRACT single line, no ASCII double
  quotes, Simplified Chinese.
- Dates/weekdays `TZ='Europe/Rome' date -d`: 2026-12-28 Mon, 29 Tue,
  30 Wed, 31 Thu; 2027-01-01 Fri, 02 Sat, 03 Sun, 05 Tue, 06 Wed,
  02-16 Tue, 02-20 Sat, 10-04 Mon — all match print.
- 8 cards viewed in full: no overflow/overlap/footer intrusion/tofu;
  badge + footer pairing visible every page; images credited as core
  （公共领域/CC0), captions match crops (P1 Politeama, P2 spumante,
  P3 Fenice 1950, P4 Bormio stands, P5 Mina 1960, P7 Manzoni/Hayez,
  P8 Vermeer); the 8 fixed spots clean as itemised above.
