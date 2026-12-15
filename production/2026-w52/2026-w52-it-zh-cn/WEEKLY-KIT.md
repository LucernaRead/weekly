# WEEKLY-KIT — 2026-w52-it-zh-cn

Italian core text, Simplified Chinese explanation layer. VOL.9,
week 2026-12-21–2026-12-27, 8 pages, A2–B2, 150 exercises.
Builder self-proofread done (`proofread-round1.md`); independent
proofread round 2 NOT FINAL (2 findings), both fixed — see
`FIX-LOG.md`. Awaiting fresh independent proofread; **not FINAL**.
No insert/commit/push done.

## Core (read-only, FINAL round 3)

`/home/hatch/workspace/weekly-git/production/2026-w52/core-it/`
Four SHA-256 verified before building, all match dispatch:

| File | Bytes | SHA-256 |
|---|---:|---|
| `2026-w52-it.text.md` | 47,151 | `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b` |
| `La-Lucerna-VOL9.pdf` | 428,296 | `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4` |
| `La-Lucerna-VOL9-web.pdf` | 358,207 | `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f` |
| `ABSTRACT.txt` | 263 | `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07` |

## This edition

| File | Bytes | SHA-256 |
|---|---:|---|
| `2026-w52-it-zh-cn.text.md` | 47,199 | `c6dc60a24d51650be8b2ff1a9a32a6db87cedfb5f85aba8813ad012a3bf82421` |
| `Lucerna-VOL9-it-zh-cn.pdf` | 656,200 | `b1c99a250a41f06c886f882b95ca0ab3e3422dc2ee320018923b7d2d05842105` |
| `Lucerna-VOL9-it-zh-cn.web.pdf` | 764,279 | `bad56eb9cb6fd91bf605f8f64f8e65f967408f216aa7570d8dce43a5e99a0faf` |
| `ABSTRACT.txt` | 276 | `d559af83d8bb74f12131f21f79a4dc11a27071593b2deccaee2eeda785ec8ee8` |

ABSTRACT: Simplified Chinese, single line, no ASCII double quotes.
PDF naming follows W51 it-zh-cn. Print fat 2,962,730 B →
flate_to_jpeg q80 2,012,105 B → font_dedup (CJKsc families
merged) 656,200 B (< 1 MB). Web fat 1,466,944 B → flate_to_jpeg
q80 764,279 B, real text layer. Render mean-abs-diff worst page:
print fat vs slim 0.000196, web fat vs q80 0.000311
(gate ≤0.0005; q80 used, no q85 needed). Both PDFs 8 pages,
1462.5×2025 pt. pdftotext plain + layout: print == web,
slim == fat, byte-identical.

## Page SVGs (final, fix build)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `d5298d20a718e6f9` |
| p2-vita | `a18814bdd313514b` |
| p3-cultura | `03c5f726fbb5fd7a` |
| p4-sport | `e070bf528d563156` |
| p5-giovani | `905a33e47ad645b1` |
| p6-approfondimento | `b14aaa6a0f43f669` |
| p7-lingua | `54b044916c1dad82` |
| p8-valutazione | `02c70091b8b19367` |

## Build / repro

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# render under lock /home/hatch/workspace/weekly-git/tools/render.lock.d
# (atomic mkdir, owner.txt, memory available >= 500 MB; was 1,896 MB)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-fat.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
  <fat.pdf> <out>   # print and web
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> <out>
# translation map: scratch-fanout-it-zh-cn/{make_map.py,map.json,apply_map.py}
```

## Translation scope

281 literal replacements (map.json). Translated: furniture, band
titles/subtitles (Italian kept + Chinese appended), selected
headings, bridges, Nota explanations as `译注｜…`, exercise
type/instruction labels （完成句子 62, 单选 61, 词汇配对 12, 造句 7,
判断对错 3, 找错误 4, 写作 1), all answer notes except arithmetic
(85/86 kept), match notes, P7 error explanations, FRASI glosses,
LA PAROLA pointer, LETTERE disclosure, RISPOSTE headers, P8 writing
bridge, footer `La Lucerna　意大利语周报 VOL.9　正文意大利语　讲解简体中文`,
page line `第{n}版／共{total}版`, ABSTRACT, and captions + credits
(generic brief lists 图注 in the explanation layer; W52 it-ja/it-ko
siblings did the same — deviation from W51 zh-cn, which kept
captions Italian). E TU boxes: Italian question kept, instruction
tail rewritten in Chinese in the same string (W52 it-ja geometry;
W51 added a separate Chinese paragraph). Kept byte-identical:
articles, headlines, stems, keys, bylines, calendar, contents
titles, IN BREVE briefs, facts boxes, schedule/classifica/chart
labels and notes, gloss headword lists, match-set definitions,
P7 language columns, example letter, FRASI quotes + `(Pagina N)`,
model text, TO-FILL text. Key 150 parenthetical kept
`(tema aperto, testo modello sotto)`; note `H 区范文（95 词）`.

Fonts: `svglib.py` `_D5_READER = "cjk"`, SC face selection
(`Noto Serif/Sans CJK SC`, `_sc_index`) already in core copy;
Italian on Newsreader. D2 trailing-space fix ported
(per-glyph rounded advance). pdffonts print/web: Newsreader +
UnifrakturMaguntia + Noto Sans/Serif CJK **SC** only, embedded/
subset/unicode, no JP/KR/TC face.

## Gates (all PASS, fix build; re-run and verified 2026-12-14)

- `run.py`: TOTAL 150 (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18,
  P7 12, P8 38; A2 46, B1 71, B2 33), 0 FLOW OVERFLOW,
  0 HEAD TOO WIDE, 0 BOX TITLE TOO WIDE, 0 NOSPACE;
  P8-keys flow ends 2516/2552; model 95 words.
- `head_check.py`: PASS, 0 defects.
- Freeze baseline: 8/8 OK (core reproduced exactly, core untouched).
- Freeze diff: added CJK 2,647 chars (expected — reader is zh-cn;
  `--strict-cjk` applies to zh/ja targets only). Removed strings
  adjudicated: explanation/furniture/captions/answer notes only,
  no core article/headline/stem/key/TO-FILL removed.
- Registry vs core: page/level/key identical 150/150, **keydiff []**;
  types match rename map; notes changed 148/150 (85/86 arithmetic).
- `p8.py compare`: CLEAN, 150 noted both, missing=[], extra=0,
  uncertain=[], keydiff=[] — P8 note-set equal to core.
- `occlusion_audit.py`: 0 flags (selftest planted classes fired).
- Boxtitle: 0 DEFECT, 0 OBSERVE, 0 marginal (27 titles, 223 body).
- Spill sweep: 0 SPILL, 105 OBSERVE (29 boxes).
- Chinese line-start punctuation scan: 0 (after build-2 fix).
- Text layers: print == web (plain 47,951 B + layout 102,250 B),
  slim == fat, byte-identical. Render diff worst 0.000196 print /
  0.000311 web (gate ≤0.0005).
- CJK↔Latin junctions (PDF char advance boxes, print == web):
  377 junctions, tightest −2.26 pt (Latin + fullwidth comma,
  ink low-left in em box, no touch — as adjudicated round 2);
  new Campioni junctions inspected on cards, no overlap.
- P8 keys flow ends 2516/2552 SVG units, inside guide.
  Min answer font 9.75 pt (measured on print PDF).
- Visual: all 8 cards inspected at full size, no defect.
- Dates/weekdays verified `date -d` Europe/Rome (see proofread).

## TO-FILL (11 markers, 7 items, verbatim from core)

1. Supercoppa result/scorers/winner — P1 «CHI VINCE?» — after
   22 Dec evening.
2. Dunesday bilancio, Dune/Avengers presenze/incassi — P1 + P3 —
   after 16 Dec opening/first weekend.
3. Serie A MD15 Monday results + updated standings — P4 main +
   classifica note — after 14 Dec evening.
4. Serie A MD16 results 18–20 Dec — P4 — after 20 Dec.
5. Alta Badia 21 Dec and 3Tre 23 Dec slalom results incl.
   Vinatzer — P4.
6. Manovra committee + Camera vote outcomes; Senate schedule/
   final approval — P6 — 16 Dec, before Christmas, by 31 Dec.
7. Ballando con le Stelle winner, final 19 Dec — P5.

## Proofread

Builder self-proofread round 1 complete, 2 findings fixed
(line-start punctuation), see `proofread-round1.md`.
Independent round 2 (`PROOFREAD-round2.md`) NOT FINAL, 2 findings
(entro inclusive deadline; Campioni category name) — both fixed,
see `FIX-LOG.md`. Awaiting fresh independent proofread. Not FINAL.
