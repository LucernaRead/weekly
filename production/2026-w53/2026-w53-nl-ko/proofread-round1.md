# Proofread round 1 (builder self-check, NOT FINAL) — 2026-w53-nl-ko

Scope: full Korean explanation layer against the frozen Dutch core;
registry keys/notes 1-150; furniture/badge/footer; golden-sentence
translations vs Dutch originals; TO-FILL markers; dates/weekdays;
8 cards + P8 answers crop; mechanical gates (see WEEKLY-KIT).

Findings fixed during build:
1. P1 figures box title over-wide (boxtitle DEFECT +34.9px):
   숫자로 보는 이번 주 -> 이번 주 숫자. Re-gated 0 DEFECT.
2. P6 chart caption missing currency unit: added 유로 twice.
3. Two P8 answer junctions at negative ink gap from per-glyph
   rounding in svglib D2/D2c: advance unrounded (W52 form);
   seam scan now 613 junctions, min ink gap 1.11 units.

Checked, no change:
- Dutch core verbatim: source literal census identical except
  tagline/footer furniture; freeze diff added Latin = run fragments
  only; registry keydiff [137, 138, 150] sanctioned.
- Korean register 해요체 in sentences/instructions; notes terse;
  qualifiers kept (1월 3일까지(3일 포함), 크리스마스 방학, 공휴일,
  Top 2000 제28회, F1만 허용 + lightest-kind list + 일 년 내내/12세부터
  in golden sentence, 한 장/반 장 lottery, 816.194 Dutch number form,
  언론 보도에 따르면 for NOS Jaaroverzicht).
- Gloss headwords all occur in the Dutch text; type/instr labels per
  W52 nl-ko precedent; badge/footer pairing visible on all 8 pages.
- TO-FILL T1-T6 verbatim, 8 printed markers, nothing pre-written;
  reader-letter example + disclosure retained, no letters invented.
- Dates TZ=Europe/Amsterdam: 28 Mon, 31 Thu, 1 Fri, 2 Sat, 3 Sun,
  4 Mon, 8 Fri — match print and ABSTRACT.
- text.md internal-semantics grep 0 in all classes (serif/sans lines,
  colour/font names, build-log, SOP/lint/scratch terms, source files).

Verdict: builder self-check complete; NOT FINAL. A fresh full
independent proofreading round with zero findings is still required
before insert (SOP §8.4).
