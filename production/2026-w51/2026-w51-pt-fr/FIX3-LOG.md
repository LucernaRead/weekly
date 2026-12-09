# FIX3-LOG — W51 pt-fr round-3 fix (Q98 answer key singular → plural)

## Defect (found in proofread round 3 independent, 2026-12-08)

- **Location:** `2026-w51-pt-fr.text.md:1229`, P8 answers area line 98, both PDFs p8,
  edition registry `content56.py:234`.
- **Symptom:** the exercise stem is `As ___ por covid-19 estão crescendo em dez estados.`
  (plural article `As` + plural verb `estão`), but the printed key was singular
  `internação`, yielding the ungrammatical `As internação … estão crescendo`.
  The article itself (P6, first paragraph) says `as internações … estão crescendo`.
- **Root cause:** the key was copied from the word-bank citation form
  (`internação · linhagem · adesão · reforço`), which is singular by design;
  only a key-vs-stem agreement check catches it. The same defect exists in
  core-pt `content56.py:234` — **the core was deliberately NOT changed**
  (core-pt is FINAL, not reopened); this fix is an in-map correction in this
  edition only, per dispatch.

## Fix (edition only; core untouched, no other edition touched)

- `content56.py:234`: key `internação` → `internações`;
  note `internação = l'hospitalisation` → `internações = l'hospitalisation`
  (French gloss stays the mass noun `l'hospitalisation`, self-consistent
  with the plural Portuguese key; P8 line now reads
  `98. internações — internações = l'hospitalisation`).
- Fan-out map kept in sync: `scratch-fanout-pt-fr-dec08/map.json` entry 159
  (new side) and `gen_map.py` FR_NOTES 98 updated to the same plural note.
  Core side of the map pair unchanged.
- **Not changed (by design):** word-bank box `content56.py:231`
  (`internação · linhagem · adesão · reforço`) and gloss line `content56.py:126`
  stay singular citation forms; text.md:669 and :773 unchanged; Q150 and all
  other answers untouched.
- Re-exported text.md with `scratch-fix-pt-fr-r3-dec08/export_text_fix3.py`
  (stub-bslib4 export, same as FIX2; registry keydiff vs core now `[98]`,
  the deliberate deviation below).
- Re-rendered under the render lock (`render_driver_fix3.sh`):
  run.py → render.py → webpdf.py, all exit 0, lock claimed 2026-12-09T00:01:13Z
  and released 2026-12-09T00:02:22Z.

## Deliberate deviation — p8 compare keydiff=[98]

- Post-fix `p8.py compare` (core vs edition P8 SVG, total 150): status CLEAN,
  missing=[] extra_count=0 uncertain=[] **keydiff=[98]**.
- This is **deliberate and accepted**: the edition key `internações` corrects
  the core's singular `internação` for this stem; it is an in-map correction,
  same pattern as ko-fr R2's accepted keydiff=[137,138,139] (French-note
  differences). The noted set is still 150/150 on both sides; nothing is
  missing or extra.

## Verification (all gates re-run post-fix)

- text.md diff vs pre-fix: exactly ONE line changed (line 1229, Q98);
  1333 lines, byte-identical elsewhere. Word-bank lines 669/773 unchanged.
- run.py: 0 FLOW OVERFLOW / 0 HEAD TOO WIDE, exit 0; registry 150 exercises.
- SVG determinism vs pre-fix SHAs: p1–p7 byte-identical, only p8 changed.
- `p8.py extract` (edition P8 SVG, total 150): noted set = **150 of 150**.
- `p8.py compare`: CLEAN, keydiff=[98] (deliberate, see above), rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent), **0 flags**, rc=0.
- `freeze.py baseline` (core-pt rebuild): **8/8** byte-identical, rc=0;
  core integrity re-verified unchanged by the run.
- Print vs web `pdftotext`: byte-identical, plain and `-layout`
  (48,936 bytes each); both PDFs **8 pages**.
- Answers cross-check (text.md Answers 1–150 vs print-PDF P8 answers):
  150 vs 150, numbers continuous 1–150; the single loose diff is Q150,
  the known joiner/footer artifact already documented in round 3
  (not a real difference). Q98 matches at all three levels.
- PDF text: `98. internações — internações = l'hospitalisation` in both PDFs;
  0 occurrences of the old singular Q98 line; Q150 `✓` intact; word-bank
  singular forms intact in both PDFs (`Note — internação — …`,
  `Utilisez les mots de l'encadré : internação · …`).
- Visual: P8 card viewed whole + Q98 crop + footer crop — Q98 line clean,
  neighbours 97/99/100 unchanged, no overflow/clipping; last line 118
  clear of the footer rule; footer `Page 8 sur 8` intact.

## SHA-256 (old → new)

| file | bytes old → new | sha256 old → new |
|---|---|---|
| `2026-w51-pt-fr.text.md` | 51,647 → 51,649 | `6f6c54c4…0471` → `93c45df4c8fd54e332b6aa60f6025b03c6eff0bb608b4f8e937ac9b09c287261` |
| `Lucerna-VOL8.pdf` (print) | 9,429,135 → 9,429,137 | `38f05942…82f0` → `cf560a233f2eed5e91e44d7cc25f8ac662fc35618dda7a1cfe728dd42322db96` |
| `Lucerna-VOL8.web.pdf` | 936,691 → 936,687 | `333171da…0947` → `be75888c4edcee03cb4b2ba6d450438604725dff4d0cd2375199f0c9ce94f89a` |
| `ABSTRACT.txt` | 488 → 488 (unchanged) | `26d03af1d97935e5d0dbeb64208c80ea5f2c93085d4957f521ea05b11266e5d4` (unchanged) |

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-fr-r3-dec08/`
(export_text_fix3.py, export-fix3.log, text-old.md, text-fix3.md,
render_driver_fix3.sh, render-fix3.log, svg-pre-fix.sha256,
p8-extract-fix3.json/log, p8-compare-fix3.json/log, occlusion-fix3.json/log,
freeze-baseline.log, print.txt, web.txt, print-layout.txt, web-layout.txt,
answers-compare-fix3.log, q98-crop.png, p8-footer-crop.png)

No git operations, no publish, nothing deleted.
