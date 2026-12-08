# FIX-LOG — 2026-w51-es-nl

Fan-out build fixes, in build order. Spanish target text untouched in every
fix (freeze diff stays rc=0; only layout / Dutch explanation strings
changed). No core file touched.

## Fix A — P8 answer notes shortened ×20 (build 1 → build 2)

First build: 8× `FLOW OVERFLOW [P8-keys]` — Dutch P8 answer notes longer
than the Chinese notes they replaced, so the keys flow ran past the page
bottom. Fix per SOP §1.1 step 2 (one line per answer note): shorten 20
notes, meaning preserved. Notes appear only in the exercise registry, so
only the P8 keys changed; P1–P7 SVGs byte-identical after the rebuild.
Script: `scratch-fanout-es-nl-dec08/fix_notes.py` (count-verified
whole-literal replacements).

1. "De Santo Tomás-markt in Bilbao is op maandag 21 december" →
   "Santo Tomás-markt in Bilbao: maandag 21 december"
2. "De Goya-nominaties worden bekendgemaakt op dinsdag 15 december om
   11.00 uur" → "Goya-nominaties: dinsdag 15 december, 11.00 uur"
3. "De Forqué-prijzen worden uitgereikt op zaterdag 19 december in IFEMA"
   → "Forqué-prijzen: zaterdag 19 december, IFEMA"
4. "«Avengers: Doomsday» komt uit op donderdag 17 december" →
   "«Avengers: Doomsday»: donderdag 17 december"
5. "De Goya-nominaties worden bekendgemaakt op 15 december" →
   "Goya-nominaties: 15 december"
6. "De zestiende finales van de Copa zijn van 15 tot 17 december" →
   "Zestiende finales Copa: 15–17 december"
7. "Speelronde 6 van de Champions League is op 8 en 9 december" →
   "Champions League, speelronde 6: 8 en 9 december"
8. "más + importante (belangrijker dan een vriendschappelijke wedstrijd)"
   → "más + importante (belangrijker dan een oefenwedstrijd)"
9. "De laatste aflevering is op donderdag 31 december, ook in de bioscoop
   in de VS" → "Laatste aflevering: donderdag 31 december, ook in de
   VS-bioscoop"
10. "18 liedjes worden bekend op donderdag 17 december" → "18 liedjes:
    donderdag 17 december"
11. "Deel 1 kwam uit op 26 november en liet het platform even vastlopen"
    → "Deel 1: 26 november; platform liep even vast"
12. "Of de winnaar naar het Eurovisiesongfestival gaat, is nog niet
    beslist" → "Eurovisie-deelname: nog niet beslist"
13. "Zonder meerderheid moet een partij met anderen onderhandelen" →
    "Zonder meerderheid: onderhandelen met anderen"
14. "Feijóo onderhandelt achter gesloten deuren met Abascal over de
    investituur" → "Feijóo–Abascal: gesprekken achter gesloten deuren"
15. "escuchar → escucharemos (wij zullen luisteren)" → "escuchar →
    escucharemos (wij luisteren)"
16. "De tijd staat vooraan, het werkwoord op de tweede plaats" → "Tijd
    vooraan, werkwoord op plaats 2"
17. "Het vraagwoord staat vooraan" → "Vraagwoord vooraan"
18. "Vergelijk met de originele tekst" → "Vergelijk met het origineel"
19. "cesta de Navidad = kerstboodschappen" → "kerstboodschappen"
20. "¿a qué hora cierra la administración? hoe laat sluit het loket?" →
    "¿a qué hora cierra la administración? hoe laat sluit het?"

Rebuild (build 2): zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; P8-keys
flow ends y=2548 (bottom 2560).

## Fix B — P7 occlusion, 8 flags (build 2 → build 3)

`occlusion_audit.py` on build 2: 8 flags, all on P7 (core P7: 0 flags).
Root causes: (a) the Dutch quote translations wrapped to 2 lines in the
fixed 108px row pitch (the Chinese translations fit 1 line), overlapping
the next row's Spanish quote; (b) the P7 column-3 boxes ran ~70px taller
in Dutch, pushing the "LA PRÓXIMA SEMANA" band (py=2569.89) into the
footer rule (y=2596) and footer text. Script:
`scratch-fanout-es-nl-dec08/fix_p7.py` (count-verified whole-literal
replacements; all widths measured with `svglib.wrap`/`text_w` first).

- Quote translations shortened to 1 line each (incl. the " (Pagina N)"
  suffix, 19.5pt in 884.5px; measured 729–846px):
  - #2: "…live op televisie en radio." → "…live." (dropped "op televisie
    en radio"; "live" keeps the broadcast sense)
  - #6: "Speelronde 17, de laatste voor de winterstop, wordt gespeeld in
    het weekend van 19 en 20 december." → "Speelronde 17, de laatste voor
    de winterstop: weekend van 19 en 20 december."
  - #7: "Op donderdag 17 december worden de 18 liedjes van het Benidorm
    Fest 2027 bekendgemaakt." → "Donderdag 17 december: de 18 liedjes
    van het Benidorm Fest 2027 worden bekend."
  - #8: "In de eerste stemming heeft de kandidaat de absolute
    meerderheid nodig: 176 van de 350 zetels." → "Eerste stemming:
    absolute meerderheid nodig — 176 van de 350 zetels."
  - #1, #3, #4, #5 already 1 line; unchanged.
- Word-box Dutch para 4 → 2 lines: "corazonada = voorgevoel, intuïtie:
  de kerstloterijcampagne van dit jaar heet Corazonada en is een
  eerbetoon aan orgaandonoren." → "corazonada = voorgevoel, intuïtie: de
  kerstloterijcampagne heet Corazonada." (the homage to organ donors is
  stated in the Spanish word-box text directly above; box heights are
  wrap-computed, so the box shrinks automatically).
- Letters-box Dutch note 4 → 3 lines: "Bij het sluiten van dit nummer
  waren er nog geen echte brieven binnen; daarom staat hier een
  voorbeeldbrief. De belofte gaat mee naar VOL.9." → "Geen echte brieven
  binnen: een voorbeeldbrief. De belofte gaat mee naar VOL.9."

Rebuild (build 3): zero warnings; TOTAL 150; P7 col3 ends 1963.89 (was
2050.89, −87px); band py=2482.89, band bottom 2578.89, 17px clear of the
footer rule. `occlusion_audit.py`: **0 flags**. Only P7 SVG changed
(P1–P6, P8 byte-identical to build 2).

## Fix C — P1 BREVES spill (build 2 → build 3)

`spill_sweep.py` on build 2: 1 SPILL — P1 box=(1439.5,1874,422.5,416)
bottom=2290, last line "bajo la lluvia." +10.40px below the box. Verified
identical in core-es (same 1 SPILL, same string/offset): a pre-existing
core layout defect, not caused by the fan-out (Spanish text and box
geometry unchanged from core). Fix, layout-only, no text touched: BREVES
box height 416 → 432 (`content12.py`, `p.rect(bx, 1874, CW, 432,
fill=BOX)`); box bottom 2306, 6px clear of the quiz rule at y=2312.
Re-run: `spill_sweep.py` **0 SPILL**, 77 OBSERVE. Only P1 SVG changed.

## Date check — no fix needed

Every Dutch date in notes/gloss boxes/box parentheticals was checked
against the Spanish target text and the calendar (`date -d`,
Europe/Amsterdam; full list in `proofread-round1.md`). All match (El
Gordo dinsdag 22 dec; Goya-nominaties dinsdag 15 dec 11.00 uur; Forqué
zaterdag 19 dec; Benidorm-finale zaterdag 30 jan 2027; Santo Tomás-markt
maandag 21 dec; investituur 15–20 jan; pensioenleeftijd 1 jan 2027).
No stale native-language date strings found; no re-render triggered by
this check. (The three P5 dates named in the coordinator's scope-addition
note — Bocchi, Leslie, Hi-Life — do not appear in this edition; that note
was later withdrawn by the coordinator as addressed to another edition.)

## Gates after build 3 (see KIT §7 for full outputs)

run.py TOTAL 150, 0 warnings · freeze diff rc=0 (added CJK 8, all U+3000;
added Latin 449) · p8 extract 150/150 · p8 compare CLEAN (keydiff
[137, 138]) · occlusion 0 flags · spill 0 SPILL · boxtitle 0 DEFECT
(2 OBSERVE, inherited from core).

## Fix D — P8 note 103 restores the future marker (build 3 → build 4)

Independent proofread round 2, Issue 1: Fix A #15 had shortened
`(wij zullen luisteren)` to `(wij luisteren)`, dropping the future marker
while glossing a future form (`escucharemos`) in the very column teaching
the future simple; core note is `escuchar → escucharemos（我们将听）`
("we WILL listen"). Siblings 101 `(zal worden getrokken)` and 102
`(ik zal kopen)` keep "zal".

- `content7.py:27`: `escuchar → escucharemos (wij luisteren)` →
  `escuchar → escucharemos (wij zullen luisteren)`.
- Reflow check: the longer note wraps to two lines on P8
  ("…(wij zullen / luisteren)"), but the P8-keys flow still ends y=2548
  (bottom 2560, 12px slack, same as build 3) and the MEASURED P8 last
  baseline is still y=1899.11pt / SVG last key line y=2532.14 — total line
  count unchanged, no shortening needed, no other text touched.
- Verified in the render: P8 card crop shows the two-line note clean,
  no overlap with 104 below; print PDF text layer carries the note
  (split across the wrap newline); `.text.md:1289` carries it on one line;
  old string `(wij luisteren)` is 0× in all 8 SVGs, `.text.md` and the
  print PDF text layer.

## Fix E — P8 note 110 Dutch possessive (build 3 → build 4)

Independent proofread round 2, Issue 2: bare-apostrophe possessive
(`Cambridge’`) is only correct for names ending in s/x/z; `Cambridge`
takes -s. Siblings 109 `Oxfords…` and 111 `FundéuRAE’s…` carry the -s.

- `content7.py:57`: `Cambridge’ woord van het jaar: human` →
  `Cambridges woord van het jaar: human`.
- Verified in the render: P8 card shows `110. human — Cambridges woord
  van het jaar: human` on one line; print PDF text layer, P8 SVG and
  `.text.md:1303` each carry it 1×; old string `Cambridge’ woord` is 0×
  in all 8 SVGs, `.text.md` and the print PDF text layer.

## Gates after build 4 (see KIT §7 for full outputs)

run.py TOTAL 150, 0 warnings; P8-keys flow ends y=2548 (same as build 3) ·
freeze baseline 8/8 · freeze diff rc=0 (added CJK 8, all U+3000; added
Latin 450, +1 from the "Cambridges" note) · p8 extract 150/150 ·
p8 compare CLEAN (keydiff [137, 138]) · occlusion 0 flags · spill
0 SPILL (77 OBSERVE) · boxtitle 0 DEFECT (2 OBSERVE, inherited from core) ·
checks.py PASS rc=0 · print/web text layers byte-identical (49,060 bytes
each, SHA 24902592eb…; TO-FILL 19 each) · P8 min font 10.125 pt ·
P8 last baseline MEASURED y=1899.11pt (same as build 3) · 8 cards viewed,
no overflow/overlap/footer intrusion. Only the P8 SVG changed
(93b85a3f… → f4f01934…); P1–P7 SVGs byte-identical to build 3.
Build 4 SHAs: print 886d6ae8… (1,558,958 B), web b694d550… (412,728 B),
text c283701c… (52,672 B). Render lock: claimed 10:04:51Z after 1115s
polling (fix-es-nl-r2-dec08 pid 2016), available memory 1,780MB,
released 10:06:53Z; a runtime restart ~09:44Z killed the first waiter
and orphaned the previous holder's lock (holder pid dead, no render
process alive — verified before removing it).

## Fix F — P8 note 14 names the wrong square (build 4 → build 5)

Independent proofread round 3, Issue 1: the note read "La Navideña op de
Plaza Mayor is open tot 7 januari". Wrong square: this edition's own P2
article says "La Navideña de la Plaza de España, en Madrid, abre hasta
el 7 de enero", stem 14 and key 24 (answer B) also say Plaza de España,
and the fresh-checked fact is La Navideña 2026–27 at Plaza de España,
21 Nov–7 Jan. Origin: core-es note carries the same error
(`core-es/content12.py:264`, "马约尔广场 Navideña 开到 1 月 7 日"),
faithfully translated — inherited from core, fixed in this edition per
the settled rule; core untouched.

- `content12.py:264`: `La Navideña op de Plaza Mayor is open tot
  7 januari` → `La Navideña op de Plaza de España is open tot 7 januari`.
- The Plaza Mayor market (27 Nov–31 Dec, 104 casetas) is a different,
  correct fact and was NOT touched: article sentence, caption, stems 13/
  23/24, key 23 note, and the P7 quote ("De markt op de Plaza Mayor is
  open van 27 november tot 31 december") all stay as-is.
- Reflow: replacement is 4 chars / 5 bytes longer (ñ = 2 bytes UTF-8);
  measured with the real wrap function the note still fits 1 line
  (393.6px < 422.5px), same SVG y=1791.56, no shift.
- Verified in the render: P8 card crop (`qc-p8-014.png`, from the final
  slimmed print PDF) shows the note on one clean line; `.text.md:1111`
  carries it; print PDF text layer carries it 1×; old string
  `Plaza Mayor is open` is 0× on P8 (1× remaining in the whole edition =
  the correct P7 quote, in SVG + `.text.md` + PDF text layer each 1×).

## Fix G — P8 note 135 gives a wrong grammatical analysis (build 4 → build 5)

Independent proofread round 3, Issue 2: the note read "(onderwerp +
werkwoord + voorwerp)" for "El sábado es la gala de los Forqué." A
copular sentence has no direct object: "el sábado" is a time adverbial,
"la gala de los Forqué" is the subject after the copula "es". Origin:
core-es note carries the same error (`core-es/content8.py:65`,
"主语 + 动词 + 宾语") — inherited, fixed here; core untouched.

- `content8.py:65`: `onderwerp + werkwoord + voorwerp` → `Tijd vooraan,
  werkwoord, dan onderwerp` (the proofreader's suggested wording; matches
  siblings 133 "Tijd vooraan, werkwoord op plaats 2" and 134 "De tijd
  staat vooraan").
- Reflow: still 2 lines, same SVG y=2071.58/2087.24, no shift.
- Verified in the render: P8 card crop (`qc-p8-135.png`) shows the two
  lines clean, no overlap with 136 below; `.text.md:1353` carries it on
  one line; print PDF text layer carries it (split across the wrap
  newline); old string `onderwerp + werkwoord + voorwerp` is 0× in all
  8 SVGs, `.text.md`, and the print PDF text layer.

## Fix H — P8 note 45, same copular error (build 4 → build 5; scope addition)

Found by this fix agent's mandated sweep of the wrong-analysis pattern
(grep for `onderwerp + werkwoord + voorwerp` hit `content34.py:106` as
well as `content8.py:65`); the coordinator's scope addition the same
morning confirmed it (the es-pt proofreader found the same class by an
all-"objeto" sweep). "Granada será Capital Europea de la Cultura en
2031.": "será" is copular; "Capital Europea de la Cultura" is the
predicative complement, NOT a direct object; "en 2031" is time. Round 3
verified word order 133–136 but not this P3 set, so it slipped through.

- `content34.py:106`: `onderwerp + werkwoord + voorwerp + tijd` →
  `onderwerp + koppelwerkwoord + naamwoordelijk deel + tijd`.
  Wording: "koppelwerkwoord" (copula) rather than the coordinator's
  example "werkwoord", because the copula is precisely the point of the
  correction; "naamwoordelijk deel" is the standard Dutch term for the
  predicative complement. Sibling notes 102/104 keep "onderwerp +
  werkwoord + tijd" — correct there ("se anuncian", "llega" are lexical
  verbs); only 45 and 135 were wrong.
- Reflow: still 2 lines, same SVG y=1550.78/1566.44, no shift.
- Verified in the render: P8 card crop (`qc-p8-045.png`) shows the two
  lines clean, no overlap with 46 below; `.text.md:1173` carries it on
  one line; print PDF text layer carries it 1×.

## Gates after build 5 (see KIT §7 for full outputs)

run.py TOTAL 150, 0 warnings; P8-keys flow ends y=2548 (same as build 4) ·
freeze baseline 8/8 · freeze diff rc=0 (added CJK 8, all U+3000; added
Latin 450, same as build 4 — the three fixes replace strings inside
existing notes, adding no new Latin string) · p8 extract 150/150 ·
p8 compare CLEAN (keydiff [137, 138]) · occlusion 0 flags · spill
0 SPILL (77 OBSERVE) · boxtitle 0 DEFECT (2 OBSERVE, inherited from core) ·
checks.py PASS rc=0 · style_check.py ran, rc=0 (P8 min font 10.12pt;
CJK in visible text 0; 138 badges, no mismatches) · print/web text
layers byte-identical on the FINAL slimmed files (49,088 bytes each,
SHA 031739f8…; TO-FILL 19 each) · P8 min font 10.125 pt · P8 last
baseline MEASURED y=1899.11pt (same as build 4) · `.text.md` diff vs
build 4 is exactly the 3 fixed lines (52,672 → 52,700 bytes, +28 = +5
note 14 incl. ñ as 2 bytes, +17 note 45, +6 note 135) · P8 card viewed
from the final slimmed print PDF (crops 014/045/135 + footer, all clean).
Only the P8 SVG changed (f4f01934… → 47ca5aab…); P1–P7 SVGs byte-identical
to build 4. Build 5 SHAs (slimmed): print e0c2dc5c… (256,934 B), web
0e3e6910… (276,075 B), text 7488c359… (52,700 B). Render lock: claimed
10:30:01Z after 5s polling (fix-es-nl-r3-dec08 pid 28890), available
memory 1,700MB, render + slim done 10:32:44Z, released 10:32:44Z.

## Fix I — Stranger Things anniversary reframe (build 5 → build 6)

Round-4 FINAL does not stand in substance: the edition dated the season-5
release to December 2026. It aired in 2025: Vol 1 Wed Nov 26, 2025; Vol 2
Thu Dec 25, 2025; finale Wed Dec 31, 2025 (`date -d`: 2025-12-25 Thu,
2025-12-31 Wed, 2026-12-25 Fri, 2026-12-31 Thu). Pattern proven by es-pt
build 11 (round-6 independent proofread FINAL, 0 issues, same reframe).
Seven changes, all in `content56.py`; Spanish strings verbatim identical
to es-pt (lines 24/39/51/76 byte-identical; line 101 differs only in the
Dutch instruction word "Vul in" vs pt "Complete"); Dutch glosses reworded
in-edition style:

1. Article para: "el viernes 25 de diciembre llega" → "hace un año, el
   jueves 25 de diciembre de 2025, llegó"; "se estrenó" → "se había
   estrenado"; "el jueves 31 de diciembre" → "el miércoles 31 de
   diciembre"; "¿qué pasará" → "¿qué pasó".
2. Fact box: "25 — de diciembre, viernes: «Stranger Things», volumen 2"
   → "25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un
   año" (NL gloss: vrijdag → donderdag, + "een jaar geleden").
3. shb line 1: "el viernes 25 llega «Stranger Things»." → "el viernes 25
   vuelve «Stranger Things», un año después." ("viernes 25" stays — Dec
   25, 2026 IS a Friday; this line is about the present-day rewatch.)
4. etvous: "¿Ves «Stranger Things» el 25 o esperas al final?" → "¿Vuelves
   a ver «Stranger Things» el 25 o esperas al final?"; NL gloss "Kijk jij
   … op de 25e" → "Kijk jij … op de 25e opnieuw".
5. Q68 stem: "El volumen 2 de «Stranger Things» llega el..." → "…se
   estrenó el..."; key stays B; NL note "komt uit op 25 december" →
   "kwam uit op 25 december 2025".
6. Q69 note: "Laatste aflevering: donderdag 31 december, ook in de
   VS-bioscoop" → "…woensdag 31 december…" (finale was Wednesday).
   Sweep of ALL Dutch notes tied to Dec 25/31 weekdays: no other wrong
   weekday (Q68 note has no weekday; Q120 note "keert terug op 25
   december" has none; P3/P7 31-december notes carry no weekday).
7. Q78 stem: "Todos están ___ el capítulo final. (esperar)" → "Todos
   estaban ___ el capítulo final. (esperar)"; key "esperando" unchanged.

Deliberately NOT changed: Q69 options/key C; Q76 gerund "El 25 estaremos
___ «Stranger Things»." key "viendo" (a Dec 25, 2026 rewatch); D V/F "El
volumen 1 se estrenó el 26 de noviembre." key Verdadero; P8 Q120
"«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)" key B;
"El ___ final es el 31 de diciembre." key "capítulo"; notes 14/45/135
(verified intact in build-6 text.md: lines 1111/1173/1353). Core untouched.

- Registry diff vs build 5 (own scratch `registry-build5.json` vs
  `registry-build6.json`, dumped by `dump_reg6.py` into this fix's scratch
  dir): exactly 2 entries changed — 68 (note) and 69 (note). Q78's stem is
  not stored in the registry (key "esperando" unchanged, as required).
- Old strings 0× in source, all 8 SVGs, `.text.md`, and BOTH PDF text
  layers (page-scoped PyMuPDF check): "el viernes 25 de diciembre llega",
  "el jueves 31 de diciembre, también", "Todos están ___ el capítulo
  final", "donderdag 31 december", "komt uit op 25 december".
- `.text.md` diff vs build 5 is exactly the 9 changed lines
  (603/613/623/631/633/649/679/1219/1221), nothing else; 52,700 → 52,814
  bytes (+114), 1,383 lines, SHA-256
  7e1f3c1c2af5c7be99a8d0c0076e17b6f1b60cddde782e43a05a0a2dd83cbb00.
- Only p5 and p8 SVGs changed vs build 5: p5
  04d608fc… → 00558e9c…; p8 47ca5aab… → 44d2aa91…; P1–P4, P6, P7
  byte-identical to build 5. P1 SVG byte-identical (D2 scan).
- Visual check (rendered cards): P5 article reflows cleanly, ends "¿qué
  pasó con Once y con Vecna?"; fact-box Stranger entry wraps to 4 lines
  inside its box; shb + etvous + NL gloss clean in col 3; Q68 stem, Q78
  stem clean in P5 exercises; P8 crop shows Q68 note one line
  ("…kwam uit op 25 december 2025") and Q69 note two lines ("…woensdag 31
  december, ook in de VS-bioscoop"), no overlap with 70 below.

## Gates after build 6 (see KIT §7 for full outputs)

run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; P8-keys flow ends
y=2548 (same as build 5; 12px slack intact — Q68 note stayed one line,
Q69 note stayed two lines) · freeze baseline 8/8 · freeze diff rc=0
(added CJK 8, all U+3000; added Latin 470 vs build 5's 450 — per-page
freeze-diff JSON comparison: pages 1–4, 6, 7 identical; only p5/p8 moved,
and only Stranger Things reflow fragments) · p8 extract 150/150 · p8
compare CLEAN (keydiff [137, 138]) · occlusion 0 flags (LINEX appears
only in the selftest line) · spill 0 SPILL (77 OBSERVE, same as build 5) ·
boxtitle 0 DEFECT (2 OBSERVE, same as build 5; 292 body lines) ·
checks.py PASS rc=0 · style_check.py rc=0 (P8 min font 10.12pt; CJK in
visible text 0; 138 badges, no mismatches; min fonts identical to build 5)
· print/web text layers byte-identical per page (49,202 bytes each, SHA
dc20b97e…; TO-FILL 19 each) · P8 last baseline MEASURED y=1899.11pt (same
as build 5) · SVG last key line y=2532.14. Build 6 SHAs (slimmed): print
64883261… (257,032 B), web a4b9401a… (276,165 B), text 7e1f3c1c…
(52,814 B), ABSTRACT unchanged 134c358f…. Render lock: claimed 12:05:53Z
after 360s polling (fix-es-nl-stranger-dec08 pid 5654), available memory
1,893MB, render + slim done 12:07:37Z, released 12:07:37Z.
