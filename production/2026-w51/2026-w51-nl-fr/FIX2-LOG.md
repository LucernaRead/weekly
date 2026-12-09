# FIX2-LOG — 2026-w51-nl-fr (round-2 fix, 2026-12-09)

Fix agent for the independent round-2 proofread (`proofread-round2-independent.md`,
verdict NOT FINAL — 3 issues). All three fixed, all in-map, edition dir only.
No git commands run, nothing published, nothing deleted outside the fix scratch dir.

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-fr-r2-dec08/`
(all logs, scripts, crops, before/after exporter copies there).

## Pre-fix SHAs (verified = R2 report, 2026-12-09 00:54 UTC build)

| File | Size | SHA-256 |
|---|---|---|
| Print `Lucerna-VOL8.pdf` | 20,751,355 B | `ea4003a04527ac948b96a0d50ec8e58992cee58505cc629107f38c69c553479f` |
| Web `Lucerna-VOL8.web.pdf` | 1,580,336 B | `1dde990afaec1485664d61654d0a73775a14df9967169aa96205a81ac81fd754` |
| Text `2026-w51-nl-fr.text.md` | 43,164 B | `3a4b63606a1ee921bc941df2941d781c7aeee0a3df8a3f78bd4873e13475cef6` |
| `ABSTRACT.txt` | 292 B | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |

## Fix 1 (BLOCKING) — 13 section heads missing from `.text.md`

### Root cause — verified independently before fixing
The builder's exporter `textmd_nl.py` (in `scratch-fanout-nl-fr-dec08/`) uses
`is_prose()`, whose Latin branch required an ASCII space (`" " in s.strip()`).
All 13 missing heads use only the ideographic space U+3000 as separator.
Direct test against the unpatched exporter:

- `is_prose("E\u3000VERTAAL") == False`, same for all 13 head forms
  (`A\u3000BEGRIJPEN`, `B\u3000WOORDEN`, `C\u3000CIJFERS`, `D\u3000WOORDEN`,
  `D\u3000REKENEN`, `A2\u3000DECEMBERWOORDEN`, `B2\u3000ALS-ZINNEN`)
- Controls with ASCII spaces: `is_prose("D\u3000MAAK DE ZINNEN") == True`,
  `is_prose("B\u3000WOORDEN UIT DE TEKST") == True`

Heads are deduped per (page, string), so this was a filter drop, not a dedup
collision — same conclusion as R2, re-proven here.

### Patch
`scratch-fanout-nl-fr-dec08/textmd_nl.py`, `is_prose()` only: normalize
U+3000 to an ASCII space for the space/length tests
(`t = s.replace("\u3000", " ")`, then test `t` in both the Latin branch and
the `short_ok` branch). The raw string is kept everywhere else (output,
dedup norm already collapses U+3000 via `\s+`). Guards unchanged — verified
still rejected after the patch: `31 AGO.`, `R$ 120`, `2026`, `assets/x`,
single letters. Original exporter backed up as `textmd_nl.py.ORIGINAL` in the
fix scratch; patched copy saved as `textmd_nl.py.PATCHED` alongside it.
(The exporter lives in the fan-out scratch dir, not the edition dir; no
exporter copy was added to the edition dir.)

### Regeneration
- `python textmd_nl.py <edition dir> 2026-w51-nl-fr <out> "VOL.8 · Dutch text · French explanations"` → 491 items (was 476).
- The +15 = the 13 heads **plus 2 top-band titles from the same defect class**:
  `CULTUUR　CULTURE` (P3, `content34.py:12` `p.band`) and `SPORT　SPORT` (P4,
  `content34.py:115` `p.band`) — both printed on the page (confirmed in SVG),
  both dropped by the same U+3000-only separator. Restoring them is the same
  fix, not scope creep; the diff was inspected line by line and contains
  nothing else (see below).
- Answers appendix re-attached byte-for-byte from the shipped file's tail;
  `append_answers.py ... "Page {}" --validate` → **VALIDATE OK (2273 chars,
  150 entries)**. Blank-line structure before `## Answers` preserved exactly
  as shipped.

### Diff of regenerated text.md vs shipped (before Answers)
Exactly: 2 changed lines (the Fix 2 banner, the Fix 3 name) + 15 added lines
(13 heads + 2 band titles). Nothing else.

### Verification of the regenerated text.md
- All 13 heads present, on the right pages: `A BEGRIJPEN` ×4 (P2, P3, P4, P5),
  `B WOORDEN` (P2), `C CIJFERS` (P2), `D WOORDEN` (P2), `D REKENEN` (P3),
  `B BEGRIJPEN` + `C WOORDEN` (P6), `A2 DECEMBERWOORDEN` + `B2 ALS-ZINNEN`
  (P7), `E VERTAAL` (P8).
- Q137–140 stems now file under `E VERTAAL` (P8): `Buma haalt de deadline van
  17 december niet. → ___`, `PSV staat bovenaan met 35 punten. → ___`,
  `Les vacances de Noël commencent le samedi 19 décembre. → ___`,
  `La Première Chambre ne peut qu'adopter ou rejeter le plan fiscal, pas le
  modifier. → ___` — matching registry Q137–Q140 keys. The P8 `D MAAK DE
  ZINNEN` block now holds only its 4 word-order items; no translation stem
  remains misfiled there.

## Fix 2 (minor) — P1 banner missing conjunction

`content12.py:28`: `Cette semaine : la liste complète du Top 2000　la 17e
journée d'Eredivisie` → `Cette semaine : la liste complète du Top 2000 et la
17e journée d'Eredivisie` (the U+3000 separator replaced by normal spaces +
`et`). Re-rendered P1; visually checked the crop (`crop-p1-banner.png` in
scratch): single line, no collision, clear margin inside the dark band.
The banner now renders as one SVG text node (was two nodes + a bare U+3000
node) — this is also why the spill OBSERVE count drops by 1 (see gates).

## Fix 3 (minor) — P4 darts name spelling

`content34.py:126`: `José Marquês` → `Jose Marques`.

### PDC verification (done independently by web search, 2026-12-09)
PDC's own spelling is **Jose Marques** — no accents anywhere:
- pdc.tv, "Littler to play Kist at Paddy Power World Darts Championship"
  (2026-11-30): draw line `(6) Michael van Gerwen v Jose Marques`;
  "Michael van Gerwen will open his challenge … against Portuguese debutant
  Jose Marques".
- tv.pdc.tv, "2026/27 Paddy Power World Darts Championship field confirmed":
  `Jose Marques (Portugal) – Mediterranean Qualifier`.
- production.pdc.tv, "Mawson, Marques & Ostlund qualify for World
  Championship": "Gary Mawson, Jose Marques and Anton Ostlund were the
  latest players to secure qualification…".
- Corroborated by dartsnews.com draw/schedule and schedule pages (all
  `Jose Marques`).
- Note: one Portuguese outlet (brifing.si) writes `José Marquês` — that is
  the Portuguese-accented form, not the PDC form. R2's suggested fix was
  `José Marques`; I followed the PDC's own spelling exactly (`Jose
  Marques`), since the article reports the PDC draw. No other `José` /
  `Marquês` occurrence remains in any edition source file.
- Re-rendered P4; visually checked the crop (`crop-p4-darts.png`): "…en
  Michael van Gerwen tegen Jose Marques (vrijdag 18 december, avondsessie)."
  No reflow: the paragraph wraps at the same points (freeze diff shows
  exactly one added + one removed segment on P4, the renamed node).

## Re-render (render 4)

- Waited for the shared render lock (held by fix-nl-ja-r2-dec08 until
  01:21:08Z), claimed it as `fix-nl-fr-r2-dec08`, rendered in the builder's
  build copy (`scratch-fanout-nl-fr-dec08/build`, synced with the two fixed
  content files), copied svg/cards/both PDFs back to the edition dir,
  released the lock. Driver: `render_driver_fix2.sh`, log `render-fix2.log`.
  (Driver note: one cosmetic `xargs: log: No such file or directory` line —
  a logging one-liner bug in my driver script; the `!!` overflow check itself
  ran and passed, and I re-verified `grep -c "!!"` = 0 on the log directly.)
- `run.py`: exit 0, **0 `!!` overflow markers, TOTAL 150, ALL DONE**.
- `render.py`: exit 0. `webpdf.py`: exit 0.
- `registry.json` unchanged by the render (SHA `c0e929fe…` before and after;
  neither fix touches an `.ex` call).

## Gates re-run after the fixes (all in fix scratch)

| Gate | Result |
|---|---|
| freeze baseline (core re-render) | **8/8 SVGs byte-identical**, rc=0; shipped core SVGs unchanged |
| freeze diff `--strict-cjk` | rc=0; **added CJK 0**; added Latin 424 (same total as R2). Per-page deltas vs R2 fully explained: P1 +35/−68 (was +37) — banner is now one node instead of two + a bare U+3000 node; P4 +36/−64 (was +35/−63) — the renamed darts node. P2/P3/P5/P6/P7/P8 identical to R2. JSON-level diff confirms no other string changed. |
| p8 extract (core + edition) | **150/150 both**, rc=0 |
| p8 compare | **CLEAN**, missing=[] extra_count=0 uncertain=[] **keydiff=[137, 138]** (expected — reader-language translation answers) |
| occlusion selftest | OK (all 6 planted classes fired, clean controls silent) |
| occlusion real run | **0 flags, NEW vs core: 0** |
| boxtitle_check | **0 DEFECT, 1 OBSERVE** — inherited P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, identical in core |
| spill_sweep | **1 SPILL, 74 OBSERVE** (rc=1 from the inherited SPILL alone) — the SPILL is the adjudicated P2 facts-box `lijnnummers IC, ICD en S.` +7.77 px, identical in core. OBSERVE 75→74 is exactly the vanished banner second-line candidate (see Fix 2). |
| pdftotext `-layout` print vs web | **byte-identical, 112,584 bytes each**, both PDFs 8 pages. Whitespace-normalized diff vs R2's print text shows exactly the 2 intended content changes (banner, name); the +36 raw bytes vs R2 are `-layout` column-padding shifts from the banner becoming one line. |
| p8 baseline (PyMuPDF span origins) | last content baseline y_pdf=1902.98 pt → **y_svg=2537.30 px** (clearance 22.70 px to bottom 2560), footer 2624 px, min key font 10.125 pt — identical to R2 |
| D2 eaten-space scan (own script, re-pointed at the NEW files) | **0 eaten adjacencies** in SVG text nodes and in both PDF text layers; 16 spaced CJK↔Latin boundaries in each PDF layer, print/web sets identical. (First run of the R2 script scanned R2's old txt files — its paths are hardcoded to the R2 scratch dir; caught and re-run against the new files as `d2_scan_fix2.py`.) |
| token-aware key-in-article check, full 150 (R2's `r2_keycheck.py`, re-run from scratch) | **150/150 accounted: STRICT 96, CROSS 32, INFLECT 9, COMPUTED 3 (Q46/Q85/Q87), MATCH 8, EXEMPT 1 (Q150), MISS 1** — the MISS is Q97 `Het kabinet besloot op 4 december.` (`besloot` is a stem-supplied word; fact grounded in P6), same adjudicated case as R2. Registry-from-source vs registry.json diffs: NONE; core vs edition diffs: only Q137/Q138/Q150 keys (expected). |
| visual check | P1 banner crop + P4 darts crop viewed (see Fix 2 / Fix 3) — both clean |

## Post-fix SHAs

| File | Size | SHA-256 |
|---|---|---|
| Print `Lucerna-VOL8.pdf` | 20,751,355 B | `683dd67da773486686528069c4ad72b79c897568a2e53acca3a02bac8efe79a1` |
| Web `Lucerna-VOL8.web.pdf` | 1,580,333 B | `34a6b8ed23d6808841d564f7193dcba1b936fd2c94f78c5a215eacb2040a2218` |
| Text `2026-w51-nl-fr.text.md` | 43,361 B | `cc3482172503a96c7f6f0b0855c05b4f68ab58cbba723957399ef027e468daac` |
| `ABSTRACT.txt` | 292 B (unchanged) | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |

Print PDF is the same byte size as before (20,751,355) with a different SHA —
the text changes are tiny against the embedded images. Web PDF is 3 bytes
smaller (accented name 14 bytes → 12 bytes, banner U+3000 3 bytes → ` et`
3 bytes).

## Changed files (edition dir)
`content12.py` (banner), `content34.py` (darts name),
`2026-w51-nl-fr.text.md` (regenerated), `svg/*.svg` + `cards/*.png` (re-rendered;
only P1/P4 content changed — verified via freeze diff), `Lucerna-VOL8.pdf`,
`Lucerna-VOL8.web.pdf`, this log. `registry.json`, `ABSTRACT.txt`, core-nl:
untouched.
