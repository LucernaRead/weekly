# SYNC-LOG — 2026-w52-es-ru

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-es/`
  (Spanish core, VOL.9, FINAL). Four SHA-256 re-verified before
  starting, all matched the dispatch:
  - text `57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f` 53,052 B
  - print `b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57` 2,429,198 B
  - web `be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86` 711,879 B
  - ABSTRACT `4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988` 244 B
- Method: copied core sources + assets; explanation layer rewritten
  natively in Russian via translation table (286 entries, two-phase
  apply with per-entry counts) in scratch
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-ru/`
  (`pairs.py`, `make_map.py`, `map.json`, `apply_map.py`,
  `export_text.py`, gate logs). Spanish core text unchanged except:
  masthead spacing 11.5 → 6.5 (Russian masthead line), P8 swan-pen
  credit shortened to `Dominio público (Wikimedia Commons)` (Noto
  Sans Latin is wider; the full credit wrapped onto the rule), and
  `svglib.py` `_D5_READER = "ru"` (Latin+Cyrillic explanation layer
  in Noto Sans; Spanish serif in Newsreader).
- TO-FILL: 10 spots verbatim from the core. 29-N proclamation not
  complete at press time; no party seats printed as official
  (`no imprime escaños por partido como resultado oficial` present).
- No insert, no commit, no push; `weekly-direct` untouched.

- Takeover (2026-12-15): previous builder was killed by a restart drain
  after the final source fixes (masthead spacing 6.5 → 3.2, P5 box
  title «Подарки: цифры») and SVG regeneration, before re-rendering
  cards/PDFs and before writing WEEKLY-KIT.md. Takeover verified the
  fixed source/SVG/text, re-ran checks + freeze diff + p8 compare +
  occlusion + boxtitle + spill (all zero/CLEAN), claimed the render
  lock (avail 946 MB), re-rendered 8 cards + print + web, compressed
  both PDFs with flate_to_jpeg q85 (render diff print mean 0.000020 /
  web mean 0.000006, both ≤ 0.0005; pdftotext print/web
  byte-identical 61,486 B), viewed all 8 cards, and wrote the
  edition's own WEEKLY-KIT.md. Final four SHA in WEEKLY-KIT.md.

- R2 fix takeover (2026-12-15): predecessor fixer had applied the 5
  PROOFREAD-R2 items + same-class sweep to source/SVG/text
  (02:01–02:26Z) but died before re-render; PDFs/KIT were pre-fix.
  Takeover verified each item in source, reverted one sweep error
  (132 title), added slogan/after-tax qualifier fixes, re-ran
  run.py (TOTAL 150, no overflow; P8-keys 2547/2560), exported text,
  re-ran checks/p8/occlusion/boxtitle/spill/freeze, claimed render
  lock 11:33Z avail 971 MB, re-rendered 8 cards + print + web,
  flate_to_jpeg q80 both (diff print mean 0.000015 / web 0.000037,
  max ≤0.000150; pdftotext print=web 63,055 B), style rc=0, edge
  0/0, viewed 8 cards, updated WEEKLY-KIT.md measurements/SHA.
  TO-FILL 10 verbatim; 29-N proclamation incomplete, no seats filled.

- R3 fix takeover (2026-12-15): predecessor fixer had patched
  svglib.py serif Cyrillic to Noto Serif (Cyrillic) core-ru metrics
  and regenerated SVG/text (text sha256 unchanged) but died waiting
  for the render lock; PDFs/cards were pre-fix. Takeover re-ran
  run.py (TOTAL 150, zero warnings) + export + checks + freeze/p8/
  occlusion/boxtitle/spill (all zero/CLEAN, keydiff=[137,138]),
  rendered print+web+8 cards q80, then found Latin-to-Cyrillic run
  boundaries still merged (P8 answers 40/129) and ported core-ru
  unkerned run placement (_run_w, Page.text only, no reflow).
  Rebuilt, re-ran all gates, re-rendered q80 (lock avail 872 MB,
  own lock released): style rc=0, edge 0/0, pdftotext print=web
  63,155 B, merged-word probe 0 hits all pages, P8 min Cyrillic word
  gap 2.38pt, 8 cards viewed clean. New four SHA in WEEKLY-KIT.md;
  text/ABSTRACT unchanged. TO-FILL 10 verbatim; 29-N proclamation
  incomplete, no seats filled. No insert, no commit, no push.
