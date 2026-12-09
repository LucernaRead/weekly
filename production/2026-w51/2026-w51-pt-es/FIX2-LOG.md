# FIX2-LOG — 2026-w51-pt-es (round-2 fix, 2026-12-08)

Agent: fix-pt-es-q150-dec08. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-es-q150-dec08/`
(all scripts / logs / intermediates there; nothing in /tmp).

## 1. Defects (round-2 sole issue + coordinator-flagged text.md export defect)

### D1 — P8 answer zone, Q150 line missing ✓
Page header says "El ✓ marca la pregunta abierta", but the Q150 answer
line printed as:

`150. Texto modelo abaixo — Texto modelo abajo (100 palabras)`

No ✓, and the raw Portuguese registry key "Texto modelo abaixo" was
exposed in the key position to Spanish readers.

### D2 — text.md export, Q150 line (coordinator flag, pt-ja round-2 find, verified same here)
`2026-w51-pt-es.text.md:1333` printed:

`150. [B1] Redacción — Texto modelo abaixo (Texto modelo abajo (100 palabras))`

Same raw-PT-key exposure, no ✓. Core text.md:1984 prints
`150. ✓ Texto modelo abaixo (100 palavras)`.

### D3 — KIT doc error (recorded here per brief; corrected with this fix)
WEEKLY-KIT.md §6 said of the round-1 p8 compare:
"keydiff=[150] (Q150 prints as `✓ <note>` by design …)". That was a
misstatement: at round-1 Q150 did NOT print ✓ (see D1 — the ✓ condition
never fired). The KIT sentence has been corrected to say so (only that
one sentence changed; no other KIT content touched).

## 2. Root causes

- D1: the answer renderer in `content8.py:139` adds ✓ only when
  `e_["type"] == "Escreva"`, but the fan-out map translated Q150's type
  to `"Redacción"` (`content8.py:111`), so the condition never fired.
  pt-de does it correctly (condition `== "Schreiben"`, in sync with its
  translated type).
- D2: `export_text_fanout.py` printed every one of the 150 answers as
  `{n}. [{level}] {type} — {key} ({note})` with no open-question branch,
  so the registry key (kept in Portuguese by design) leaked into the
  reader-facing export.
- D3: round-1 adjudication assumed the ✓ printed because the renderer
  was *meant* to print it; nobody verified the printed line.

## 3. Fixes (only these)

1. `content8.py:139`: `if e_["type"] == "Escreva":` → `if e_["type"] == "Redacción":`.
   No change to type, key, note, or any other line.
2. `scratch-fanout-pt-es-dec08/export_text_fanout.py` (Answers loop):
   added the open-question branch — when `type == "Redacción"` the line
   prints `{n}. ✓ {note}`; all other 149 lines unchanged.
   Before/after copies in this fix scratch
   (`export_text_fanout.py.before` / `.fixed`).
3. `WEEKLY-KIT.md`: corrected only the one sentence named in D3.
4. Re-rendered P8 (full `run.py` + `render.py` + `webpdf.py`) and
   re-exported `.text.md`. No other source touched; core-pt untouched;
   no other edition touched; no git operations; no publish.

New Q150 lines (verified in SVG, both PDFs' text layers, and text.md):
- P8 answer zone: `150. ✓ Texto modelo abajo (100 palabras)`
- text.md:1333: `150. ✓ Texto modelo abajo (100 palabras)`

## 4. New SHAs (SHA-256, after FIX2)

| file | SHA-256 | bytes |
|---|---|---|
| `Lucerna-VOL8.pdf` (print) | `d5bbb8d3d3b1c7f7599a12330ba1e5f614202a10a701e2db72dd4efe2b20ce25` | 9,429,592 |
| `Lucerna-VOL8.web.pdf` (web) | `0f1498d553ac02a0da83d63615eea702f753ed728e269cc9c1d4225c7e2471d8` | 937,141 |
| `2026-w51-pt-es.text.md` | `b1d94da1d493cd1d003ed8e1dbeda6604da6b45514cf32935d45c70a9fe74c3b` | 52,987 |
| `ABSTRACT.txt` | `a14ea964edcc00a3cf82acba2405647821675d7c576abbd41ab922f57976b576` | 444 (unchanged) |

Pre-fix SHAs (for the record): print
`b66101771f6d207b41261b2e995f71ed32dd2c89e352a92cb4f3855d8deb137a`
(9,429,425 B); web
`a386bd8f0463fd4dff3f78f87898cf5033808aa70b60d05caccc4a203bf1c502`
(936,818 B); text.md
`58bc5bdf4ec976f6b26ef20ee95ce56dc163a5459e645e8c0d0d10b681c60ead`
(53,025 B); ABSTRACT unchanged.

Deltas are exactly the Q150 line: print +167 B (✓ glyph), web +323 B,
text −38 B (shorter line), text layer 50,075 → 50,055 bytes (−20).

## 5. Render

- Lock: WAITER protocol only (`tools/render.lock.d/owner.txt`,
  noclobber claim). At start the lock was held by `fanout-pt-ru-dec08`
  (pid 19367, from 23:30:00Z); waited, did not touch it. Claimed
  23:33:00Z, released 23:35:12Z (only my own owner.txt removed; the
  empty lock dir left by the previous holder was not removed).
  `run.py` ran before claiming, per "never run run.py while holding
  the lock".
- Memory: 1,033 MB available before render (gate ≥ 500 MB).
- `run.py` exit 0: TOTAL 150; levels A2 48 / B1 71 / B2 31; model words
  100; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- `render.py` exit 0; `webpdf.py` exit 0.
- P8 flow end y unchanged (2507); P8 true last baseline unchanged
  SVG 2554.37 ("114. A — El 13.º se paga…"), clearance to footer rule
  31.22 PDF pt — no reflow, no repagination risk (new line is shorter).

## 6. Gates (all re-run after the fix; logs in this scratch)

- `freeze.py baseline` (edition rebuild): 8/8 SVGs byte-identical, rc=0.
- `freeze.py diff` vs true core (`core-rebuild/svg`): rc=0; P8
  +186/−186 (was +186/−189 — the 3 fewer removed strings are the old
  Q150 line's fragments); translation-only; added CJK = 1 (the single
  U+3000, same as round-1).
- `p8.py extract` (edition P8): noted set 150/150, rc=0.
- `p8.py compare` vs true core: **CLEAN, missing=[], extra_count=0,
  keydiff=[]** (was keydiff=[150] — the fix makes the edition print
  exactly what the core prints for Q150), rc=0.
- `occlusion_audit.py`: selftest OK (all 6 classes fired), **0 flags**,
  rc=0.
- `boxtitle_check.py`: 20 titles, 226 body lines, **0 DEFECT,
  0 OBSERVE**, rc=0.
- `spill_sweep.py`: 31 boxes, 68 candidates, **0 SPILL**, 68 OBSERVE,
  rc=0.
- `three_way_check.py`: (a) registry keys vs core 150/150; (b) registry
  vs printed keys 149/150, sole mismatch Q150 printing ✓ by design;
  (c) key-in-article 64 checked, 0 missing. rc=0.
- `dump_reg.py` (fresh registry): 150 entries, keydiff vs core [].
- Text layer: print vs web `pdftotext` byte-identical, 50,055 bytes;
  "Texto modelo abaixo" occurs 0 times in the PDF text (raw PT key
  fully gone); Q150 line present with ✓ in both PDFs (line 2633).
- `.text.md` diff vs pre-fix export: **exactly one line changed**
  (line 1333, Q150); 53,025 → 52,987 bytes.
- `export_text_fanout.py` re-export: registry keydiff vs core [].

### Note on `gates_core.py` (NOT a failure — not applicable to this edition)
`gates_core.py` in the edition dir is the PT-CORE gate: it hardcodes
Portuguese reader strings (`14 A 20 DE DEZEMBRO DE 2026`,
`SEMANÁRIO PORTUGUÊS`, `TODA SEMANA`, PT readers-corner disclosure).
Run on this pt-es fan-out it reports 4 FAILs, all false: the correct
Spanish strings are present and verified — P1
`14 A 20 DE DICIEMBRE DE 2026` + `VOL. 8`; footer `Página N de 8`
exactly once per page for all 8 pages; P7 disclosure verbatim in
Spanish ("Nota de la redacción: las cartas reales y los mejores textos
del VOL.7 no llegaron antes del cierre — queda el ejemplo, y la promesa
pasa al VOL.9."); P1 top-strip gap measured on the Spanish strings =
665.9 px (≥ 40 required). Round-1 KIT never ran `gates_core.py` on this
edition either (its §6 gate list does not include it). The other gates
above (same-baseline collisions 0, page-frame crossings 0) cover the
geometry. My change touched only `content8.py:139` (P8 answers) and
cannot affect P1/P7.

## 7. Scope respected

- Core (`core-pt/`) untouched; no other edition touched.
- No git operations, no publish, nothing deleted.
- Only files changed in the edition dir: `content8.py` (1 line),
  `svg/p8-avaliacao.svg` (+ downstream `cards/`, both PDFs),
  `2026-w51-pt-es.text.md` (1 line), `WEEKLY-KIT.md` (1 sentence).
  `ABSTRACT.txt` unchanged. Also changed: the fan-out export script in
  `scratch-fanout-pt-es-dec08/` (open-question branch).
