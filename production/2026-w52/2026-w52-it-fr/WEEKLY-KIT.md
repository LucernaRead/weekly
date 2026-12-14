# WEEKLY-KIT — 2026-w52-it-fr

Edition `2026-w52-it-fr` — Italian target × French reader. W52 cycle,
VOL.9, issue Dec 21–27, 2026. Fan-out of the Italian core
(`production/2026-w52/core-it/`, proofread-round3-independent FINAL,
whole round zero findings). Italian core layer byte-identical;
explanation layer in French.

## Core verification (before starting)

Core four SHA recomputed and matched dispatch exactly:
text 47,151 B ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b;
print 428,296 B 83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4;
web 358,207 B 59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f;
ABSTRACT 263 B 1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07.

## Build / reproduce

- Method: literal string map in scratch
  (`hidden_files/w52/scratch-fanout-it-fr/map.json`, 211 pairs / 442
  replacements) applied by `apply_map.py` (two-phase: every count
  verified on in-memory copies first, abort without writing on
  mismatch), plus `fix1.py` (4 French answer notes shortened so P8
  keys fit one line each; note 120 translated). Reference convention
  from W51 it-fr KIT: bilingual Italian+French furniture headings,
  French footer/badge/instructions/answer notes, Italian verb-form
  examples kept as examples, captions in target language (SOP §6).
- `bslib4.py` one it-fr divergence: `match_set` instruction at
  16.5 pt (long French wording clears the right column; W51 fix2).
- svglib variant latin (`_D5_READER = "latin"`).

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-fr
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
    # render under tools/render.lock.d + memory gate (available >= 500 MB)
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL9-it-fr.web.pdf
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
      <pre-jpeg print> Lucerna-VOL9-it-fr.pdf   # and likewise the web PDF

- `run.py`: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  P8-keys flow ends col 3 y=2484 (bottom 2552).
- Exercises 150: by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12,
  8:38}; levels A2 46 / B1 71 / B2 33; model 95 words. Same as core.
- TO-FILL: 11 markers preserved verbatim (text.md and 8 SVGs):
  Supercoppa result (P1); Dunesday bilancio ×3 (P1+P3); Serie A MD15
  Monday + standings note (P4 ×2 in text); MD16 results (P4);
  Alta Badia/3Tre results (P4); manovra votes (P6); Ballando winner
  (P5). Groups per core KIT §7 (7 groups).

## Files and SHA-256

- Print PDF `Lucerna-VOL9-it-fr.pdf`: 434,759 B,
  sha256 `d49d502c5ce3d58fa08fa32a70b1a620d9563a604aad1feeb13112002a7cf345`
  (flate_to_jpeg q80; <1 MB).
- Web PDF `Lucerna-VOL9-it-fr.web.pdf`: 364,688 B,
  sha256 `b814386116ea45229c65f2d20ddc97da19a20c95b16c0f7d9994d28abc3f0aa0`
  (tools/webpdf.py + flate_to_jpeg q80; real text layer).
- Text `2026-w52-it-fr.text.md`: 48,233 B, 1,788 lines,
  sha256 `167b3dfba055240192cea4108cc6db48d27fe82c748c5262c43a581ea7c177c0`.
- `ABSTRACT.txt` (French, one line, no ASCII double quote): 288 B,
  sha256 `0c280c046fb41d0ce534b8f62c7c8087a6f2441de0e2f5b7d4f1388fcc8d9a22`.
- Cards `cards/` P1–P8 PNG 1950×2700; SVG sha256:
  - p1-prima.svg aaf8d58e6a6f7c25d950d9959cdc659175f45985e197fe0ec86d007817a9479c
  - p2-vita.svg f0729c246c73d0bc677f9829e0dd21b74e5ef8bce5117cb113000f59391037a4
  - p3-cultura.svg 7e251df165b4299d42f8c1ae5f97de6611f7a1e982be2bda297e13320c87411c
  - p4-sport.svg abe0f41d9877de942f68b00e4b6a25eaa5d9133cdcd57b220318dc5dcf591e8c
  - p5-giovani.svg d8a5cd820bbea8bf1bd7a4afa39da391a4ca59373894df603dd88f6202e6f7c5
  - p6-approfondimento.svg c3a06be19df467965c9b6df163ce32b792329bb3c339aa3cdea447724dd17e49
  - p7-lingua.svg 37f9cd14f39525a50d66c20d7534efd936aa15877b0b591bd190e37da9eea1ec
  - p8-valutazione.svg 1eb1ead6d05284f59ed513745b967298c86df94a0ea73934686a6ff01505b235

## Measurements / gates (all rc=0, logs in scratch)

- freeze.py baseline (core-it): 8/8 SVGs byte-identical; core
  integrity re-hash unchanged.
- freeze.py diff (core vs edition): added CJK 44 characters, all
  U+3000 furniture separators (116 U+3000 total in edition SVGs);
  added Latin strings 378. Removed strings adjudicated: only
  explanation-layer/furniture/instruction/answer-note strings (by
  map construction; source diff inspected). No core article,
  headline, exercise body/option, caption or model text changed.
- p8.py extract --total 150: noted set 150/150.
- p8.py compare vs core P8: CLEAN, missing=[] extra=[] keydiff=[].
- occlusion_audit.py svg --core: selftest OK (6 planted classes
  fired, clean controls silent), 0 flags, NEW vs core 0.
- boxtitle_check.py: 24 titles, 203 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- spill_sweep.py: 29 boxes, 77 candidates, 0 SPILL, 77 OBSERVE.
- pdftotext print vs web: plain 49,385 B byte-identical;
  -layout 105,459 B byte-identical. Both PDFs 8 pages,
  1462.5×2025 pt. pdffonts web: embedded subset Newsreader +
  Noto Sans/Serif CJK SC (U+3000/symbols) + UnifrakturMaguntia.
- flate_to_jpeg q80: text layer byte-identical pre/post both PDFs;
  render mean-abs-diff worst page print 0.000045, web 0.000312
  (gate ≤0.0005).
- P8 minimum font (PyMuPDF): 9.75 pt print and web.
- P8 last answer baseline (real span origin, answers region):
  1902.30 pt = 2536.4 px (note 37), inside the 2560 guide.
- Dates/weekdays re-verified `date -d` Europe/Rome: 21 Mon …
  27 Sun Dec 2026; 31 Thu Dec; 2 Sat, 6 Wed, 7 Thu Jan 2027 —
  all as printed.
- All 8 cards visually inspected page by page (P8 re-inspected
  after note-120 fix): no overflow, overlap, footer intrusion,
  truncation or image/caption mismatch.

## Proofread

- Builder self-check round 1: `proofread-round1.md` — not FINAL
  (builder self-check only; independent round still required).
  One finding during the round (answer note 120 still Italian)
  fixed and rebuilt; final state rechecked.
- No git/insert/publish actions; index.json untouched.
