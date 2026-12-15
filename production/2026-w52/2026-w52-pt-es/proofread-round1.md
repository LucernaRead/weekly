# Proofread round 1 (builder self-check) — 2026-w52-pt-es

Builder self round, 2026-12-14. **NOT FINAL** — clean or not, this does
not self-certify; an independent proofreading round follows (SOP §8).

## Scope checked

- Full read-through of the rendered product: all 8 cards viewed one by
  one; full `2026-w52-pt-es.text.md` read end to end.
- All 150 answer keys checked against stems/articles (registry keys
  150/150 byte-identical to core; P8 note-set compare CLEAN, keydiff []).
- Spanish explanation layer checked item by item against the Portuguese
  core: glosses (25 headwords, all present in article text), bridges,
  captions, prompts, P7 teaching bridges, reader-letter disclosure,
  150 answer notes. Portuguese examples inside Spanish notes verified in
  original form; no Spanish note mistranslates a Portuguese example or
  contradicts a core correction (e.g. Papai Noel × Pai Natal, ceia ×
  Consoada, Mega draw Friday 1 Jan 11h not midnight 31 Dec, betting
  deadline 22h 31 Dec, first/sequence dates: Vingadores Wed 16 before
  Duna Thu 17, summer Mon 21 before Christmas Fri 25).
- False-friend check: PT `bilhão/bilhões` → ES `1.000 millones / mil
  millones` (never `billón`); `ceia` = cena de Nochebuena; `véspera` =
  víspera/día anterior; `jornada` = cada ronda del campeonato portugués.
- Dates/weekdays verified with `date -d` (America/Sao_Paulo): 21 Mon,
  24 Thu, 25 Fri, 26 Sat, 29 Tue, 1 Jan Fri, 4 Jan Mon, 16 Wed, 17 Thu.
- TO-FILL: exactly 2, verbatim from core, both on P4 (Intercontinental
  final result 16 Dec; Liga Portugal results 21/22/27 Dec); no exercise
  depends on either.
- Furniture: masthead pairing (`TEXTOS EN PORTUGUÉS　EXPLICACIONES EN
  ESPAÑOL`) and footer pairing on every page; page line `Página N de 8`.
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes, dates in
  order (lunes 21, viernes 25), 150 ejercicios A2–B2, respuestas p. 8.

## Build fix made during the round

- Build 1 P8-keys FLOW OVERFLOW (y=2589 > 2560): 28 Spanish answer notes
  shortened in-map (semantics/dates/order preserved), rebuilt from
  pristine core sources, keys end y=2329, zero warnings, re-rendered.
  No other defect found; no core change.

## Gates (final build)

run.py TOTAL 150 zero warnings · freeze baseline 8/8 byte-identical ·
freeze diff translation-only (added CJK 1×U+3000) · p8 extract 150/150,
compare CLEAN · occlusion 0 flags · boxtitle 0 DEFECT · spill 0 SPILL ·
three-way keys 150/150, gloss headwords 25/25, TO-FILL=2 ·
pdftotext print/web byte-identical (52,903 B plain, 108,631 B layout) ·
q80 page-level render diff ≤0.000025 · P8 min font 10.125 pt, last
answers baseline 1901.4 pt, footer clear.

## Verdict

Builder self-check: **0 issues remaining**. Not FINAL.
