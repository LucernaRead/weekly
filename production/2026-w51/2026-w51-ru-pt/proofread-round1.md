# Proofread round 1 — 2026-w51-ru-pt (self-proofread by the fan-out builder)

Date: 2026-12-07. Proofreader: fan-out agent (ru-pt). Scope: full text
read + all gates + all 8 cards viewed.

**Verdict: FINAL — 0 issues.**

## §1 What was checked

- Full read of `2026-w51-ru-pt.text.md` (878 lines, ex. 1–150 + answers
  1–150), P1–P8: headlines, leads, gloss boxes, exercises, keys, notes,
  clinic, letters, quotes, model essay.
- Weekday re-check with `date -d` (Europe/Lisbon): 9 Wed, 10 Thu,
  11 Fri, 12 Sat, 13 Sun, 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri,
  19 Sat, 20 Sun, 30 Dec Wed, 11 Jan 2027 Mon — all match the printed
  labels (P6 calendar 14 пн … 20 вс; P1/P2 dates).
- All gates green (see WEEKLY-KIT.md §4): run.py TOTAL 150, freeze
  8/8 + adjudicated PASS, p8 150/150 + CLEAN, occlusion 0, boxtitle
  2 inherited, gates.py 17/17, print vs web text byte-identical, P8
  min font 9.75pt.
- D2 junctions: 411 measured, 193 sub-1.0px ink-bbox gaps — all
  digit→Cyrillic, identical in the core at identical coordinates;
  4 worst-gap crops viewed (p3 −0.5, p6 −0.5, p1 −0.4, p2 −0.4):
  glyphs visibly separated in every crop. 0 real defects.
- All 8 cards viewed (see §3).

## §2 Known core error (task brief) — NOT present in the current core

The task brief described a known core error: the ru core's P6 palladium
paragraph (content56.py:130) said the paper came out on 2 December 2026
in Nature Communications, whereas the paper (DOI
10.1038/s41467-026-77431-1) was published on 11 September 2026 and
2 December is the Skoltech press-announcement date.

**That error is ABSENT from the core as copied for this build.**
Current `core-ru/content56.py:130` (modified 2026-12-07 18:37 UTC, after
the ru-es sibling was built) reads:

> «О работе сообщили 2 декабря: она вышла в журнале Nature
> Communications 11 сентября.»

— reported 2 Dec, published 11 Sept — CORRECT. This edition prints
that sentence byte-identical to the current core (verified in the text
read, in the P6 SVG, and on the rendered P6 card). No cascade fix is
needed for this edition; the correction landed before this build
started. The verdict above is given on everything else, and nothing
else was found.

Flag to the parent: the core's shipped PDFs and the ru-es sibling still
carry the OLD sentence, and the core KIT §2 P6 line («опубликовано
2 Dec 2026») is stale — those are outside this edition.

## §3 Card visual check (all 8 viewed)

- **P1**: masthead + headline + lead clean; `НЕДЕЛЯ В ЦИФРАХ　EM CIFRAS`
  box title fits its cream box; badge line at y=614; weather TO-FILL
  box present; Red Square image + caption; quiz 7–10 at bottom; footer
  correct. No overflow.
- **P2**: gloss boxes fit (`um postal gratuito na Manejnaia`,
  `o comboio do Ded Moroz`, `férias desde 31 de dezembro`,
  `montes de neve no pátio`); exercises 11–28 in 4 columns; rink
  image + caption; no overflow.
- **P3**: exercises 29–46; gloss notes read correctly; Navka TO-FILL
  box present; no overflow.
- **P4**: Cup + KHL tables render cleanly with TO-FILL scores;
  exercises 47–64; no overflow.
- **P5**: `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` title runs +40.3px past its
  cream box edge — inherited core geometry, byte-identical to the core
  (see §4), observed not fixed. Exercises 65–82; `«Ёлки 13»` TO-FILL
  present; last ink baseline 2557.225, footer clearance 38.8px.
- **P6**: palladium paragraph CORRECT (see §2); calendar 14–20 with
  correct weekdays, 19–20 highlighted as weekend; chart bars
  34/27/21/18% with bilingual disclaimer; exercises 83–100.
- **P7**: A2/B1/B2 columns + clinic (PT notes) + word box + letters
  box with the disclosure `Não chegou nenhuma carta real: aqui ficam
  exemplos da redação. A promessa fica para o VOL.9.`; Pushkin
  portrait + caption; 8 quotes with PT glosses + page tags; VOL.9
  band. No overflow; quotes clear of the preview box (max baseline
  2372.67).
- **P8**: exercises 113–150 in sections A–H; model essay section H
  (86 words, byte-identical to core); answers appendix
  `ОТВЕТЫ — por página: procure o número do exercício`, keys 1–150
  in 3 columns; last key baseline 2547.277 (key 119, `A — 11 de
  janeiro`), footer clearance 48.7px, inside guide 2560. `50. B — em
  Calgary` and `45. … Sujeito + verbo + tempo` confirm FIX 2/3 landed.

## §4 Findings

None outstanding. Three issues were found during the build and fixed
before this proofread (see FIX-LOG.md): FIX 1 P1 box title overflow
(`EM NÚMEROS` → `EM CIFRAS`), FIX 2 Spanish residue `tiempo` →
`tempo` (4×), FIX 3 Spanish residue `en Calgary` → `em Calgary` (1×).
All three were re-verified after the fix (re-run + re-export + re-gates;
only the P8 SVG hash changed, as expected — notes print only in the P8
appendix).

Inherited, observed not fixed (W50 precedent): boxtitle overflows
P1 `2026 ` +16.7px and P5 `КТО` +40.3px — byte-identical in the core
run; the P5 one is visible on the rendered card (see §3).

TO-FILL ×10 carried verbatim from core (all future tense, unfilled):
GP Final results (P1); First Channel Cup scores ×3 + Итоги (P4); Cup
results + KHL derby score (P4 closing para); «Ёлки 13» box office (P5);
Moscow weather 14–20 Dec (P1 box); «Щелкунчик» Navka show reviews/box
office (P3). Ex. 71 key `трилогия` unchanged. Model essay
byte-identical to core (86 words). F-MAIL: editor's examples +
disclosure carried over; no reader letter invented.

Spot-checks passed: ex. 83 key B (2 weekend days 19–20 Dec), ex. 84
key 5, ex. 86 27%, ex. 87 18%; ex. 113 note `segunda-feira 14 de
dezembro` (14 Dec 2026 = Monday, verified); P7 clinic/etymology/
letters/quotes all correct; chart 34/27/21/18% with bilingual
disclaimer; no Spanish residue in any PT string (word scan, expanded
list incl. `en`); no ASCII double quotes in ABSTRACT.txt.
