# FIX-LOG — 2026-w51-nl-zh-cn

Builder: fan-out builder `fanout-nl-zh-cn-dec08`. Build date: 2026-12-08/09.
Core: `core-nl` (FINAL, proofread-round3 0 issues). All fixes below are in
the fan-out layer only; the core is untouched.

## F0 — Q105 fullwidth colon in the Dutch fragment (content7.py:37)

- Found by the fullwidth-punctuation inventory (inventory.log, 299 hits):
  `b.ex("B1", "完成句子", "zullen", "wij + zullen：zullen horen", …)` —
  U+FF1A sits between two Dutch fragments, inside the Dutch fragment.
  Same leftover as sibling nl-es/nl-ko/nl-ja/nl-de.
- Fix (map rule): `wij + zullen：zullen horen` → `wij + zullen: zullen horen`
  (ASCII colon). Registry diff vs core: exactly 1 entry differs (Q105 note);
  keydiff=[]; freeze p8 added string `105. zullen — wij + zullen: zullen horen`
  (one Latin run; core had the fullwidth colon as its own CJK run).
- Adjudication of the other 298 fullwidth hits (inventory.log): all are
  legitimate Chinese punctuation inside Chinese prose (：，。；？！（）、
  。) or U+3000 separators (SOP §1.1: fullwidth space as separator) —
  left untouched. Only Q105's colon is inside a Dutch fragment.

## D2 — trailing-space fix ported from core-ko svglib.py (brief §9)

- `core-nl/svglib.py` has only the D1 leading-space fix; the D2 block
  (trailing-space run advances by unkerned width) was ported verbatim
  from `core-ko/svglib.py:399` into this edition's `svglib.py`
  (repoint_and_d2.py). Verified: `diff pristine/ build/` shows only the
  D2 insertion in svglib.py plus the two map changes and the render.py
  filename repoint.
- Eaten-space scan over the final SVGs/PDFs: see WEEKLY-KIT.md Gates
  (print 0 EATEN, web 0 EATEN, sets identical).

## F1 — Answers appendix Q150 used the raw placeholder (textmd layer)

- Found in self-proofread: the printed P8 key for Q150 is
  `150. ✓ 范文见本版 H 区（98 词）` (content8.py prints ✓ whenever
  type == "写作"), but `append_answers.py` decided by
  `key.startswith("(")` (ASCII) while this edition's Q150 key is
  `（开放题，范文如下）` (fullwidth （) — so the .text.md Answers
  appendix said `150. （开放题，范文如下）`, disagreeing with the
  printed P8. Core-nl's own .text.md shows the same split (`150. ` /
  `✓` on separate lines) because its export came from SVG runs.
- Fix (scratch copy of append_answers.py only, not the repo tool):
  treat type == "写作" (or a key starting with `(` or `（`) as the
  ✓ case, mirroring the print path. Appendix stripped and re-attached;
  `--validate` passes; entry now reads
  `150. ✓ 范文见本版 H 区（98 词）`, byte-identical to the printed key.
  No other key was affected (only Q150 has a parenthesised key).

## Deliberately NOT fixed (inherited core items, non-blocking)

- P2 facts-box last line `lijnnummers IC, ICD en S.` spills +7.77 px
  below the box bottom (spill_sweep: 1 SPILL, identical coordinates in
  core-nl; the line lands on plain white paper below the box and overlaps
  nothing — verified on a 2x crop, see proofread-round1-self.md).
- P4 boxtitle `SPEELRONDE 16: NOG ONBEKEND` +40.5 px past the box's right
  edge (boxtitle_check: same title, same +40.5 px in core-nl itself;
  extends into blank margin).
- 5 TO-FILL items deferred to VOL.9 (see WEEKLY-KIT.md TO-FILL): Top 2000
  top 10, full Top 2000 list, Belastingplan vote, speelronde 16 results,
  reader letters + best P8 texts. None filled in this edition.
