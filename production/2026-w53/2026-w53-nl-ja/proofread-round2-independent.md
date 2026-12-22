NOT FINAL

# W53 nl-ja (De Lucerna VOL.10) — Independent proofread, round 2

Independent proofreader (fresh, skeptical pass). No files changed except
this report; nothing published. Read in full: SOP, proofreader brief,
edition WEEKLY-KIT.md, builder proofread-round1.md, trend-nl.md, and the
full .text.md (2,699 lines) page by page, Japanese explanation layer
against the frozen Dutch core. All 8 cards viewed; P8 answer notes
viewed enlarged in scratch qc/ (p8notes-col1..4.png, non-f prefix).

## Findings (2)

### 1. .text.md contains internal production semantics throughout (reader surface)
- Location: `2026-w53-nl-ja.text.md`, ~47 internal lines, e.g.
  L23 `#cac8ba`, L35 `P1-headline`, L151/L329/L1175/L1477/L1895
  `#f0eee5`, L209 `P1-extra`, L235 `P1-quiz`, L269/L563/L843/L1115/
  L1407/L1703/L1977 `P<n> saved, exercises so far:`, L335/L623/L895/
  L1187/L1481/L1913 `P<n> col3 ends`, L1459 `P6 chart ends`,
  L1467 `P6 photo ends`, L1463 `content to`, L2351 `P8-ex flow ended
  col`, L2359–2363 `P8 photo placed at / ends / !! P8 photo NOT
  placed: flow ended col`, L2371 `P8-keys`, L2387 `P8 saved, TOTAL
  exercises:` followed by registry dump fragments (`by level`, `page`,
  `key`, `note`, `model words:` with empty values).
- Should be: a clean reader export like W52 nl-ja / W53 nl-en .text.md
  (page headings, headlines, paragraphs, exercises, answers; zero
  build-log lines, zero colour codes, zero flow markers).
- Evidence: the lines are verbatim build-log output (scratch-copy
  `run.py` log reproduces them); `!! P8 photo NOT placed` is also
  false — the pen photo is placed on printed P8. KIT claim ".text.md
  internal semantics 0" does not hold for this file. The .text.md is
  the site-rendered edition body, so these are reader-visible.
  Exercise entries in the export likewise print key + Japanese note
  before each stem (dump order), unlike the clean W52 nl-ja export.

### 2. .text.md answer 86 note still says 億万長者 (stale; print/registry fixed)
- Location: `2026-w53-nl-ja.text.md` L2571:
  `86. [B2] 文の完成 — 25 (今年すでに25人が億万長者になった)`
- Should be: `今年すでに25人が百万長者になった` (miljonair =
  millionaire; 億万長者 would be a 100-millionaire).
- Evidence: registry dumped from scratch copy (dump_reg.py) note 86 =
  百万長者; printed P8 note 86 and P6 chart caption both read
  百万長者; SYNC-LOG/proofread-round1 record the 億万→百万 correction
  for "P6 caption + note 86". The .text.md answer list was not
  regenerated after that fix. Full answer-list vs registry comparison:
  150/150 present, this is the only differing entry (level/type/key/
  note).

## Checked, no finding

- Four SHA recomputed, match builder/KIT exactly:
  text 68,260 B `1a5aeb5e1f4756c9f1c4aaac9bff5b24eff8446239ac915b640070c195f178ad`;
  print 1,133,697 B `6fc07ae9772200346ec9e7e869a4ce18da21cff4ee2b27273e68d461343f34fc`;
  web 1,002,357 B `2da11c20d4333ea6202f445a0cc41b7a8c6ded421bc77c9e4b8fc7b79274604b`;
  ABSTRACT 797 B `b0bd439566333605d857e09008a701fbad40f311429ce7401ca48ea81fec4bfd`.
- Japanese layer read P1–P8: natural, consistent terminology
  (sterretjes 線香花火, oliebol 揚げ菓子/オリーボル, Nieuwjaarsduik
  元日の海水浴, vuurwerkverbod 花火の禁止, ontheffing 免除の許可,
  boete 罰金, veldrijden シクロクロス, 百万長者 in print); no Chinese
  or Dutch explanation residue in SVG text (Chinese furniture words
  0 hits); gloss headwords present in articles; qualifiers preserved
  (F1 only/lightest, from 12, tot en met, one-bakery price, carbid
  per-municipality with names, NOS "volgens mediaberichten",
  Gezondheidsraad advice not ban, 14% viewer guess, veldrijden in
  Belgium).
- Furniture inherits W52 nl-ja same slots (footer/badge/page line/
  注 — /解説｜ identical strings), VOL.9→VOL.10 (VOL.10 ×10 in SVG,
  VOL.9 ×0); badge/footer pairing visible on all 8 cards.
- P6 box head `VOOR WIE IS DIT BELANGRIJK?` at 24pt (core 25pt):
  fits its column on the card, Dutch text unchanged, no overflow —
  layout change adjudicated acceptable.
- P7 golden sentences: 8 Dutch quotes verbatim from this issue's
  articles (each occurs in article + P7; P1 quotes ×3 incl. subhead/
  box), page refs correct; Japanese translations equivalent in
  substance, including the shortened F1 line (F1だけ：線香花火、
  クラッカー、引き紐花火、小噴水花火。12歳から一年中。) and not
  covered by the VOLGENDE WEEK box on the card.
- Dutch frozen: freeze diff rc 0; removed Latin strings inspected
  page by page = rewrap fragments + core Chinese-edition furniture
  only; no Dutch article/headline/stem/key removed except sanctioned
  137/138/150. (Freeze added-CJK total measured 3,177; KIT says
  3,179 — documentation count only, no reader impact.)
- Excerpt seed verbatim vs published nl-en frontmatter; exercises=150
  matches nl-en frontmatter and registry.
- TO-FILL: 8 printed markers, sequence T1,T2,T3,T4,T2,T5,T6,T1,
  identical order to core, none pre-written, no answer depends on one.
- Answers: all 150 rechecked against stems/articles/chart (incl.
  98−10=88, 9 songs, 30+15=45); numbering/levels/pages continuous
  (A2 46/B1 72/B2 32; pages 10/18/18/18/18/18/12/38); registry keydiff
  vs core exactly [137,138,150], level/page diffs none; model essay
  90 words.
- Gates re-run by proofreader (scratch-proof-nl-ja/): occlusion_audit
  selftest OK, 0 flags, NEW vs core 0; boxtitle 25 titles/355 body
  lines, 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 26 boxes/81
  candidates, 0 SPILL; p8 compare CLEAN 150=150, missing=[],
  extra=0, uncertain=[], keydiff=[137,138]; pdftotext print = web
  byte-identical (55,909 B); pdfinfo both 8 pages 1462.5×2025 pts;
  run.py in scratch copy only: TOTAL 150, zero FLOW OVERFLOW / HEAD
  TOO WIDE / BOX TITLE warnings, 8/8 SVGs byte-identical to edition.
- CJK: pdffonts print+web = Newsreader, UnifrakturMaguntia, Noto
  Serif/Sans CJK JP only, all embedded/subset/ToUnicode, no SC/TC/KR;
  SVG font census same four families; Hangul 0; kinsoku scan 0
  line-start/line-end violations; junction pairs inspected on cards
  + enlarged P8 note crops — tight CJK↔Latin/digit junctions, no
  overstrike; min font 15.5 (P1–P7), 13.5 (P8 answers).
- Dates/weekdays verified with TZ=Europe/Amsterdam date -d:
  2026-12-24 Thu, 12-25 Fri, 12-27 Sun, 12-28 Mon, 12-29 Tue,
  12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-04 Mon, 01-08 Fri, 01-10 Sun, 2025-07-01 Tue, 2026-08-01 Sat —
  all as printed.
- ABSTRACT.txt: single line, no ASCII double quote, Japanese native,
 masthead/VOL.10/dates, real topics (Erasmusbrug/Museumplein shows,
  oliebollen/carbid, two conferences + Top 2000 last hour,
  Scheveningen dive, Thialf finals, darts final, Wie is de Mol?,
  alcohol-free January), 150 exercises, A2–B2, search phrases
  読んで学ぶオランダ語 / オランダ語を学びたい人; no invented facts.
- Cards P1–P8 viewed: no overflow, overlap, footer intrusion;
  photos match captions/credits (archiefbeeld, CC0/PD as in core).

Verdict NOT FINAL solely for findings 1–2, both in the .text.md
export; printed PDF/SVG layer is clean on this pass. Fix = regenerate
a clean .text.md from current sources (which also clears finding 2),
then a fresh full proofread round per SOP §8.
