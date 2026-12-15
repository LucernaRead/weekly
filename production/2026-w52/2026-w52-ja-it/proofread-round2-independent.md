# proofread-round2-independent — 2026-w52-ja-it (VOL.9)

FINAL

Independent proofread (fresh dispatch, skeptical pass), 2026-12-14.
Target Japanese, reader Italian, issue 2026-12-21–2026-12-27, VOL.9.
Full round, zero findings. Read-only except this report; no files
changed, nothing inserted/committed/pushed.

## Four SHA (recomputed on disk, all match dispatch and KIT)

- `2026-w52-ja-it.text.md` 38,596 B
  `0d589a1992ce8b91caa521c901546f302d79bb07d0d41c203d8938752b6a8994`
- `Lucerna-VOL9-JA-IT.pdf` (print) 701,230 B
  `223684dd7858176184ef1cda0a2b061d5e31ae1b15ab0a97095cbe4e1633856d`
- `Lucerna-VOL9-JA-IT-web.pdf` 1,344,217 B
  `be873372ceab1690503bb56bef8815ef85c4a002b4c3d5646c2e41a7ee495e50`
- `ABSTRACT.txt` 513 B
  `0297ea07d85d794d2da69620438b51895b2d16c2e15fecc5222c4ec79022f11c`

Core frozen text re-verified: `core-ja/2026-w52-ja-zh-cn.text.md`
38,325 B `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`.

## What was checked (full, no sampling)

- SOP, repo AGENTS.md, proofreader brief, core-ja KIT, this edition's
  KIT + proofread-round1.md (builder self-proof present) + SYNC-LOG.md.
  KIT is this edition's own (ja-it furniture, gates, SHA table).
- All visible text read page by page on the rendered cards
  (8 × 1950×2700, viewed full-size) and in text.md (497 items,
  pages 1–8, box/section titles present): Japanese core frozen
  verbatim — freeze diff removed strings contain no Japanese article
  text (only Chinese explanation layer, furniture, and wrap/run splits
  in gloss/notes); 150 exercises continuous, TO-FILL 5 in core order
  (P1 M-1 champion; P3 Kōhaku songs; P4 figure champions; P4 ekiden
  winners; P4 Emperor Cup results), nothing invented.
- Key facts re-derived: 今年の漢字「嵐」45,473 / 218,570 = 20.8%
  (20.8048%), 45,473 / 17,076 ≈ 2.7; Kōhaku 紅21組＋白21組 = 42,
  Q31 = A = 42, 2 特別企画 separate, Q36 7 gruppi al debutto
  (gruppi, not artisti); writing model 152 chars counted.
- Italian layer native throughout, no residual Chinese explanation:
  badges/footers Italian on all 8 pages (SETTIMANALE GIAPPONESE
  VOL.9 / TESTI IN GIAPPONESE / SPIEGAZIONI IN ITALIANO,
  Pagina n di 8); deadline までに = entro inclusive (Q19 entro il
  27 dicembre, clinic Per una scadenza usa までに, frame Schema:
  per favore fai … entro …, note 96 4.144 rincari entro aprile
  2027 — not fino a tutto aprile); articulated prepositions correct
  (dei voti, dei lettori, degli errori, dell'anno, con て / con ので);
  Italian numerals in notes (45.473, 20,8%, 21,0975 km, 570.000 luci)
  vs frozen Japanese formats in stems/keys; glossed words all occur
  in the text; all 150 answer notes checked against stems/facts.
- Dates/weekdays verified `date -d` Asia/Tokyo: Dec 14 Mon, 19 Sat,
  20 Sun, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 29 Tue, 31 Thu; Jan 2 Sat, 3 Sun, 4 Mon, 10 Sun — all match
  print, incl. P8 chronicle keys 113–120.
- ABSTRACT: one Italian line, no ASCII double quotes, real topics,
  VOL.9, A2–B2, 150 esercizi.

## Mechanical gates (re-run by this proofreader)

- occlusion_audit (selftest OK): 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 443 body lines, 0 DEFECT/OBSERVE/marginal.
- spill_sweep: 35 boxes, 0 SPILL (120 OBSERVE).
- p8.py compare: CLEAN, 150/150 noted both sides, missing/extra none,
  keydiff [137, 138, 139, 140] (Italian translation keys, expected).
- freeze diff --strict-cjk: added CJK 20, adjudicated — Japanese core
  vocabulary quoted inside Italian notes （敗者復活/ゆず湯/値上げ/は・です）
  + 1 ideographic space; no new target text, no Simplified Chinese.
  Added Latin strings 406 (the Italian layer).
- ja-core-checks: golden PHRASE 1 each ×8, kinsoku [], TO-FILL 5,
  VOL.9 ×10, VOL.8 ×0.
- pdftotext print vs web byte-identical, 52,110 B each (>0); both
  PDFs 8 pages, 1462.5×2025 pts; print < 1 MB.
- pdffonts both PDFs: Noto Sans/Serif CJK JP faces only +
  Newsreader + UnifrakturMaguntia; no SC face. Web images JPEG
  (q80 pipeline per KIT), print images JPEG passthrough.

## Adjudications (not findings)

- Gloss headwords can split across lines in character-wise wrap
  (P3 値上げ, P5 転売, P6 発行）; pairing stays clear, template behaviour.
- P2/P3/P5 "Tocca a te" last Italian line: baseline 4.5 px above the
  cream-box bottom; pixel scan of P5 card shows ink ends at y=1374,
  box bottom y=1375 — inside the box, no spill.
- P1 trend-box disclaimer "cifre non esatte" faithfully renders the
  core's 非精确统计； not a claim about the printed figures.
- Note Q80 "A volte è esaurito" for 品薄 and Q50/Q53 "58 scuole in
  ogni ekiden" are note-level simplifications consistent with the
  stems/glosses (in scarsa disponibilità; 男女各58校）.

## Verdict

FINAL — one full independent round, zero findings, four SHA as above.
