# Proofread round 1 (builder self-check) — 2027-w01-ru-it

Builder self-check, NOT independent, NOT FINAL. Ready for independent proofread.

## Scope

- SOP, fan-out brief, core-ru KIT (FINAL, independent round 2 zero issues)
  and W53 ru-it KIT read in full. Core four SHA re-verified at start:
  text 4fc7d225… (71,519 B), print f26197bd… (523,744 B),
  web 33f85d54… (564,865 B), ABSTRACT 0eae9133… (591 B) — all match.
- Italian explanation layer read in full in `2027-w01-ru-it.text.md`
  (glosses, bridges, word lists, captions/credits, bylines, furniture,
  bilingual box/band titles, 150 registry notes against keys), plus
  registry dump (`scratch-fanout-ru-it/registry.txt`).
- Russian core layer untouched: translation via scratch `map.json`
  (278 entries, 464 replacements, two-phase count-verified apply);
  registry keys identical to core except #150 writing label
  `(открытое задание, образец ниже)` → `(compito aperto; modello qui sotto)`
  (W53 ru-it precedent). p8 compare CLEAN keydiff=[].
- Weekdays verified with `date -d`: 2027-01-04 Monday, 01-07 Thursday
  (Рождество), 01-09 Saturday, 01-10 Sunday, 01-11 Monday, 01-14 Thursday.
- Arithmetic re-checked: 28.935 − 27.093 = 1.842 (+6,8%); January
  15 working days + 16 days off = 31; holidays 31 Dec–10 Jan = 11 days;
  model text 81 words; golden phrases 8 ×2 verbatim (check_core BAD 0,
  gloss fails 0, orphan line-starts [], same-baseline collisions 0).
- TO-FILL: exactly 6, carried over verbatim in core order, none filled
  (P2 transport night 6–7 Jan; P3 box office 1–10 Jan; P4 scores ×3,
  weather/ice 9–10 Jan). No `Пояснение` left in text.md or SVGs.

## Defects found and fixed before final render

1. Occlusion LINEX on P1: word-box note wrapped onto the rule at
   y=1856 → shortened to "Non confonderli: Святки dopo Natale."
   Rebuilt: occlusion 0 flags.
2. P1 caption shortened ("San Basilio nella neve: Mosca, discesa
   Vasil’evskij. La città aspetta il Natale.") to keep two clean lines.

## Gates (builder run)

- run.py rc 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE.
  By page 10/18/18/18/18/18/12/38; A2 41 / B1 84 / B2 25; by type
  Completa la frase 54, Scelta multipla 55, Abbinamento 20,
  Formare frasi 12, Trasformare frasi 4, Parafrasi 4, scrittura 1.
- occlusion_audit svg: selftest OK, 0 flags (after fix 1).
- boxtitle_check: 76 titles, 790 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 34 boxes, 173 candidates, 0 SPILL.
- p8.py compare vs core: CLEAN, missing=[] extra=0 keydiff=[] (150/150).
- freeze baseline: 8/8 SVGs byte-identical. freeze diff: added CJK
  only U+3000 separators (47 chars, as W53 ru-it); added Latin 447
  strings = Italian explanation layer.
- text.md: 67,581 B, 150 exercises, 310 blocks.

Cards/PDF gates recorded in WEEKLY-KIT.md after render.
