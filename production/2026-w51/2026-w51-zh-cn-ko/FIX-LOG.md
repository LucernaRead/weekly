# FIX-LOG.md — 2026-w51-zh-cn-ko

Build 1 (2026-12-08) → build 2 (2026-12-08). All fixes are in the
explanation layer (Korean) or the render path. No core-layer (Chinese
article/stem) text was touched in either build.

## Build 1 — construction (not fixes)

- Translation map applied: 292 entries (82 from the W50 zh-cn-ko TM,
  210 fresh manual entries), 417 replacements across 8 files
  (content12/34/56/7/8, bslib4, render, render_pdf). Whole-literal
  replacements only, counts verified before writing.
- D2 fix ported verbatim from W51 core-ko `svglib.py` into this
  edition's `svglib.py`: runs ending with a space advance by the
  unkerned per-char width sum, so CairoSVG's stripped trailing space
  does not collapse the gap to the following CJK run. Render-path
  only; no content reflow (only space-ending runs are affected).

## Build 2 — round-1 self-proofread fixes (4 strings)

Found by a full read of all 407 Korean strings + a digit-by-digit
comparison of all 150 notes against the core. All four fixed, then
rebuilt (build 2) and re-gated in full.

1. P6 chart title unit — `대학원 입시 지원자 (백만 명)` →
   `대학원 입시 지원자 (만 명)`. The chart values are in 万人 units
   (474 = 474만 = 4.74 million); “(백만 명)” would read 474 as
   474 million. The core's own English gloss “(millions)” carries the
   same error; the Chinese （万人） is authoritative. (Core
   observation, see KIT §8 — it affects the core gloss, not just
   this edition.)
2. Q74 note — `일요일 오전: 업무 과목 (I).` →
   `일요일 오전: 전공 과목 (I).` 业务课 is a major subject, not
   “업무 과목”.
3. Q76 note — `일요일 오후: 업무 과목 (II).` →
   `일요일 오후: 전공 과목 (II).` Same reason.
4. Q18 note — `표준권 328위안.` → `표준 티켓 328위안.`
   标准票 is a ticket (표); “권” is not used for 票.

Build 2 changed only the P6 and P8 SVGs (all other pages byte-identical
to build 1). All gates re-run green on build 2; P6 and P8 cards
re-viewed. No further fixes were needed.
