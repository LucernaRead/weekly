# FIX-LOG — W51 pt-nl fan-out (target pt, reader nl)

Resume builder (2026-12-08, after the ~22:03 UTC runtime restart killed the
first builder mid-map). Fan-out source: core-pt (FINAL, build 2 with the
Fuvest 8.147 fix). Map: `scratch-fanout-pt-nl-dec08/map.json`, 207 entries.

## State found on disk (what was already done)

- Map fully applied: all 207 entries verified present in the edition sources
  (0 pending); includes the pt-de lesson `e_["type"] == "Escreva"` →
  `e_["type"] == "Schreiben"` (Q150 ✓ branch).
- `run.py` had died mid-run (svg p1/p2 regenerated 22:03, p3–p8 still core
  copies); `cards/` were core copies; no text.md, no PDFs, no WEEKLY-KIT.md,
  no proofread-round1-self.md.
- `FIX-LOG.md` and `ABSTRACT.txt` in the edition dir were byte-identical
  stale copies of core-pt's files (cmp-verified) — deleted, not kept.
- `svg/` (p3–p8 core copies; p1/p2 pre-kill renders) and `cards/` (core
  copies) cleared and regenerated from the mapped sources.

## Fix 1 — P8 bridge wrapped to 3 lines, no room for the P8 image (found in build, 2026-12-08 ~22:09 UTC)

- **Symptom:** `run.py` died at `content8.py:120` —
  `AssertionError: P8 image has no room: f.y=978.87 ci=3` (img_h 109 < 130).
- **Cause:** the Dutch P8 bridge
  `Open vraag (zonder één juist antwoord); de modeltekst heeft {NWORDS}
  woorden, zie hieronder.` wraps to 3 lines at 20.5pt in a 422.5px column;
  the Portuguese original wraps to 2. One extra line = +29.7px, exactly the
  978.87 − 949.15 gap vs core.
- **Fix (via the map, not a hand-edit):** map entry changed to the shorter
  Dutch `Open vraag (zonder één juist antwoord); de modeltekst hieronder
  heeft {NWORDS} woorden.` (wrap-verified 2 lines, same meaning); the same
  string replaced in `content8.py` by exact scripted replacement
  (compile-checked). Map entry updated so the map stays the record.
- **Verification:** `run.py` rc=0, TOTAL 150, P8 exercises end y=949.15
  (exactly the core value), P8 image ends ~1243.3, P8 keys end col 3 y=2403
  (bottom 2560). No FLOW OVERFLOW / HEAD TOO WIDE anywhere.

## Fix 2 — German "Schreiben" leaked into the Dutch-reader edition (pre-round-2 fix, 2026-12-08 ~23:14–23:28 UTC)

- **Defect:** "Schreiben" 3× in `content8.py` (Q150 label :111, `instr` :112,
  type check :139) + 1× in `text.md:1333`; correct Dutch "Schrijven" was
  0×. Root cause: the map copied the pt-de entry (`"Escreva" →
  "Schreiben"`); the resume builder verified "0 pending" against that
  same wrong map.
- **Fix:** all three spots → "Schrijven", plus the three matching map.json
  entries (lines 290/310/345). Full leak sweep (German words over all
  `content*.py` + map targets; type/instr labels): no other leaks —
  "das" hits are Portuguese core text, "die" hits are Dutch relative
  pronouns; all labels Dutch. Log: `scratch-fix-pt-nl-de-word-dec08/leak-sweep.log`.
- **Rebuild:** `run.py` rc=0 (TOTAL 150, P8 end y=949.15 unchanged, 0
  overflow warnings); render lock claimed 23:27:00Z (attempt 118),
  `render.py` rc=0, `webpdf.py` rc=0, lock released 23:28:20Z.
- **Gates:** gates_core 13/17 (same 4 known PT-furniture FAILs as round 1);
  gates_nl 4/4 PASS; p8 extract 150/150; occlusion 0 flags; three-way
  (a) 150/150 (b) 149/150 + Q150 ✓ exception (c) 64/64; print==web
  pdftotext identical (48,769 B). **p8 compare BLOCKED:** core-pt P8 SVG
  was overwritten 23:22:05 UTC by a standalone content8.py run (38 keys
  only) — see FIX2-LOG.md; core-pt untouched by this fix.

## Fix 3 — text.md Q150 exposed the raw Portuguese registry key (coordinator flag, pt-ja round-2 catch; 2026-12-08 ~23:30–23:35 UTC)

- **Defect:** `text.md:1333` was `150. [B1] Schrijven — Texto modelo
  abaixo (Modeltekst hieronder (100 woorden))`. Root cause:
  `export_text_fanout.py` printed every answer as `{n}. [{level}] {type}
  — {key}` with no open-question branch.
- **Fix:** open-question branch in `export_text_fanout.py` (type ==
  "Schrijven" → `{n}. ✓ {note}`); re-exported `text.md` — full diff
  shows exactly one changed line (1333), now
  `150. ✓ Modeltekst hieronder (100 woorden)`. No PDF re-render;
  print / web / ABSTRACT SHAs verified unchanged.
- **Final SHAs:** text.md `5ffe25482b0cde67dcc9365c3cc02922f3662e7c5631c3788a10f8564d92aac2`
  (51,188 B); print PDF `87ef38cdb787021e472e1dcd42a70897288a6b88a7aba1b26af9357217bb1123`
  (9,428,240 B); web PDF `12cc09c7822ab8042a46d015803ddf31f7febf8d866b69dd1e6ed1663bef5217`
  (935,760 B); ABSTRACT.txt `d0a6976436b6842e35b8f0b3a4535272cb56d314df1e78d3e7028403c948e937`.
  Full detail in `FIX2-LOG.md`.

## No other fixes

- Fuvest figure carried over from core-pt build 2: `8.147 vagas` in
  `content56.py:17`; 0 × `8.747` in sources, text.md, SVGs, print and web
  PDFs (the 2 × `8.747` in WEEKLY-KIT.md are the core KIT's own historical
  record of the fix, copied verbatim with the KIT).
- No overflow / HEAD TOO WIDE in either build; all gates re-run green after
  the rebuild (see proofread-round1-self.md).

## Build (final)

- Render lock (waiter protocol, `tools/render.lock.d/owner.txt`): first
  driver run 22:12–22:43 UTC exhausted 360 attempts (queue of resume agents);
  second driver run killed by a second runtime restart at ~23:05 UTC while
  still waiting (attempt 253/360, never held the lock, nothing rendered);
  third driver run claimed the lock 23:07:20Z, rendered, released 23:08:35Z.
- Print PDF: `Lucerna-VOL8.pdf` · 9,428,242 B · 8 pp · 1462.5×2025 pt.
- Web PDF: `Lucerna-VOL8.web.pdf` · 935,752 B · 8 pp · 48,769 text bytes.
- `2026-w51-pt-nl.text.md`: 51,225 B, 150 exercises, registry keydiff vs
  core [].
- WEEKLY-KIT.md copied verbatim from core-pt (cmp-identical).
- ABSTRACT.txt written fresh in Dutch (reader language); the stale core-pt
  copy was deleted (see above).
- Nothing committed, nothing published.
