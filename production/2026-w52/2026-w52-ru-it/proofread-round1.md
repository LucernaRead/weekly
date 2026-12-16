# Proofread round 1 — builder self-check, 2026-w52-ru-it

Builder self-check only (takeover after the previous builder was killed
by a restart drain before rendering). NOT independent, NOT FINAL.

## Scope checked

- Core FINAL verdict and four SHA re-verified at takeover; match core
  KIT exactly (see WEEKLY-KIT.md §Source). Russian core layer frozen:
  source diff vs core is confined to explanation-layer lines
  (content12/34/56/7/8, bslib4 NOTE_RIGHT + footer + gloss prefix,
  render.py naming); svglib.py/run.py identical.
- Full read of the Italian explanation layer via the core-vs-edition
  source diffs (all changed lines, file by file) and the exported text
  (`2026-w52-ru-it.text.md`, 150 exercises, 304 blocks): glosses,
  bridges, bylines, captions, word lists, exercise instructions,
  registry notes, P7 clinic notes/etymology/disclosure/golden glosses,
  P8 writing bridge and answers furniture, footer/page lines.
  Shortened notes keep their qualifiers (dates, prices, «circa»,
  «più di», method labels); preposition + partitive/article forms
  checked (dalle 9:00, fino al 10 gennaio, a pagina 8, delle pagine
  1–2, dei bambini, dell’anno, della torre).
- All 150 registry notes checked against their keys (registry dump):
  dates, numbers, names and definitions agree with the Russian stems
  and articles; verb-form notes use `infinitive → form`; definition
  notes use `headword = Italian`.
- Weekdays verified with `date -d` (Europe/Moscow): 21 Dec 2026
  Monday, 22 Tuesday, 25 Friday, 26 Saturday, 27 Sunday, 28 Monday,
  30 Wednesday, 31 Thursday; 7 Jan 2027 Thursday, 10 Jan Sunday,
  11 Jan Monday. Printed dates/weekdays agree, incl. ex. 113 note
  `lunedì 21 dicembre`. Main tree ready 22 Dec, Kremlin children's
  tree 25 Dec, 28–30 Dec work/school days — as core.
- Golden sentences: 8, each ×2 (8th on P7 only, as core), BAD 0.
- TO-FILL: 19 markers in the exported text, verbatim from core, none
  filled, none added.
- Cyrillic↔Latin direct junctions in SVG text: 0; added CJK in freeze
  diff is only U+3000 separators (51). No `2026-w52` / `TODO` /
  `Пояснение` in reader text.
- 8 cards viewed at full size: no overflow, overlap, clipped title
  or footer collision on any page.
- Mechanical gates: see WEEKLY-KIT.md §Gates.

## Findings (fixed at takeover, before final render)

1. P6 answer note `con il pesce rosso` mistranslated красная рыба
   (in Italian pesce rosso is a goldfish) → `con il salmone`.
2. P1 note `dieci giorni a Capodanno` → `dieci giorni prima di
   Capodanno` (countdown direction kept explicit).
3. P5 note `ритуал = ogni anno` → `ритуал = un rito di ogni anno`.
4. ABSTRACT rewritten in Italian with the 22 Dec main-tree qualifier
   restored (`l’albero principale del Cremlino pronto il 22 dicembre
   e la festa dei bambini al Cremlino il 25 dicembre`); one line, no
   ASCII double quotes.
   After the fixes: run.py TOTAL 150 zero warnings, text re-exported,
   all gates re-run green (only the P8 SVG changed).

## Verdict

Builder self-check complete; edition ready for independent proofread.
This round does not certify FINAL.
