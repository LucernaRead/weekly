# PROOFREAD round 2 (independent) — 2026-w52-it-zh-cn

Verdict: **NOT FINAL** — 2 findings (both in the Simplified Chinese
explanation layer; the frozen Italian core is untouched and clean).
Date: 2026-12-14. Independent proofreader, read-only; no file changed
except this report.

## Findings

### 1. P8 answer notes 89, 91, 100, 125 — `entro` rendered as 「日前」, losing the inclusive deadline

- 89 / 125: core `La manovra deve essere approvata entro il 31 dicembre`
  → 「预算法案须在12月31日前通过」.
- 91: core `La commissione chiude entro il 16 dicembre`
  → 「预算委员会在12月16日前结束工作」.
- 100: core `Senza legge entro il 31 dicembre scatta l'esercizio provvisorio`
  → 「12月31日前未通过法案将启动临时预算」.

Italian `entro il 31 dicembre` means *by* 31 December, the day itself
included (the P6 article stresses 31 December is `l'ultima scadenza:
entro quel giorno la legge deve essere approvata`). Chinese
「12月31日前」 reads as *before* 31 December, excluding the deadline
day — the opposite edge of the one fact these four notes exist to
teach, and it contradicts the P6 text a reader just read.
Fix: use the inclusive form in all four notes, e.g.
89/125「预算法案须不迟于12月31日通过」,
91「预算委员会不迟于12月16日结束工作」,
100「截至12月31日仍未通过法案，将启动临时预算」.

### 2. P3 caption, P8 answer notes 30 / 38 / 118, ABSTRACT — `Campioni` mistranslated as 「冠军歌手」

- P3 caption: core `nel 2027 i Campioni saranno 25`
  → 「2027年冠军歌手将有25位」.
- Notes 30, 38, 118: `I Campioni di Sanremo 2027 sono 25`
  → 「2027年圣雷莫冠军歌手有25位」.
- ABSTRACT: 「圣雷莫2027二十五位冠军歌手」.

At Sanremo, `Campioni` is the name of the established-artists category
(the 23 `Big` plus the 2 `Giovani` winners, as the P3 article itself
explains: `ha svelato i 23 Big … Tra i Giovani hanno vinto in due …
Così i Campioni … sono 25, non 24`). They are not 25 champions —
only the two Giovani are winners of anything. 「冠军歌手」 tells the
Chinese reader the opposite of the article's own arithmetic and
collides with the correct 「青年组胜者」 used in notes 31/69.
Fix: keep the category name or gloss it accurately, e.g.
「2027年圣雷莫 Campioni 组（成名歌手组）将有25位」in the caption and
notes, and 「圣雷莫2027二十五位 Campioni 组成名歌手」in the ABSTRACT
(or simply retain `Campioni` untranslated, as the other W52 it-*
editions do).

No other findings. In particular, no finding in: frozen Italian
(byte-identical core layer, see freeze below), the 150 keys, TO-FILL,
geometry, fonts, or the ABSTRACT form (Simplified, single line, no
ASCII double quotes — its only defect is finding 2's wording).

## Scope actually covered (full round, no sampling)

- P1–P8 all visible text read line by line
  (`2026-w52-it-zh-cn.text.md`, 2,383 lines) against core-it, plus all
  8 cards inspected at full size (overflow / overlap / footer /
  captions vs pictures / credits — clean; P8 answers end inside the
  guide, min answer size as in KIT).
- All 150 exercises and answer notes checked against stems, articles
  and the P6 chart (incl. 85: 39−34=5, 86: 34+34=68; standings
  39/34/34/33/32/27/24 consistent P4/P6/notes). Numbering 1–150
  continuous, page groupings and level badges match the core registry.
- Chinese layer: Simplified only (no Traditional characters found),
  glossed words occur on their pages, E TU / bridges / FRASI glosses /
  error-clinic explanations faithful except findings 1–2; dates and
  weekdays re-verified with `date -d` Europe/Rome (21 Mon – 27 Sun,
  28 Mon, 31 Thu Dec 2026; 1 Fri, 2 Sat, 6 Wed, 7 Thu, 8 Fri Jan 2027;
  13 Sun, 14 Mon, 16 Wed, 18 Fri, 19 Sat Dec 2026 — all as printed).
- TO-FILL: 11 markers, lines identical to core (text lines 66, 174,
  480, 504, 508, 719, 722, 740, 773, 953, 1156), matching the KIT's
  7-item list.

## Mechanical gates (re-run independently)

- Freeze diff (core-it/svg → edition/svg): added CJK 2,625 chars
  (expected, reader is zh-cn); every removed string adjudicated —
  explanation / furniture / captions / answer notes only; no article,
  headline, stem, key, table or TO-FILL string removed. Italian core
  layer byte-identical.
- `p8.py compare --total 150`: CLEAN, 150 noted both sides,
  missing=[], extra=0, uncertain=[], **keydiff=[]** (note-set equal).
- `occlusion_audit.py` (with `--core`, selftest fired): **0 flags**,
  0 new vs core.
- `boxtitle_check.py`: 27 titles, 223 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- PDFs: both 8 pages, 1462.5×2025 pt; `pdftotext` print == web
  byte-identical, plain (47,859 B) and `-layout` (102,081 B).
- Fonts (`pdffonts`, print and web): Newsreader +
  UnifrakturMaguntia + Noto Sans/Serif CJK **SC only**, embedded /
  subset / unicode; no JP/KR/TC face, so no wrong-glyph face risk.
- CJK↔Latin junctions (PDF char boxes, print and web identical):
  364 junctions scanned including unspaced ones; minimum advance-box
  gap −2.26 pt (`Commons，公版`, fullwidth comma after Latin — ink
  sits low-left in its em box and does not touch, confirmed on the
  cards). The tightest visible cases (`范文（95词）`, `12月`,
  `VOL.10第7版`, `«pensare che»后面`) were inspected enlarged: glyphs
  are close, as normal Chinese typesetting, but no ink overlap and
  nothing illegible. No junction defect.

## Four SHA-256 (recomputed, all match dispatch and KIT)

Core-it (FINAL round 3):

| File | Bytes | SHA-256 |
|---|---:|---|
| `2026-w52-it.text.md` | 47,151 | `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b` |
| `La-Lucerna-VOL9.pdf` | 428,296 | `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4` |
| `La-Lucerna-VOL9-web.pdf` | 358,207 | `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f` |
| `ABSTRACT.txt` | 263 | `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07` |

This edition:

| File | Bytes | SHA-256 |
|---|---:|---|
| `2026-w52-it-zh-cn.text.md` | 47,090 | `457e67f67e714d16a6471ef3c527a69f6e3629579fa6088761aa621f31e540cb` |
| `Lucerna-VOL9-it-zh-cn.pdf` | 655,777 | `77e4d3588013691afa27ce8a188b67d7417f86b947cb6699e35fc083ed7014a7` |
| `Lucerna-VOL9-it-zh-cn.web.pdf` | 763,539 | `e26daa7e378998b9256aeaee0ce8a96a23a63aaf754e4453ee82195317de984a` |
| `ABSTRACT.txt` | 254 | `d6214b3e89acd66176ef004c40519dcd7ca7005669dff60b89585f988c7648a2` |

## Verdict

**NOT FINAL** — fix findings 1 and 2 (explanation layer only:
4 answer notes; P3 caption + 3 answer notes + ABSTRACT), re-render,
and re-proofread the changed strings in a fresh full round.
