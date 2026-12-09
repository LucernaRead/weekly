# FIX-LOG — 2026-w51-nl-fr (fan-out of core-nl, VOL.8)

All fixes measured with `svglib.wrap` before applying (scripts in
`scratch-fanout-nl-fr-dec08/measure_fixes.py`, `measure_p8.py`); applied by
two-phase `fix_layout.py` (counts verified in edition dir + build copy
before any write; 33 fixes, all counts matched). Re-run `run.py` after
fixes: TOTAL 150, zero `!!`, P8 photo placed, P8-keys end 2490.

## D2 — svglib.py: trailing-space advance (mandatory, brief §9)
Ported the D2 fix block verbatim from `core-ko/svglib.py` into this
edition's `svglib.py` Page.text run loop (anchor count==1 before port;
"D2 fix" absent before). Core-nl svglib only had the D1 leading-space fix.
Re-tested after render, see WEEKLY-KIT § Measurements (D2 scan).

## F0 — code fix found by post-map CJK scan
`content8.py:139`: `if e_["type"] == "写作":` → `== "Écriture":`.
The map had translated the type string everywhere else, so Q150 (Écriture)
would have printed its key instead of the `✓` note in P8 keys. Fixed via
exec Python replacement; verified `grep` for 写作/翻译 in sources returns none.

## F1 — P1-headline FLOW OVERFLOW (first build: ends col 2 y=1942, bottom 1828)
Cause: French bridge 4 lines (core 3) + box items 3,3,3,3 lines (core
3,2,3,2) filled cols 0–1, pushing the DE WEEK IN CIJFERS box to col 2 and
the NU JIJ exercises past the bottom.
- Bridge 4 → 3 lines: dropped the `deadline` gloss (`deadline` is used
  verbatim in French, needs no gloss). New bridge: "Note — het
  minderheidskabinet le cabinet minoritaire · de oppositie l'opposition ·
  het kerstreces les vacances de Noël." Other 3-line candidates all
  dropped `oppositie`; dropping `deadline` keeps the core's `het X le Y`
  gloss style.
- Box items 1–4 → 2 lines each (20 pt serif, w=386.5):
  1. "(17 décembre : le délai manqué)"
  2. "(avis attendu vers le 15 janvier)"
  3. "(les trois partis)"
  4. "(Jetten demande l'avis de Buma)" — the only 2-line form measured;
     the date stays in the Dutch stem directly above it.
- Result: P1-headline ends col 2 y=1357 (core 1408), no overflow.

## F2 — P6-main FLOW OVERFLOW (first build: gloss box needs 251 px, 208 remain)
Cause: P6 gloss 6 lines (core 4).
- Gloss 6 → 4 lines, parenthetical form, all 5 terms kept:
  "minimumleeftijd (âge minimum) · identificatieplicht (pièce d'identité) ·
  helmplicht (casque) · cyberaanval (cyberattaque) · leverancier
  (fournisseur)." (The "(âge min.)" variant measured 5 lines — not used.)
- Result: P6-main ends 1544 (core 1544), box fits with ~17 px spare.

## F3 — P8-keys FLOW OVERFLOW ×7 (first build: ends 2590, bottom 2560)
Cause: 26 French key notes wrap to 2 lines (core 5); +21 lines vs core.
- Shortened 19 key notes to 1 line each (13.5 pt serif, w=422.5), all
  measured before applying: Q3, Q15, Q22, Q33, Q42, Q51, Q64, Q69, Q81,
  Q89, Q90, Q94, Q103, Q112, Q116, Q120, Q123, Q125, Q137.
  Examples: Q33/Q123 "Reporter du Sinterklaasjournaal pendant 21 ans"
  (article: "na 21 jaar"); Q90 "Casque obligatoire (moins de 18 ans),
  1er septembre 2027"; Q94 "identificatieplicht = pièce d'identité".
  Notes render only in P8 keys (`ex()` stores them in the registry), so
  no P1–P7 flow changed.
- Left as 2 lines (same as core): Q98, Q100, Q134, Q135, Q136 (long Dutch
  sentence keys), Q139 (same as core), Q140 (3 lines, same as core).
- Result: P8-keys end 2490 (core 2444), 70 px margin, no overflow.

## F4 — P8 photo NOT placed (first build: P8-ex ends col 3 y=970.1, need ≤958)
Cause: H bridge 2 lines.
- H bridge → 1 line: "Sujet libre ; modèle ci-dessous."
- Result: P8-ex ends col 3 y=940.3; photo placed at (1439.5, 956.3),
  ends 1253.8 (ANTWOORDEN rule at 1264; 10 px gap — verified visually).

## F5 — P7 col3 ends 2005.0 (core 1830.0; quotes rule at 1937 — box overlapped it)
Cause: French clinic notes 2 lines each, word gloss 3 lines, letters
`dt` 3 lines, letters final formula 4 lines.
- Clinic notes → 1 line each: "op … rijden, pas naar … gaan" /
  "Verbe d'abord après als : wordt het plan." /
  "stemmen + op : stemmen op de Top 2000."
- Word gloss 3 → 2 lines: "fatbike = le vélo à gros pneus : un vélo
  électrique lourd. Dès 14 ans." (formula + drawn text, both).
- Letters `dt` 3 → 2 lines: "Aucune vraie lettre reçue : un exemple,
  promis pour le VOL.9."
- Letters final 4 → 2 lines: "Exemple, pas une vraie lettre. Envoyez vos
  textes pour le VOL.9 !" — applied to BOTH the `lh` formula string and
  the drawn `p.para` string, making them identical again (core pattern:
  formula string == drawn string; the map had left them different).
- Result: P7 col3 ends 1800.5 (predicted 1800.5 exactly), 136 px clear
  of the quotes rule.

## F6 — occlusion EDGE: P6 chart title ran off the page (found by `occlusion_audit.py`)
`occlusion_audit.py` (0 flags in core) flagged 1 NEW flag: P6 chart title
"DE GRAFIEK　Le graphique (données d'exercice)" — ink to x=2038.6, past
the 1950 page edge. The French subtitle made the single-line title too
long for the col-3 box.
- Title → "DE GRAFIEK　Le graphique" (French segment 390.9 px → 153.6 px
  at 24 pt bold; ends ~1801, inside the box ending 1873.5). Nothing is
  lost: the caption below the chart already carries the full disclosure
  ("Données d'exercice : chiffres inventés, pour s'entraîner — pas une
  vraie enquête.").
- Result: occlusion re-run 0 flags, NEW vs core 0. (`boxtitle_check.py`
  also flagged this title at +176.6 px, "ink crosses page edge" — same
  root cause, same fix.)

## F7 — boxtitle regressions (found by `boxtitle_check.py` with core baseline)
With the core baseline, 3 French box titles overflowed their cream box
where the core's Chinese titles fit (regressions); P4 "SPEELRONDE 16:
NOG ONBEKEND" (+40.5 px) is identical in core and is OBSERVE/inherited,
not fixed (frozen Dutch text + frozen box geometry).
- P1 "DE WEEK IN CIJFERS　EN CHIFFRES" (+44.2 px) → "DE WEEK IN CIJFERS
  CHIFFRES" at `tsize=22` (tool-measured ink over −14.1 px). "CHIFFRES"
  alone at 23 pt still overflows (+3.2 px).
- P2 "ZO ONTHOUD JE HET　À RETENIR" (+20.0 px) → "ZO ONTHOUD JE HET
  RETENIR" at 23 pt (tool-measured ink over −3.0 px, deterministic pass).
- P7 "HET WOORD　MOT DE LA SEMAINE" (+44.1 px) → "HET WOORD　LE MOT"
  (ink over ≈ −122 px).
- Result: boxtitle re-run on the build shows only the inherited P4
  item; P1/P2/P6/P7 titles fit. (P6 was F6; P4 stays OBSERVE.)

## Inherited, observed (not fixed — core geometry, frozen)
- P2 facts box: the last fact line ("lijnnummers IC, ICD en S.") sits
  7.77 px below the "WIST JE DAT?" box bottom. `spill_sweep.py` flags
  the identical SPILL at identical coordinates in core-nl (1 SPILL in
  both); the facts are frozen Dutch text and the box-height formula is
  core's. Reported for the coordinator; no fan-out change made.
- P4 box title "SPEELRONDE 16: NOG ONBEKEND" overflows its box by
  +40.5 px in core-nl too (`boxtitle_check.py` on core: 1 DEFECT, same
  title, same +40.5 px). Inherited; see F7.

## F8 — visual proofread: word-list orphans from 2-line instructions
Reading all 8 cards found two orphans, both caused by the A/B section
instruction "Lis l'article de la page N et choisis la bonne réponse."
wrapping to 2 lines in the exercise flows:
- P3: the B word list's 2nd line ("stembus") landed alone at the top of
  col 2.
- P6: the C word list's 2nd line ("helmplicht · leverancier") landed
  alone at the top of col 3.
- Fix: the instruction on P2–P6 → "Lis la page N et choisis la bonne
  réponse." (1 line — the short form already used by the P1 quiz,
  "Lis la page 1 et choisis la bonne réponse"). Applied to all five
  pages for consistency (5 `e.bridge` calls, count-verified in both
  trees). The P3 orphan is fixed by this alone (both list lines now in
  col 1: y=2535.4 / 2562.4); the P6 orphan is NOT (whole-item column
  breaks mean a line saved in col 1 does not pull the next item up —
  see F9). Result: run.py 0 `!!`, TOTAL 150; P3-ex 2526 → 2408.

## F9 — visual proofread: P6 C word-list orphan (gap, not wording)
F8 did not move the P6 list: the C list para (size 20, lh 1.35, bottom
2580) needs its start y ≤ 2533.0 to fit both lines in col 2, and it sat
at 2535.2 — 2.2 px short. The line saved in col 1 could not pull Q88
up (an exercise item only moves columns whole, with its trailing gap).
- Fix: P6 "C　WOORDEN" head gap 13 → 7 (`e.head("C　WOORDEN", 25,
  gap=7)`, count-verified in both trees; this literal is unique to P6).
  Head-to-instruction space 46.5 → ~40.5 px, still a clear break.
- Result: both list lines now in col 2 (y=2549.2 / 2576.2 < 2580).
  run.py 0 `!!`, TOTAL 150; P6-ex still ends 1926.
