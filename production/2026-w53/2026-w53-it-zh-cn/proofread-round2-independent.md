NOT FINAL

# Independent proofread round 2 — 2026-w53-it-zh-cn (VOL.10, Italian body frozen, Simplified Chinese explanations)

Date: 2026-12-22. Scope: SOP + brief-proofreader read in full; edition
WEEKLY-KIT + proofread-round1, core-it WEEKLY-KIT (core FINAL round 6),
W52 it-zh-cn furniture precedent. Full .text.md read page by page, all
150 stems/keys/notes rechecked, 8 cards viewed in full, mechanical
gates re-run by me (logs/QC crops in
`hidden_files/w53/scratch-proof-it-zh-cn-ind/`, crops in its `qc/`,
non-f names). run.py/registry only in scratch copies, never in the
edition dir. No edition file modified except this report; not published.

## Problems (1 class, 8 instances — Chinese kinsoku line-breaking)

Visual-line reconstruction from the shipped SVGs (text nodes grouped by
baseline, sorted by x) + card confirmation: 6 line-start forbidden
punctuation and 2 line-end opening brackets, all in the Simplified
Chinese explanation layer (none in the frozen Italian core; W52
it-zh-cn and this week's de/en/fr/ja-zh-cn scan 0):

1. P1 gloss (y≈1207): line begins `、八……一直数到午夜。`
   (previous line ends `倒计时：十、九`). Crop `qc/qc-p1-gloss.png`.
2. P1 IN BREVE MANOVRA: line ends `…批准这部法律。（`, next line
   `第6版）` — opening bracket orphaned at line end.
3. P1 IN BREVE SANREMO: line ends `…音乐节在2月。（`, next line
   `第5版）` — same.
4. P2 E TU? box (y≈1111): line is `）。` alone (closing bracket +
   full stop orphaned). Crop `qc/qc-p2-etu.png`.
5. P5 Mina caption (y≈580): line begins `：2027年Campioni组（成名…`.
   Crop `qc/qc-p5-caption.png`.
6. P7 A2 Nota (y≈752): `。` alone on its own line after
   `…a mezzogiorno`. Crop `qc/qc-p7-nota.png`.
7. P7 LA PAROLA (y≈1159): `。` alone on its own line after
   `见第1版`.
8. P7 LETTERE DEI LETTORI (y≈1429): line begins
   `。寄来你们的信吧：…`.

Fix direction (builder's call): shorten/rephrase those Chinese strings
or adjust the wrap so no line starts with 、。：） or ends with （;
then re-render and re-proofread the whole round. No other problem found.

## Four SHA recomputed (verbatim match with KIT)

- text 50,334 B `5938a0eb5155d541117cf083cd66b4a251e9f5aaac3e75ffb58dca6134483c99`
- print 676,786 B `bd4f2cddc5ef6d5fd6be196a5f4e65d1f9732b663136b9a38dfe2aa85db02ea9`
- web 771,531 B `7f0730c2cb1c86531b55c715d85473f28f2bf3c7b504b249fcae9722325db840`
- ABSTRACT 444 B `f198aba5fde48381ae81ea5d66b5bb564d3f71ca3c4411d75fa88cae570ee519`

Both PDFs 8 pages, 1462.5×2025 pt. pdftotext print vs web
byte-identical (plain 51,016 B, -layout 111,295 B, cmp clean).

## Checks that passed

- Italian freeze zero drift: freeze.py diff core→edition added CJK
  2,779 (Simplified explanation layer), added Latin 294 adjudicated
  (Italian headwords/credits quoted in Chinese notes, furniture, P8
  key rewrap fragments — no new Italian core text); removed strings
  are the Italian explanation layer/captions/furniture/P8-note rewrap
  only. Scratch-copy rebuild: run.py TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE / NOSPACE, 8/8 SVGs byte-identical to shipped.
  Registry vs core: n/page/level/key identical 150/150 except no. 150
  open-task label translated; types translated only
  （完成句子62/单选61/词汇配对12/造句7/判断对错3/找错误4/写作1).
- Explanation layer all Simplified Chinese, native frame per W52
  （译注｜, 正文意大利语　讲解简体中文， 第N版／共8版）; Traditional-only
  probe {} in .text.md, no kana/hangul/cyrillic, no Italian explanation
  residue (Nota —/SPIEGAZIONI/Le risposte sono/dominio pubblico/Foto:/
  Completa con/Leggi la pagina/Testo modello/Risposte all 0; ESERCIZI
  band + Pagina 1–6 frasi labels per W52 precedent). Qualifiers kept:
  P8-51 台伯河跳水预计在1月1日中午（尚待确认）, P6 译注 付印时最终投票
  尚未结束…不写结果， 91% scoped to 整个假期出行的人 (notes 14/87/123),
  582＋679＝1261（两个不同平均数之和）, letters disclosure
  没有真正的来信及时到达. P7 Nota keeps BOTH triggers: text.md
  `spero che` ×6, `è bello che` ×2, both printed in the Nota box.
- Fonts: pdffonts print/web Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK SC only, no TC/JP/KR; SVG census Newsreader 1945 /
  Noto Sans CJK SC 325 / Noto Serif CJK SC 360 / UnifrakturMaguntia 1;
  CJK-containing nodes on a non-SC face: 0 (Hanzi never on Latin face).
- Answers three-way 150/150: scratch registry keys = P8 printed keys
  = .text.md answer lines 1–150 (no. 150 ✓ open task in both printed
  forms); p8.py compare CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (P8 note-set equality).
  All 150 rechecked against stems/articles/chart (incl. 57.78−33.27=
  24.51, 582+679=1261). P8 min answer font 9.75 pt.
- Gates self-run: occlusion_audit selftest OK, 0 flags;
  boxtitle_check 24 titles/241 body lines, 0 DEFECT/0 OBSERVE;
  spill_sweep 29 boxes, 0 SPILL/125 OBSERVE (head/band adjacency,
  core-identical geometry); pdf_edge_scan 8 pages, 0 TOUCH/0 NEAR;
  style_check paper #fbfaf6, badges 141 Latin-only, no fill mismatch
  (off-palette fills are chart/moth colours, as core).
- TO-FILL 11 occurrences in .text.md, pdftotext print and web, same
  contexts and order as core (P1×2, P3, P4×5, P5, P6×2), nothing
  pre-written; reader-letters promise rolled to VOL.11 with disclosure.
- .text.md internal semantics grep all 0: saved,/wrap literal,
  serif/sans standalone, hex colours, font names, exercises so far/
  TOTAL/MODEL words/flow[, SOP/proofread/lint/scratch, 2026-w53/W53/
  TODO/cover/placeholder/registry/freeze/occlusion; duplicated long
  lines none.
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
  P8 Vermeer). Only the kinsoku instances above mar the cards.
