FINAL

# Proofread round 3 (independent) — 2026-w52-it-ja — 2026-12-14

Fresh full independent proofread (sceptical), P1–P8 line by line, all
150 exercises and answer notes, after the D-1 fix. Zero issues found.
No files changed except this report. No insert/commit/push.

## Four SHA (recomputed, all match dispatch and WEEKLY-KIT.md)

Edition:
- text `74488a60cad191aee749b6535a2e8370d3e4ebd85d9e0eb981026c4c05d86d80` 50,837 B
- print `9c9abf3d24a6651eac8ee18188320eea3957733f41c64505511c85ffa216f5d8` 669,248 B
- web `fb83f42c7b47d1fa6747052e8d1f420f12f92325f420c50744e71b4e9e9916bb` 809,533 B
- ABSTRACT `b8a80ea15ff737f4629d0ea3fd7f2a6d3b3f498a428159f009b3b862ccd80396` 399 B

Core-it (unchanged):
- text `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b` 47,151 B
- print `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4` 428,296 B
- web `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f` 358,207 B
- ABSTRACT `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07` 263 B

## D-1 re-verified fixed

P1 IN BREVE / SCI `（4ページ）`: print-PDF char origins give
`（`→`4` advance 15.00 pt = 1.000 em, identical to `（3` and `（6`
in the same box. Own junction scan of the print PDF (origin advance /
font size, negative gaps included): 237 CJK→ASCII-nonspace junctions,
minimum 1.000 em, 0 below 0.95 em (201 CJK→ASCII-alphanumeric, same
minimum). The P1 card at full size shows `（4ページ）` cleanly
separated; the SANREMO rebreak (`…とサ／ンタマレーア…`) is a clean
line break, line count unchanged.

## Italian core frozen

- `freeze.py diff` core vs edition SVG (own run): rc=0; added CJK
  4,059 chars (the Japanese explanation layer), added Latin 233
  strings. Source diff of `content12/34/56/7/8.py` core vs edition
  adjudicated line by line: every change is an explanation-layer or
  furniture string (bridges, glosses, captions/credits, exercise type
  and instruction labels, answer notes, band/box titles with Japanese
  appended, E TU? tails, FRASI glosses and page refs, LETTERE
  disclosure, RISPOSTE header/separators, writing bridge, モデル文：
  prefix). Articles, headlines, stems, options, tables, model text,
  FRASI quotes and TO-FILL text are byte-identical to core.
  `assets/` byte-identical (`diff -rq` clean).
- `svglib.py` diff = JP face (`_jp_index`, Noto Serif/Sans CJK JP
  families) + kinsoku wrap + the D-1 `_measure()` kern-off fix only;
  `bslib4.py` diff = Japanese footer/page line/gloss prefix only.
- Exercise registry by AST over both trees: 150 each, levels
  identical (A2 46 / B1 71 / B2 33), keys identical positionally
  except ex.150's parenthetical (translated, never printed as a key).

## Japanese explanation layer

- Read in full (all 8 pages via text.md and the cards, bridges,
  glosses, captions/credits, instructions, 150 answer notes, FRASI
  glosses, P7 error explanations, ABSTRACT) and checked against the
  core strings it translates. Faithful throughout, including the
  known traps: deadline semantics (`entro il 31 dicembre` →
  12月31日までに, ex.89/91/96/100/125), first-vs-order (順位表の1位,
  ex.83/87/142), matching sets (25–28 b,a,d,c; 52–55 b,a,d,c;
  141–144 b,d,c,a — definitions and notes agree), and no same-string
  mapping errors in keys or fact boxes (39/34/33/32 points, 42.0% /
  38.8% / 46%, 181.60 euro, 約6,558件, 25 Campioni; model text
  recounted at 95 words). Tense mirrors core (ex.31 優勝した for
  `hanno vinto`, ex.69 優勝する for `vincono`).
- Native Japanese throughout; Italian retained only as cited terms,
  verb-form grammar notes (e.g. `scegliere: noi scegliamo`), section
  heads, and the `LETTERE DEI LETTORI` box title (W51 precedent,
  boxtitle-driven). Gloss-list boxes list the same Italian vocab as
  core under `解説 —`; nothing dropped.
- Captions match their images (San Siro 1950s postcard, panettone,
  Mina 1960, Stadio Olimpico, stage singer, Manzoni/Hayez, Vermeer
  letter) and credits/licences match `assets/CREDITS.md`.

## Answers 1–150

Every key re-derived from stem/text/chart: all 150 correct, including
arithmetic 85 (39−34=5), 86 (34+34=68); grammar keys (presente,
passato prossimo incl. `è stato`, futuro incl. `ci saranno`,
congiuntivo 93–96/105–108, periodo ipotetico 109–112, comparativi
56–59 incl. `meglio`); error-spotting 137–140 consistent with the P7
ERRORI TIPICI corrections. Numbering continuous 1–150; page
distribution P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 /
P8 38. Cross-references (contents, FRASI page refs, LA PAROLA → P1,
E TU? → VOL.10 P7) all correct.
`p8.py compare` (own run): CLEAN, core 150 noted = edition 150 noted,
missing=[], extra_count=0, uncertain=[], keydiff=[].

## CJK typography

- `pdffonts` print and web (own run): CJK fonts are
  `NotoSansCJKjp` / `NotoSerifCJKjp` (web: `Lucerna…CJKJP`) subsets
  only; 0 CJKsc anywhere. No Simplified glyph forms on the cards.
- Kinsoku: own PDF line-level scan (NO_START/NO_END incl. small kana
  and ー): 0 flags.
- CJK↔Latin junctions: see D-1 above; minimum advance 1.000 em.

## Mechanical gates (own runs)

- `occlusion_audit.py` edition vs core: selftest OK (6 planted
  classes fired), edition 0 flags, core 0 flags, NEW 0. rc=0.
- `boxtitle_check.py`: 25 titles, 242 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. rc=0.
- `spill_sweep.py`: 29 boxes, 99 candidates, 0 SPILL, 99 OBSERVE.
- `pdftotext` print vs web byte-identical, plain (51,545 B) and
  `-layout` (107,011 B). Both PDFs 8 pages, 1462.5×2025 pt.

## Dates / weekdays (`date -d`, Europe/Rome)

2026-12-21 Mon … 27 Sun; 28 Mon, 29 Tue, 31 Thu; 2027-01-02 Sat,
01-06 Wed, 01-07 Thu, 01-08 Fri; 2027-02-16 Tue, 02-20 Sat;
2026-12-11 Fri, 13 Sun, 14 Mon, 16 Wed, 18 Fri, 19 Sat. Every Italian
and Japanese date/weekday string matches （決勝は12月22日火曜日,
クリスマスは12月25日金曜日, 聖ステファノの日は12月26日土曜日,
セリエAは1月2日土曜日, サンレモ2027は2月16日から20日まで, etc.).

## TO-FILL / ABSTRACT / visual

- TO-FILL: 11 markers in the edition text, same 11 sites as core,
  verbatim Italian, unfilled; matches the KIT 7-item list.
- ABSTRACT.txt: Japanese, single line (+ trailing newline), no ASCII
  double quote, 399 B; masthead, VOL.9, dates, real topics, 8 pages,
  A2–B2, 150 exercises; no forbidden phrasing.
- Visual: all 8 cards inspected — no overflow, overlap, footer
  intrusion, or image/caption mismatch; JP glyph forms throughout;
  P8 answers end with a clean gap above the footer rule; badges and
  levels legible and consistent with the registry.

## Verdict

FINAL — a full independent round with zero issues. D-1 is fixed and
no new defect was introduced by the reflow.
