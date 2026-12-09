# FIX2-LOG — W51 pt-nl pre-round-2 fix (2026-12-08 ~23:14–23:35 UTC)

Fix agent: fix-pt-nl-de-word-dec08. Scratch (all logs/scripts):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-nl-de-word-dec08/`
Fix 1 (P8 bridge) is in `FIX-LOG.md` — untouched by this round.

## Fix 2 — German "Schreiben" leaked into the Dutch-reader edition

- **Defect:** the German word "Schreiben" appeared 3× in `content8.py` (Q150
  section label, `instr`, and the type check) and 1× in `text.md:1333`.
  The correct Dutch is "Schrijven" (0 occurrences before this fix).
- **Root cause:** the deceased builder's `map.json` copied the pt-de entry
  (`"Escreva" → "Schreiben"`); the resume builder verified "0 pending"
  against that same wrong map, so the leak passed the map check.
  Evidence: core-pt has `instr="Escreva"`; siblings use the reader's own
  language (pt-de "Schreiben", pt-en "Write", pt-es "Escribe", pt-fr
  "Écrivez", pt-it "Scrivi", pt-zh-cn "作文", pt-ko "글쓰기").
- **Fix (all three together — label + instr + type check, else the Q150
  branch breaks):**
  - `content8.py:111` `f.ex("B1", "Schreiben", …)` → `"Schrijven"`
  - `content8.py:112` `instr="Schreiben"` → `instr="Schrijven"`
  - `content8.py:139` `if e_["type"] == "Schreiben":` → `"Schrijven"`
  - `map.json` (fan-out scratch) lines 290 / 310 / 345, same three
    replacements, so the map stays the record (207 entries, still parses).
- **Sweep (no further leaks):** German-word scan over all `content*.py`
  and all map targets: the only hits were Portuguese core text ("das" =
  de+as, e.g. "mês das franquias") and Dutch relative pronouns ("die" =
  "de kandidaat die…", "de Kerstman die…", as the coordinator already
  cleared). All exercise type/instr labels are Dutch now
  (Zinnen aanvullen / Meerkeuze / Woorden combineren / Zinnen vormen /
  Herschrijven / Schrijven; instrs Beoordeel / Combineer de woorden /
  Herschrijf / Schrijven / Vul in / Zinnen vormen); no English or
  Portuguese instruction residuals. Log: `leak-sweep.log`.

## Fix 3 — text.md Q150 exposed the raw Portuguese registry key (coordinator flag, pt-ja round-2 catch)

- **Defect:** `text.md:1333` read
  `150. [B1] Schrijven — Texto modelo abaixo (Modeltekst hieronder (100 woorden))` —
  raw Portuguese registry key "Texto modelo abaixo" exposed to Dutch
  readers, no ✓. Correct (mirroring core `text.md:1984`
  `150. ✓ Texto modelo abaixo (100 palavras)` and the PDF renderer
  `content8.py:139-140` `{n}. ✓ {note}` branch):
  `150. ✓ Modeltekst hieronder (100 woorden)`.
- **Root cause:** `export_text_fanout.py` printed every answer as
  `{n}. [{level}] {type} — {key} ({note})` with no open-question branch.
- **Fix:** open-question branch in `export_text_fanout.py` (fan-out
  scratch): when `type == "Schrijven"`, the line is `{n}. ✓ {note}`.
  Re-exported `text.md`; full diff vs pre-fix `text.md` shows exactly
  ONE changed line (1333). No PDF re-render (PDFs were already correct);
  print / web / ABSTRACT SHAs verified unchanged before vs after.

## Rebuild (Fix 2; Fix 3 needed no rebuild)

- `run.py` (no lock held, per rule): rc=0, TOTAL 150, P8 exercises end
  y=949.15 col 3 (unchanged — same-length word swap), P8 image ends
  ~1243.3, P8 keys end col 3 y=2403, by type `{'Schrijven': 1}`.
  0 × FLOW OVERFLOW / HEAD TOO WIDE. Log: `run.log`.
- Render lock (WAITER protocol, `tools/render.lock.d/owner.txt`):
  driver started 23:17:01Z, waited behind fanout-pt-en-dec08,
  fix-ko-ru-r2-dec08, fanout-pt-fr-resume3, fanout-pt-zh-cn-dec08;
  claimed (attempt 118) 23:27:00Z; `render.py` rc=0 (23:27:41Z);
  `webpdf.py` rc=0 (23:28:20Z, 935,760 B, 48,769 text bytes); lock
  released by owner check 23:28:20Z. Log: `render.log`.
  No `mkdir lock.d`; `run.py` never ran while holding the lock.
- `export_text_fanout.py` re-run after Fix 3: rc=0, 150 exercises,
  registry keydiff vs core `[]`. Log: `export-text-q150fix.log`.

## Gates (re-run on the rebuilt edition)

- `gates_core.py`: 13/17 PASS — the same 4 FAILs as round 1, all the
  gate's hard-coded Portuguese furniture strings (`gates.log`).
- `gates_nl.py` (Dutch re-check): 4/4 PASS, top-strip gap 721.7px
  (`gates_nl.log`).
- `p8.py extract` (edition P8 SVG): 150/150, rc=0 (`p8-extract.log`).
- `p8.py compare` vs core: **BLOCKED — PARSE_FAIL on the CORE side,
  not this edition** (see blocker note below). `p8-compare.log`.
- `freeze.py diff`: p1–p7 byte-identical to round 1 (added CJK total 3,
  all U+3000 separators; added Latin = Dutch translation as expected);
  p8 delta changed (+232/−108 vs round 1 +189/−197) only because the
  core P8 reference SVG now holds 38 keys instead of 150 (blocker
  below). `freeze-diff.log`.
- `occlusion_audit.py` (real run, no `--selftest` flag; the tool's own
  built-in selftest passed first): 0 flags, rc=0 (`occlusion.log`).
- `three_way_check.py`: (a) registry keys vs core 150/150, diff=[];
  (b) p8 extract 150/150, registry vs printed keys 149/150 with only
  the documented Q150 ✓ exception; (c) key-in-article 64 checked,
  0 missing (`three-way.log`).
- Print vs web `pdftotext`: byte-identical, 48,769 bytes, simple and
  `-layout` (`print.txt`, `web.txt`).
- Abstract: `ABSTRACT.txt`, 1 line, Dutch, unchanged.
- "Schreiben": 0 in `content8.py`, `text.md`, all SVGs, print text,
  web text. "Schrijven": 3 in `content8.py` (:111/:112/:139), 1 in the
  P8 SVG / print / web text (the Q150 exercise label); Q150 keys line
  prints `150. ✓ Modeltekst hieronder (100 woorden)` — the ✓ branch
  works. (The only remaining "Schreiben" strings in the edition dir are
  inside `FIX-LOG.md` / this file as defect documentation, not
  reader-facing content.)

## BLOCKER (not caused by this fix; needs coordinator decision)

`tools/p8.py compare` cannot run right now: `core-pt/svg/p8-avaliacao.svg`
was overwritten at 23:22:05 UTC (p1–p7 at 22:37–22:38 UTC) by standalone
per-file runs — the P8 SVG now contains only P8's own 38 exercises,
renumbered 1–38, under a single `— Página 8 —` header, so
`p8.py extract` on the core fails `lines-split-fail`. Round 1's CLEAN
compare was against the pre-22:37 core SVG. This edition is unaffected
(extract 150/150; three-way (a)+(b) cover P8 equality instead).
I did **not** touch core-pt. Restoring the gate needs a full core-pt
rebuild via `run.py` in one process (coordinator's call).

## Final SHAs (sha256)

- `2026-w51-pt-nl.text.md`: `5ffe25482b0cde67dcc9365c3cc02922f3662e7c5631c3788a10f8564d92aac2` · 51,188 B
- `Lucerna-VOL8.pdf` (print): `87ef38cdb787021e472e1dcd42a70897288a6b88a7aba1b26af9357217bb1123` · 9,428,240 B · 8 pp · 1462.5×2025 pt
- `Lucerna-VOL8.web.pdf`: `12cc09c7822ab8042a46d015803ddf31f7febf8d866b69dd1e6ed1663bef5217` · 935,760 B · 8 pp · 48,769 text bytes
- `ABSTRACT.txt`: `d0a6976436b6842e35b8f0b3a4535272cb56d314df1e78d3e7028403c948e937` · 228 B · unchanged

## Not done (per task)

Nothing published, nothing committed, `/home/hatch/workspace/weekly-direct`
untouched, core-pt untouched, no other edition touched, no Discord.

---

# Round-2 fix — Q123 Dutch verb (2026-12-08, fix agent fix-pt-nl-r2-dec08)

## Problem (proofread-round2.md Issue 1, blocking)

Q123 answer note in Dutch read `Prijs hoopt niet op: gaat naar de quina.`
Core note: `O prêmio não acumula: vai para a quina.` ("the prize does not
accumulate, it goes to the quina"). Dutch "accumulate" as an intransitive
verb requires the reflexive form `zich ophopen`; without `zich` the line
reads as `hopen op` ("hope for"), which is nonsense. All ten sibling
editions translated it correctly; only nl was wrong.

## Root cause

Fan-out map entry mistranslated the note (missing reflexive `zich`);
the error flowed unchanged into content8.py, text.md, the P8 SVG and
both PDFs.

## Change (minimal — one word inserted, nothing else)

- `content8.py:37` (Q123 registry note): `Prijs hoopt niet op: ...` →
  `Prijs hoopt zich niet op: gaat naar de quina.`
- Fan-out map `scratch-fanout-pt-nl-dec08/map.json` entry 184 (1-based;
  0-based index 183): same one-word change; diff vs pre-fix map is
  exactly that one line.
- Re-exported `text.md` via `export_text_fanout.py` (stub bslib4; shipped
  SVG untouched by the export): diff vs pre-fix text.md is exactly ONE
  line (`:1279`); 51,188 → 51,193 B.
- Rebuilt under the render lock (waiter protocol; lock held by
  fix-ko-fr-r2-dec08 at start, claimed 23:56:39Z, released 23:58:41Z):
  `run.py` (exit 0) → `render.py` (exit 0, cards + print PDF) →
  `webpdf.py` (exit 0, web PDF). Old string `hoopt niet op` now 0× in
  content8.py / text.md / P8 SVG / print text / web text.
- No other edition, no core-pt, no git operation, nothing published,
  nothing deleted. "Schreiben" leak and Q150 fixes from round 1 were
  not touched (independently confirmed still fixed by R2).

## Verification (all re-run after the fix)

- `run.py`: 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- `p8.py extract`: edition P8 150/150, core P8 150/150.
- `p8.py compare` vs core P8 (sha `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`,
  unchanged): CLEAN, missing=[] extra=0 keydiff=[].
- `occlusion_audit.py`: self-test OK (6 classes fired); real run 0 flags.
- `freeze.py baseline` (core rebuild): 8/8 SVGs byte-identical; shipped
  core SVGs unchanged by the run.
- `freeze.py diff` vs core: added CJK 3 (all U+3000 separators); added
  Latin 418 (all Dutch explanation layer) — identical totals to R2.
- `gates_nl.py`: 4/4 PASS (top-strip gap 721.7px).
- print vs web `pdftotext`: byte-identical (48,774 B, simple and
  -layout); both PDFs 8 pages.
- Print PDF text vs R2's pre-fix print text: exactly ONE line differs
  (the Q123 line).
- P8 last body line y1 = 1915.62pt (same as R2); footer band starts
  ~1958.6pt; 43pt clear, no intrusion.
- Visual: P8 card viewed (full page + 2× crop of Q123 line):
  `123. B — Prijs hoopt zich niet op: gaat naar de quina.` on one line,
  no overflow/clipping; RESPOSTAS 1–150 all present; Q150 ✓ in place;
  footer clean.

## New SHAs (sha256)

- `2026-w51-pt-nl.text.md`: `e92ce4fb671a8784b4ac50b8ba11e3cfcf60fd2f79d616a49ab22b2406e09ef2` · 51,193 B
- `Lucerna-VOL8.pdf` (print): `f9c68d9607c3b53aa5c249832c8672221ac730c1ac526bdfd8ce9480b0aecf3e` · 9,428,240 B · 8 pp
- `Lucerna-VOL8.web.pdf`: `57acc5e379b6b5a489d85ecda9c7bc306a2668f452d8483932aac898e485ad87` · 935,754 B · 8 pp · 48,774 text bytes
- `ABSTRACT.txt`: `d0a6976436b6842e35b8f0b3a4535272cb56d314df1e78d3e7028403c948e937` · 228 B · unchanged

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-nl-r2-dec08/`
(render.log, export-text.log, p8-extract/compare, occlusion, freeze-baseline/diff,
gates_nl, print/web text, sha-before/after, q123-crop.png, p8-bottom.png)
