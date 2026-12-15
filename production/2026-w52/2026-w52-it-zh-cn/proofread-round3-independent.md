# PROOFREAD round 3 (independent) — 2026-w52-it-zh-cn

Verdict: **FINAL** — full round, zero findings.
Date: 2026-12-14. Independent proofreader (fresh dispatch, skeptical
pass), read-only; no file changed except this report. Italian target,
Simplified Chinese reader layer, VOL.9, 2026-12-21–2026-12-27, 8 pages.

## Four SHA-256 (recomputed, all match dispatch and KIT)

| File | Bytes | SHA-256 |
|---|---:|---|
| `2026-w52-it-zh-cn.text.md` | 47,199 | `c6dc60a24d51650be8b2ff1a9a32a6db87cedfb5f85aba8813ad012a3bf82421` |
| `Lucerna-VOL9-it-zh-cn.pdf` | 656,200 | `b1c99a250a41f06c886f882b95ca0ab3e3422dc2ee320018923b7d2d05842105` |
| `Lucerna-VOL9-it-zh-cn.web.pdf` | 764,279 | `bad56eb9cb6fd91bf605f8f64f8e65f967408f216aa7570d8dce43a5e99a0faf` |
| `ABSTRACT.txt` | 276 | `d559af83d8bb74f12131f21f79a4dc11a27071593b2deccaee2eeda785ec8ee8` |

Core frozen text re-verified: `2026-w52-it.text.md` 47,151 B
`ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b`.
Page SVG SHA-256 prefixes match the KIT table 8/8.

## Scope covered (full round, no sampling)

- Read SOP, weekly-git AGENTS.md, W52 proofreader brief, core-it KIT,
  this edition's KIT, `proofread-round1.md` (builder self-proof),
  `PROOFREAD-round2.md`, `FIX-LOG.md`, `SYNC-LOG.md` in full.
- All visible text P1–P8 read line by line
  (`2026-w52-it-zh-cn.text.md`, 2,395 lines) against core-it; all 8
  cards inspected at full size (overflow / overlap / footer intrusion /
  captions vs pictures / credits — clean; P8 answers end well inside
  the guide, min answer span 9.75 pt re-measured on both PDFs).
- All 150 exercises and answer notes checked against stems, articles
  and the P6 chart (85: 39−34=5; 86: 34+34=68; standings
  39/34/34/33/32/27/24 consistent P4/P6/notes). Numbering continuous,
  page groupings and level badges match core. Model text recount: 95
  words. Dates/weekdays re-verified with `date -d` Europe/Rome
  (21 Mon – 27 Sun, 28 Mon, 31 Thu Dec 2026; 1 Fri, 2 Sat, 6 Wed,
  7 Thu, 8 Fri Jan 2027; 7 Mon, 8 Tue, 9 Wed, 11 Fri, 13 Sun, 14 Mon,
  16 Wed, 17 Thu, 18 Fri, 19 Sat Dec 2026 — all as printed).
- Chinese layer: native Simplified throughout, no Traditional
  characters found; glossed words occur on their pages; badges,
  furniture and footers in Chinese (`第{n}版／共8版`,
  `正文意大利语　讲解简体中文`); no residual Italian explanation
  beyond retained core text, gloss headwords and grammar-form labels.
- TO-FILL: 11 markers, lines byte-identical to core (diff of the
  TO-FILL lines empty), matching the KIT 7-item list, original order.

## Round-2 findings re-checked (both fixed, no residue)

1. `entro` inclusive deadline: P8 notes 89/125
   「预算法案须不迟于12月31日通过」, 91
   「预算委员会不迟于12月16日结束工作」, 100
   「截至12月31日仍未通过法案，将启动临时预算」. Sweep: no
   「日前」/「之前」 left in text or ABSTRACT.
2. `Campioni` category: P3 caption, P8 notes 30/38/118 and ABSTRACT
   all read 「Campioni 组（成名歌手组）」 (5 places); no 「冠军」
   anywhere. `Big`/`Giovani` remain Italian proper category names in
   core text, glossed 青年组 where explained (notes 31/69, P5/P7).

## Mechanical gates (re-run independently)

- Freeze diff (core-it/svg → edition/svg): added CJK 2,647 chars
  (expected, reader is zh-cn); every removed string adjudicated —
  explanation / furniture / captions / answer notes / model-text
  rewrap only; no article, headline, stem, key, table or TO-FILL
  string removed. Italian core layer byte-identical.
- `p8.py compare --total 150`: CLEAN, 150 noted both sides,
  missing=[], extra=0, uncertain=[], **keydiff=[]**.
- `occlusion_audit.py --core` (selftest planted classes fired):
  **0 flags**, 0 new vs core.
- `boxtitle_check.py`: 27 titles, 223 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- PDFs: both 8 pages, 1462.5×2025 pt; `pdftotext` print == web
  byte-identical, plain (47,951 B) and `-layout` (102,250 B) — real
  text layer on web.
- Fonts (`pdffonts`, print and web): Newsreader +
  UnifrakturMaguntia + Noto Sans/Serif CJK **SC only**, embedded /
  subset / unicode; no JP/KR/TC face.
- CJK↔Latin junctions (PDF char advance boxes, print == web):
  350 junctions scanned; tightest −2.26 pt (`Commons，`, Latin +
  fullwidth comma — ink sits low-left in its em box and does not
  touch, confirmed on the P8 card). New Campioni junctions on P3/P8
  inspected enlarged on cards: no overlap, nothing illegible.
- ABSTRACT: Simplified Chinese, single line, no ASCII double quotes,
  contains masthead, target language, VOL.9, A2–B2, 150 exercises and
  this issue's real topics.
- KIT is this edition's own (not a core copy), builder self-proof
  record present; text.md carries all box titles / section headings.

## Verdict

**FINAL** — one full independent proofreading round, zero findings.
Four SHA as tabled above.
