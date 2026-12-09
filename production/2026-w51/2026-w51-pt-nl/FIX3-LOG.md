# FIX3-LOG — W51 pt-nl round-3 fix (Q98 key + Q112 note + P4 strip dates)

Fix agent: fix-pt-nl-r3-dec08. Scratch (all logs/scripts/crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-nl-r3-dec08/`
Fixes 1–2 from the R3 brief (`brief-fix-pt-nl-r3-dec08.md`); fix 3 added by
parent decision 2026-12-09 00:35 UTC (recorded in run-log) — one agent, all
three fixes, one combined re-render, one fresh round (R4). Core-pt NOT
touched for any of the three. No git operations, no publish.

Pre-fix SHAs (coordinator-verified, match the R3 report):
- `2026-w51-pt-nl.text.md`: `e92ce4fb671a8784b4ac50b8ba11e3cfcf60fd2f79d616a49ab22b2406e09ef2` · 51,193 B
- `Lucerna-VOL8.pdf` (print): `f9c68d9607c3b53aa5c249832c8672221ac730c1ac526bdfd8ce9480b0aecf3e` · 9,428,240 B
- `Lucerna-VOL8.web.pdf`: `57acc5e379b6b5a489d85ecda9c7bc306a2668f452d8483932aac898e485ad87` · 935,754 B
- `ABSTRACT.txt`: `d0a6976436b6842e35b8f0b3a4535272cb56d314df1e78d3e7028403c948e937` · 228 B

## Fix 1 — Q98 answer key singular → plural (blocking, R3 Issue 1)

- **Defect:** stem `As ___ por covid-19 estão crescendo em dez estados.` (plural
  `As` + `estão`) but the key was singular `internação`; the article itself
  (P6, first paragraph) says `as internações … estão crescendo`.
- **Fix (edition only, in-map):**
  - `content56.py:234`: key `internação` → `internações`;
    note `internação = een ziekenhuisopname` → `internações = een ziekenhuisopname`
    (Dutch gloss stays the mass noun, self-consistent with the plural key —
    same approach as the pt-fr fix, which kept `l'hospitalisation`).
  - `text.md:1229` re-exported: `98. [B2] Zinnen aanvullen — internações (internações = een ziekenhuisopname)`.
  - Fan-out map kept in sync: `scratch-fanout-pt-nl-dec08/map.json` entry 159
    (new side) and `gen_map.py` / `transform_genmap.py` NL_NOTES 98 updated
    to the same plural note. Core side of the map pair unchanged.
  - **Not changed (by design):** word-bank box `content56.py:231`
    (`internação · linhagem · adesão · reforço`) and gloss line `:126` stay
    singular citation forms; `text.md:669` / `:773` unchanged.
- **Root cause:** the key was copied from the word-bank citation form; only a
  key-vs-stem agreement check catches it. The same defect exists in core-pt
  `content56.py:234` — the core was deliberately NOT changed (standing
  coordinator adjudication 2026-12-09 00:01/00:04 UTC, already applied to the
  pt-fr and pt-zh-tw fixes; the R3 report's suggestion to fix core-pt first
  is OVERRULED). Whether the other FINAL pt editions and/or core-pt get
  corrected is a PARENT call, not this fix's.
- **Expected consequence:** `p8.py compare` now shows deliberate
  `keydiff=[98]` (see below).

## Fix 2 — Q112 answer note mistranslates the grammar term (minor, R3 Issue 2)

- **Defect:** `text.md:1257` read `«quando» + toekomende tijd vraagt om «estrear»`;
  Dutch `toekomende tijd` is just "future tense" — it drops `do subjuntivo`
  (subjunctive), the key qualifier. P7 B2 column itself teaches
  `O FUTURO DO SUBJUNTIVO`, and sibling notes Q109–Q111 all keep
  `futuro do subjuntivo`.
- **Fix (edition only, in-map):**
  - `content7.py:59` (Q112 is a P7 exercise, not P8): note →
    `«quando» + futuro do subjuntivo vraagt om «estrear»` (keeps the
    Portuguese term, matching Q109–Q111).
  - `text.md:1257` re-exported to the same wording.
  - Fan-out map kept in sync: `map.json` entry 173 (new side) and
    `gen_map.py` / `transform_genmap.py` NL_NOTES 112 updated.
  - Keys unchanged, so `p8.py compare` must stay CLEAN apart from the
    deliberate keydiff=[98] from Fix 1 — it does (see below).

## Fix 3 — P4 day-strip dates wrong for two matches (parent addition, 2026-12-09 00:35 UTC)

- **Defect:** the P4 fixture table `O FIM DA TEMPORADA, DIA A DIA`
  (`content34.py:152-160`) dated two matches on the wrong day:
  - Benfica 4 × 0 Nacional listed as `Dom 06.12`; played **Sat 5 Dec 2026**.
  - Grêmio 1 × 0 Mirassol listed as `Dom 06.12`; played **Wed 2 Dec 2026**
    (Brasileirão round 38).
- **Independent verification (this fix, before changing anything):**
  - `date -d`: 2026-12-02 = Wednesday, 2026-12-05 = Saturday,
    2026-12-06 = Sunday.
  - Benfica–Nacional: Sky Sports live commentary `05.12.2026`
    (CD Nacional 0, Benfica 4); Sportradar `Nacional da Madeira vs SL Benfica …
    Saturday, 5 December 2026`; sportmetrics.org `Kick-off Saturday 5 December
    2026, 15:30 UTC · Nacional 0–4 Benfica`, Primeira Liga matchday 13.
  - Grêmio–Mirassol: Sportradar `Gremio vs Mirassol … Matchday 38 on Wednesday,
    2 December 2026`, winner Grêmio 1-0; Stadiro `Wednesday 2 December 2026,
    21:30 Brazilian time · Arena do Grêmio`; OneFootball `On Wednesday night
    (2), the team … beat Mirassol 1–0 … in the 38th and final round`.
    (Some sources list 3 Dec 00:30 UTC — the same kick-off, 21:30 BRT on
    2 Dec; the strip uses local dates, so `Qua 02.12` is correct.)
  - The P4 article text itself needed no change: `Na jornada do fim de semana
    de 5 e 6 de dezembro … o Benfica goleou o Nacional por 4 a 0` is still
    true (Sat 5th), and the Grêmio sentence carries no date.
- **Fix (edition only, in-map; listed separately, rows reordered chronologically):**
  - `content34.py` rows now: `Sáb 21.11` Palmeiras–Flamengo; `Qua 02.12`
    Flamengo–Chapecoense; `Qua 02.12` **Grêmio 1 × 0 Mirassol** (moved up);
    `Sáb 05.12` Braga/Porto; `Sáb 05.12` **Benfica 4 × 0 Nacional** (moved up);
    `Dom 06.12` Palmeiras–Grêmio (unchanged — the Copa final really was Sun 6th);
    `Dom 24.01` Supercopa (unchanged). Still 7 rows; the other 5 rows are
    byte-identical, only the two dates + row order changed.
  - No map entry covers the strip rows (they are core Portuguese text passed
    through untranslated; the only `Benfica 4 × 0` map entry is the Q51 note,
    untouched), so no map sync was needed for this fix.
  - `text.md` strip lines re-exported: `Qua 02.12` ×2, `Sáb 05.12` ×2,
    `Dom 06.12` ×1.
- **Note:** the same two wrong dates are in core-pt `content34.py:156,158`
  and therefore in all 11 pt editions. Core-pt NOT touched; whether the
  other editions get corrected is a PARENT call.

## Rebuild (all three fixes, one combined render)

- Re-exported `text.md` with `scratch-fix-pt-nl-r3-dec08/export_text_fix3.py`
  (stub-bslib4 export, same as FIX2): rc=0, 150 exercises, registry keydiff
  vs core `[98]` (the deliberate Fix 1 deviation). Full diff vs pre-fix
  `text.md`: exactly the strip reorder (Grêmio row up to `Qua 02.12`,
  Benfica row `Dom` → `Sáb`) + lines 1229 (Q98) + 1257 (Q112). Nothing else.
- `run.py` (no lock held): rc=0, TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO
  WIDE, P8 keys end col 3 y=2403 (unchanged). SVG determinism vs pre-fix
  SHAs: p1/p2/p3/p5/p6/p7 byte-identical; **only p4 + p8 changed**.
- Render lock (WAITER protocol, `tools/render.lock.d/owner.txt`):
  driver started 00:24:5xZ, waited behind a stale fanout-nl-it-dec08 lock
  (holder pid dead; removed by the driver once older than 30 min), then
  fix-pt-en-r2-dec08 and fanout-nl-ja-dec08; claimed (attempt 262)
  00:48:12Z; `render.py` rc=0 (00:48:36Z); `webpdf.py` rc=0 (00:48:56Z);
  lock released by owner check 00:48:56Z. Log: `render-fix3.log`.
  No `mkdir lock.d`; `run.py` never ran while holding the lock.

## Deliberate deviation — p8 compare keydiff=[98]

- Post-fix `p8.py compare` (core vs edition P8 SVG, total 150): status CLEAN,
  missing=[] extra_count=0 uncertain=[] **keydiff=[98]**.
- This is **deliberate and accepted**: the edition key `internações` corrects
  the core's singular `internação` for this stem; it is an in-map correction,
  same pattern as ko-fr R2's accepted keydiff=[137,138,139] (and the pt-fr /
  pt-zh-tw Q98 fixes). The noted set is still 150/150 on both sides; nothing
  is missing or extra.

## Verification (all gates re-run post-fix)

- `p8.py extract` (edition P8 SVG): 150/150, rc=0; (core P8 SVG): 150/150,
  rc=0; core P8 SHA `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`
  (unchanged from R3).
- `p8.py compare`: CLEAN, keydiff=[98] (deliberate, see above), rc=0.
- `three_way_check_fix3.py`: (a) registry keys vs core 149/150, diff only
  Q98 (deliberate); (b) registry vs printed keys 149/150, mismatch only
  Q150 ✓ (design); (c) key-in-article 64 checked, 0 missing.
- Answers cross-check (registry 1–150 vs print-PDF P8 block, full
  `N. key — note` strings): **150/150 found, 0 missing**.
- `freeze.py baseline` (core-pt rebuild): **8/8** byte-identical, rc=0;
  core integrity re-verified unchanged by the run.
- `freeze.py diff` vs core: added CJK total 3 (all U+3000 separators, same
  as R3); added Latin 420 (R3: 418; +2 = the two corrected strip dates now
  differing from core: extra `Sáb 05.12` + extra `Qua 02.12`; p4 +33/−33 vs
  fan-out +31/−31, all other pages identical to fan-out). No other drift.
- `occlusion_audit.py` (real run, no `--selftest` flag; the tool's own
  built-in selftest passed first, 6 classes fired): **0 flags**, rc=0.
- `gates_nl.py` (Dutch re-check): **4/4 PASS**, top-strip gap 721.7px.
- Print vs web `pdftotext`: **byte-identical, 48,782 bytes**, simple and
  `-layout`; both PDFs **8 pages**, 1462.5×2025 pt.
- PDF text: `98. internações — internações = een ziekenhuisopname` 1× in
  both PDFs; `112. B — «quando» + futuro do subjuntivo vraagt om «estrear»`
  1× in both; strip `Sáb 05.12` ×2 / `Qua 02.12` ×2 / `Dom 06.12` ×1 in both;
  old strings 0× (`98. internação — internação`, `toekomende tijd vraagt`).
- No regressions: Q123 `text.md:1279` still
  `Prijs hoopt zich niet op: gaat naar de quina.` (1× in both PDFs);
  Q150 `text.md:1333` still `150. ✓ Modeltekst hieronder (100 woorden)`;
  `content8.py:139` still `== "Schrijven"` in sync with :111/:112;
  `Schreiben` 0× in `text.md`. P8 last body line `116.` y1≈1915.6pt,
  footer band starts ~1958.6pt, ~43pt clear.
- Visual: P4 strip crop viewed — 7 rows chronological, both corrected dates
  in place, no overflow; P8 keys crop viewed — Q98/Q112/Q123/Q150 all correct
  on one line each, neighbours unchanged; P8 footer crop viewed — last line
  clear of the footer rule, footer intact. Crops: `p4-strip-crop.png`,
  `p8-keys-crop.png`, `p8-footer-crop.png`.

## SHA-256 (old → new)

| file | bytes old → new | sha256 old → new |
|---|---|---|
| `2026-w51-pt-nl.text.md` | 51,193 → 51,201 | `e92ce4fb…09ef2` → `6cdecb8f551223278c117d278e73b2fe2deddcf047ec06107d964ec986a4d937` |
| `Lucerna-VOL8.pdf` (print) | 9,428,240 → 9,428,238 | `f9c68d96…cf3e` → `5b9931684a167f2d6e66d3c7430bc47480ef91e81caceda2ae29ea569383c61c` |
| `Lucerna-VOL8.web.pdf` | 935,754 → 935,741 | `57acc5e3…ad87` → `3cc3aee389af946f4a605b82b4e1b313cd2f9f7b9f4ed3aee96602b99bc6ab6c` |
| `ABSTRACT.txt` | 228 → 228 (unchanged) | `d0a6976436b6842e35b8f0b3a4535272cb56d314df1e78d3e7028403c948e937` (unchanged) |

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-nl-r3-dec08/`
(`export_text_fix3.py`, `export-fix3.log`, `text-old.md`, `text-fix3.md`,
`dump_registry_fix3.py`, `registry.json`, `three_way_check_fix3.py`,
`three-way.log`, `render_driver_fix3.sh`, `render-fix3.log`, `run2.log`,
`svg-pre-fix.sha256`, `sha-before.txt`, `sha-after.txt`,
`p8-extract.json/log`, `p8-extract-core.json/log`, `p8-compare.json/log`,
`occlusion.json/log`, `freeze-baseline/`, `freeze-baseline.log`,
`freeze-diff.json/log`, `gates_nl.log`, `print.txt`, `web.txt`,
`print-layout.txt`, `web-layout.txt`, `answers-compare.log`,
`p4-strip-crop.png`, `p8-keys-crop.png`, `p8-footer-crop.png`)

No git operations, no publish, nothing deleted. Core-pt untouched.
