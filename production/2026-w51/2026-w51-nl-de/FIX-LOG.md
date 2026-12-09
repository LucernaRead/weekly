# FIX-LOG — 2026-w51-nl-de (target nl × reader de, VOL.8)

Fan-out of core-nl (round-3 FINAL, 0 issues). Core layer byte-identical;
only the explanation layer was translated (Chinese → German) via a 257-pair
literal map (`scratch-fanout-nl-de-dec08/map.json`, verify-first apply),
plus the D2 fix ported into `svglib.py` and one deliberate P6 gloss deviation
(see Fix 5 below). Builds 1–6; final build 6, all gates green.

## Fix 1 — build 2 (layout: P1 headline, P6 gloss, P7 col3, P8 keys/photo)

Build 1 measured overflows, all caused by German being longer than Chinese:

- **P1-headline FLOW OVERFLOW** (ended col 2 y=1942, bottom 1828). Causes:
  bridge de 4 lines vs zh 3; numbers-box rows de 3 lines each vs zh 10 total;
  boxtitle `DE WEEK IN CIJFERS　Die Woche in Zahlen` 512.9 px vs box 422.5 px.
  The oversize box moved to col 2 and pushed all 6 exercises into col 2.
  Fixed by: boxtitle → `DE WEEK IN CIJFERS　Die Woche` (401.4 px);
  numbers-box parentheticals shortened to nl-en style
  `(die Frist, die Buma verpasst)` / `(der Rat kommt erst dann)` /
  `(drei Parteien)` / `(Jetten bittet Buma um Rat)` — all 2 lines at serif 20.
- **P6-main FLOW OVERFLOW** (need 221 px, only 208 px left). P6 gloss wraps to
  5 lines at 20.5 pt with the `HINWEIS　` prefix. Fixed by replacing the
  `f.gloss(...)` call in `content56.py` with a direct `f.box("", [...], gap=12)`
  at the same size 20.5 **without the `HINWEIS　` prefix** — 4 lines, need
  191.4 px. Deliberate deviation from core+map (nl-ja Fix 1 precedent);
  flagged to the coordinator. The gloss text itself is unchanged and ends ".".
- **P7 col3 overlap** (ended 2034, crossing the golden-sentences rule at 1937;
  run.py does not flag it, same defect class as core round-1 P7 overlap).
  Fixed by shortening: PAS OP 3 corrections to 1 line each
  (`Fatbike: op … rijden, nicht nach … gaan` / `Nach als: Verb zuerst:
  wordt het plan.` / `stemmen + op: stemmen op de Top 2000.`);
  BRIEVEN disclosure → `Bis Redaktionsschluss keine echten Briefe —
  Musterbrief, Versprechen für VOL.9.` (2 lines);
  HET WOORD gloss → `fatbike = Fatbike: E-Bike, breite Reifen, ab 14.`
  (2 lines). Col3 now ends 1858.5 (78.5 px above the 1937 rule).
- **P8 photo NOT placed** (P8-ex ended 970.1; photo needs y ≤ 958). Fixed by
  shortening E3 body → `Die Weihnachtsferien beginnen am Samstag,
  19. Dezember. → ___` (1 line) and bridge H → `Offene Schreibaufgabe;
  Mustertext unten.` (1 line). P8-ex now ends 940.3; photo placed.
- **Whole-gloss literals** for P4/P5/P6 glosses (fixes trailing 。 U+3002 in
  German text; the 。 is in the core's Chinese gloss strings) + dropped 15
  bare-word pairs they consume. P4/P5 glosses now end with ".".
- **P8 key-note shortenings** (first batch, 6 lines saved): Q11/Q115
  Christmas-holiday notes, Q29/Q121 full-list notes, Q87 chart note,
  Q148 donation note.

## Fix 2 — build 3 (P8 keys overflow)

P8-keys still overflowed (ended 2590, bottom 2560) because keys render in
**serif** at 13.5 pt (my probe had used sans) and `Flow._ph` undercounts by
13.5 px per key. Exact-flow simulator validated against core (2444) and
build 2 (2590). Fixed with 17 key-note shortenings, all verified 1 line
incl. the `N. KEY — ` prefix at serif 13.5/422.5: Q3, Q15, Q22, Q33+Q123,
Q62, Q63, Q69, Q81, Q82, Q90, Q103, Q112, Q115, Q116, Q126 (×2), Q137,
Q140 (3→2 lines). 18 lines saved (~282 px). P8-keys now ends 2458
(core 2444). Q139 could not flip even shortened — left 2 lines.
Q98/Q100/Q134/Q136 left 2 lines (long Dutch keys, unshortenable).

## Fix 3 — build 4 (boxtitle / occlusion defects)

- `IN DEZE EDITIE　本期目录` → `IN DEZE EDITIE　Inhalt` (299.1 px).
- `Agenda van de week　本周大事` → `Agenda van de week　Diese Woche`
  (310.3 px).
- `本周日程见第2–6版文章` → `Alle Termine stehen auch auf Seite 2–6.`
  (346.3 px).
- `HET WOORD　本周生词` → `HET WOORD　Wort der Woche` (361.4 px).
- `DE GRAFIEK　图表（练习数据）` → `DE GRAFIEK　Das Diagramm` (359.8 px);
  this also fixed the occlusion EDGE flag (P6 chart title ink crossed the
  page edge at x=1999.85). The `(Übungsdaten)` qualifier is already in the
  chart caption below. All five follow nl-en/es/fr/it sibling precedent
  (short glosses).

## Fix 4 — builds 5–6 (fullwidth punctuation in the German layer)

Found in self-proofread of `text.md` (build 4); the freeze diff does not
count these because the core has them too:

- 7 fullwidth-paren pairs in `content56.py` (4× `ZO DOE JE MEE` items +
  3× `DE FATBIKE IN DRIE KENMERKEN` items): map pairs translated only the
  inner Chinese, leaving the core's （） around German text. All siblings
  (nl-en/es/fr/it) use ASCII `()` for these same boxes. Fixed in the map
  (old includes the fullwidth parens, new uses ASCII parens).
- 1 fullwidth colon U+FF1A in `content7.py:37` / `text.md:1265`, P8 Q105
  note `wij + zullen：zullen horen` — a core typo, inherited verbatim.
  Fixed in the edition only (`wij + zullen: zullen horen`, ASCII colon).
  The coordinator flagged the same leftover colon in nl-es/nl-ko/nl-ja;
  this edition's copy is now fixed. Core-nl untouched.
- Build 6 refinement: a space was added before each ASCII paren
  (`Request (Wünsch dir einen Song für Serious Request)`, `Dikke banden
  (Breite Reifen)` …) per nl-en precedent (`Request (request a song …)`,
  `Dikke banden (thick tyres)`). Wrap counts verified unchanged (3 lines
  per ZO DOE JE MEE item either way; DE FATBIKE items single-line); all
  flow ends identical to build 5.
- After the fix: fullwidth-punctuation audit over edition sources = 0
  (the single remaining 。 in `bslib4.py:121` is inside a code comment,
  inherited from core); full non-ASCII scan of all 8 SVGs: `：` count 0,
  （） count 0 on every page. Remaining non-ASCII chars are German/Dutch
  letters, typographic chars (· — – « » … → ✓), U+3000 separators
  (113, same convention as core), and the inherited core logo `三色蛾`
  + `｜` (present in core SVGs too; freeze diff confirms added CJK = 5 ×
  U+3000 only).

## Inherited core items (NOT fixed in-map, NOT reopened in core-nl)

Adjudicated non-blocking by the coordinator (see
`coordinator-adjudication-round1.md` in the nl-ja edition dir):

- P2 SPILL: `lijnnummers IC, ICD en S.` BELOW +7.77 px. Visually verified:
  the line hangs below its box into whitespace before the EN JIJ box and
  overlaps nothing. Adjudication stands.
- P4 boxtitle OBSERVE: `SPEELRONDE 16: NOG ONBEKEND` +40.5 px. Title runs
  to the box edge; does not cross the page edge or overlap content.
- 5 TO-FILL items (core KIT §8, deferred to VOL.9) — reproduced verbatim,
  not filled: Top 2000 top 10; full Top 2000 list Mon 14 Dec; Belastingplan
  vote Tue 15 Dec; speelronde 16 results; reader letters + best P8 texts.

## Key differences vs core (expected, translation keys)

- Registry keydiff vs core: [137, 138, 150] only.
  Q137 `Buma schafft die Frist am 17. Dezember nicht.` (German→Dutch
  translation exercise, key is the Dutch sentence's German gloss);
  Q138 `PSV führt mit 35 Punkten.`; Q150 `(Offene Aufgabe, Mustertext
  unten)` (open task; printed as ✓ on P8, as in nl-ja).
- Key-in-article check: 44 checked, missing only Q59 `scoorde` — identical
  to nl-ja: `scoorde` occurs 2× in core `content34.py` but only in the
  exercise line itself, not the article body (conjugation item; infinitive
  `scoren` is in the article).

## Other

- D2 fix ported from core-ko into this edition's `svglib.py` (trailing-space
  run advances by unkerned width); all CJK↔Latin boundaries re-tested, no
  eaten spaces (verified by cropping in build 1).
- `_D5_READER` flipped `cjk` → `latin` in edition `svglib.py`
  (en-de / pt-de precedent).
- Type names translated into German (nl-family convention):
  完成句子→Satz vervollständigen, 单选→Mehrfachauswahl,
  词汇配对→Wörter zuordnen, 判断对错→Richtig oder falsch,
  造句→Sätze bilden, 完形单选→Cloze-Auswahl, 翻译→Übersetzen,
  写作→Schreiben.
- `— PAGINA {pg} —` separators and `Pagina N` quote refs kept as Dutch
  (target-language label, F1 rule; all nl-* siblings do the same).
  This differs from `tables.py`'s generic `— SEITE {n} —`; noted in KIT.
- All weekday claims in the issue verified with `date -d`
  (Europe/Amsterdam): 14 Dec 2026 Mon, 15 Dec Tue, 17 Dec Thu, 19 Dec Sat,
  13 Dec Sun, 20 Dec Sun, 18 Dec Fri, 7 Dec Mon, 12 Dec Sat, 4 Dec Fri,
  3 Jan 2027 Sun, 1 Dec Tue, 2 Dec Wed, 24 Dec Thu, 30 Nov Mon, 6 Dec Sun,
  11 Dec Fri, 16 Dec Wed, 4 Jan 2027 Mon.
