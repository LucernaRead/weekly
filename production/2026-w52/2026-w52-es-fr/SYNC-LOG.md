# SYNC-LOG — W52 es-fr fan-out (VOL.9)

- Core: production/2026-w52/core-es. Core four SHA-256 verified before
  starting and again at takeover: text
  57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f (53,052 B);
  print b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57
  (2,429,198 B); web
  be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86
  (711,879 B); ABSTRACT
  4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988 (244 B).
  All four matched on re-hash; core untouched.
- Method: copied core sources/assets to this dir; explanation layer only
  rewritten in French via scratch map.json + apply_map.py (two-phase count
  verification, abort without writing on mismatch). Spanish core layer
  (articles, headlines, stems, keys, model text, TO-FILL slots, 29-N
  proclamation wording) byte-identical except: translation keys 137/138
  (Chinese model answers -> French), the two reverse-translation stems
  139/140 (Chinese prompt -> French, Spanish keys unchanged), and Q150
  registry key (Chinese -> French; printed note only, as in the core).
- Layout fixes after first build (French wider than Chinese): P1
  bridge/box glosses shortened (FLOW OVERFLOW cleared); P3 exercises and
  P8 keys shortened; five box titles shortened (boxtitle DEFECT 5 -> 0).
- Takeover 2026-12-14 (first builder killed by restart drain after SVG
  generation, before render): build re-run reproduced the 8 SVGs
  byte-identical; all gates re-run with identical results; French layer
  re-read in full via core-vs-edition text diff (482 changed lines, no
  CJK ideographs); render + webpdf + JPEG compression done under
  tools/render.lock.d; 8 cards visually checked. Stale core copies that
  were sitting in this dir (La-Lucerna-VOL9.pdf, La-Lucerna-VOL9-web.pdf,
  2026-w52-es-es.text.md, core proofread-round2/3) moved to scratch
  core-copies-moved/, not deleted.
- TO-FILL: 10 slots carried over verbatim (P1x1, P2x2, P3x1, P4x4, P6x2).
  29-N: proclamation not complete at 14 Dec close; no party seats printed
  as official results — wording unchanged from the core.
- No insert, no commit, no push, index.json untouched, weekly-direct
  untouched.
