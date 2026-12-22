FINAL

# W53 nl-ja (De Lucerna VOL.10) — Independent proofread, round 3

Independent proofreader (fresh, skeptical pass, full round). No files
changed except this report; nothing published. Read in full: SOP,
proofreader brief, edition WEEKLY-KIT.md (incl. FIX log),
proofread-round2-independent.md, proofread-round1.md, SYNC-LOG.md,
trend-nl.md, and the full .text.md (1,413 lines) page by page, Japanese
explanation layer against the frozen Dutch core. All 8 cards viewed;
P8 answer notes viewed enlarged in scratch qc/ (p8notes-col1..4.png,
non-f prefix), plus a 150-dpi print-PDF crop of answers 85–91.
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-reproof-nl-ja/

## Findings

None. This is a full zero-finding round. The two round-2 findings are
closed and verified below; no new finding in the printed layer, the
.text.md export, or ABSTRACT.txt.

## Round-2 findings re-verified closed

- .text.md internal semantics, per class grep = 0 each: colour codes
  (#[0-9a-f]{6}), saved, ends, flow, P8-keys, registry fragments
  (by level / by page / model words / standalone page|key|note|type|level),
  standalone serif/sans lines, font names (Newsreader / Unifraktur /
  Noto Serif / Noto Sans), SOP, proofread, lint, scratch, registry.
  Same classes also 0 in the print pdftotext layer. Exercises print as
  練習問題 n [level]: stem, in reading order; no key/note before stems.
- Answer 86: 億万長者 0 occurrences; 百万長者 in answer 86
  (`86. 25 — 今年すでに25人が百万長者になった`) and in the P6 chart
  caption, matching registry and printed P8.
- Exercises 1–150 sequential in .text.md, levels A2 46 / B1 72 / B2 32
  matching the fresh registry; every stem verbatim in the printed SVG
  text (150/150). Answers vs fresh registry 150/150 (key + note,
  printed form; 150 as ✓ + note), and every registry key + note present
  in printed P8 SVG text (150/150).
- text ↔ print consistency: golden sentences 8/8 (each verbatim in its
  article page and on P7, page refs correct, Japanese translations
  equivalent incl. the shortened F1 line); reader letter and model
  essay verbatim in both .text.md and print text layer; model 90 words;
  answer table 150/150 as above.

## Checked, no finding

- Four SHA recomputed, match dispatch/KIT exactly:
  text 57,321 B `d8a749aa986a36656d456038a241ff8cc7ab9a97db632a996807be17a45340e7`;
  print 1,133,697 B `6fc07ae9772200346ec9e7e869a4ce18da21cff4ee2b27273e68d461343f34fc`;
  web 1,002,357 B `2da11c20d4333ea6202f445a0cc41b7a8c6ded421bc77c9e4b8fc7b79274604b`;
  ABSTRACT 797 B `b0bd439566333605d857e09008a701fbad40f311429ce7401ca48ea81fec4bfd`.
- Japanese layer read P1–P8: natural, consistent terminology
  (sterretjes 線香花火, oliebol 揚げ菓子/オリーボル, Nieuwjaarsduik
  元日の海水浴, vuurwerkverbod 花火の禁止, ontheffing 免除の許可,
  boete 罰金, veldrijden シクロクロス, 百万長者); no Chinese or Dutch
  explanation residue (Chinese furniture words 0, Hangul 0); every gloss
  headword occurs in the articles; qualifiers preserved (F1 only/lightest,
  from 12, tot en met, one-bakery price, carbid per-municipality with
  names, NOS "volgens mediaberichten", Gezondheidsraad advice not ban,
  14% viewer guess not evidence, veldrijden in Belgium). Answer 138 note
  "2ページの元の文" is correct: the sentence also stands on P2
  (DRIE DINGEN box) as well as the P1 subhead.
- Furniture inherits W52 nl-ja same slots (footer/badge/page line/
  注 — /解説｜ identical strings), VOL.9→VOL.10 (VOL.10 ×10 in SVG,
  VOL.9 ×0; VOL.11 only as next-week promise); badge/footer pairing
  visible on all 8 cards. P6 Dutch head at 24pt fits, text unchanged.
- Dutch frozen: freeze baseline core 8/8 byte-identical, core integrity
  unchanged; freeze diff rc 0, added CJK 3,177 (Japanese layer);
  removed Latin strings inspected = rewrap/run fragments plus core
  English furniture tagline only, every other removed fragment present
  as substring in the edition page; no Dutch article/headline/stem/key
  removed except sanctioned 137/138/150. Registry vs core: keydiff
  exactly [137, 138, 150], level/page diffs none; stems 139/140
  Japanese with Dutch keys frozen.
- Excerpt seed verbatim vs published nl-en frontmatter and vs P1 first
  paragraph; exercises=150 matches nl-en frontmatter and registry.
- TO-FILL: 8 printed markers, sequence T1,T2,T3,T4,T2,T5,T6,T1 in
  .text.md, SVG and print (P1 T1 split across lines in pdftotext),
  identical order to core, none pre-written, no answer depends on one.
- Answers: all 150 rechecked against stems/articles/chart (incl.
  98−10=88, 9 songs, 30+15=45, match sets 25–28 c/a/d/b and
  141–144 c/a/d/b, dialogue 145–149 B/A/B/A/B); numbering/levels/pages
  continuous (pages 10/18/18/18/18/18/12/38).
- Gates re-run by proofreader: run.py in scratch copy only, TOTAL 150,
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE warnings, 8/8 SVGs
  byte-identical to edition svg/; occlusion_audit selftest OK, 0 flags,
  NEW vs core 0; boxtitle 25 titles/355 body lines, 0 DEFECT/0 OBSERVE/
  0 marginal; spill_sweep 26 boxes/81 candidates, 0 SPILL, 81 OBSERVE;
  p8 compare CLEAN 150=150, missing=[], extra=0, uncertain=[],
  keydiff=[137, 138]; pdftotext print = web byte-identical (55,909 B);
  pdfinfo both 8 pages 1462.5×2025 pts; style_check badges 144
  (150 − 6 shared match badges), 0 mismatches, P8 min font 10.12pt,
  P1–P7 11.62pt.
- CJK: pdffonts print+web = Newsreader, UnifrakturMaguntia, Noto
  Serif/Sans CJK JP only, all embedded/subset/ToUnicode, no SC/TC/KR;
  SVG font census same four families; kinsoku scan 0 line-start/
  line-end violations; junction scan both directions (432 adjacent
  CJK↔Latin/digit run pairs: Latin→CJK 220, min gap +0.29px;
  CJK→Latin 212, min gap 0.00px; no negative gaps) and enlarged P8
  note crops + print-PDF crop: tight junctions, no overstrike, digits
  legible (e.g. answers 86/88/90). Min SVG font 15.5 (P1–P7),
  13.5 (P8 answers).
- Dates/weekdays verified with TZ=Europe/Amsterdam date -d:
  2025-07-01 Tue, 2026-08-01 Sat, 2026-12-16 Wed, 12-24 Thu, 12-25 Fri,
  12-27 Sun, 12-28 Mon, 12-29 Tue, 12-30 Wed, 12-31 Thu, 2027-01-01 Fri,
  01-02 Sat, 01-03 Sun, 01-04 Mon, 01-08 Fri, 01-10 Sun, 01-31 Sun —
  all as printed. Facts/qualifiers agree with trend-nl.md; no invented
  results (future outcomes are TO-FILL).
- Promises: W52 VOLGENDE WEEK items delivered (NK skating finals P4,
  Serious Request eindstand as TO-FILL T2, Top 2000 end P3, first
  oudejaarsavond without consumer fireworks P1/P6); reader letters /
  best P8 texts disclosed as not received, example letter labelled,
  promise carried to VOL.11 in Dutch and Japanese.
- ABSTRACT.txt: single line, no ASCII double quote, Japanese native,
  masthead/VOL.10/dates, real topics (Erasmusbrug/Museumplein shows,
  oliebollen/carbid, two conferences + Top 2000 last hour, Scheveningen
  dive, Thialf finals, darts final, Wie is de Mol?, alcohol-free
  January), 150 exercises, A2–B2, search phrases 読んで学ぶオランダ語 /
  オランダ語を学びたい人; no invented facts.
- Cards P1–P8 viewed: no overflow, overlap, or footer intrusion;
  photos match captions/credits (archiefbeeld, CC0/PD as in core);
  chart bars 30/15 mln proportional with real-data caption.
- Reader surface carries no internal semantics (see greps above);
  TO-FILL markers are the sanctioned printed form, equal to core.

Verdict FINAL: one full independent round, zero findings (SOP §8).
