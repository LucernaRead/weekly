# Independent proofread — 2026-w51-es-fr, BUILD 5 (round 2)

**Scope:** full independent proofread of build 5 as rendered (shipped slimmed
PDFs, checked-in SVGs, text export), SOP §8. I did not build this edition.
Builder self-proofread (`proofread-round1.md`) and `FIX-LOG.md` /
`WEEKLY-KIT.md` were read first and **nothing in them was taken on trust**:
every SHA, gate, measurement and claim below was re-run or re-measured
independently. Scratch (all logs, scripts, crops, card renders):
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-fr-r2-dec08/`.
No `checks.py` exists for this edition and none is claimed (see §7).

## 1. SHA / size verification (all match KIT §9)

| File | Bytes | sha256 | |
|---|---|---|---|
| `La-Lucerna-VOL8-es-fr.pdf` (print, slimmed) | 255,412 | `9f6051d0859fc96c8b02d1b71555c8b76cc734599bbd7ec241f3b01e73ec9186` | match |
| `La-Lucerna-VOL8-es-fr-web.pdf` (web, slimmed) | 274,580 | `d6314fd308bbfac46af41a48306c118d74b0b235ad7988b9d081cd5aca6018dc` | match |
| `2026-w51-es-fr.text.md` | 53,422 | `9f47057ef3445ee3310c42953b16c24a170e79c36c6088fb52c04df88471f8de` | match |
| `ABSTRACT.txt` | 422 | `804a0f6b44d63e54383ea9a49879cc6d38acd750abef5dbd1e670ab596d7704d` | match |

All 8 SVG hashes match KIT §9 in full (p1 `e418df82…`, p2 `fa31a5b4…`,
p3 `8a76eb2b…`, p4 `9a524c5e…`, p5 `7b32cb42…`, p6 `fcf2d6c9…`,
p7 `76b47722…`, p8 `fba87e9b…`).

## 2. Gates re-run from scratch (tools run)

- `run.py` on a scratch copy (no in-place run): rc=0, **TOTAL 150**,
  A2 48 / B1 74 / B2 28; by page P1 10, P2–P6 18 each, P7 12, P8 38;
  MODELO 99 words; **0** `FLOW OVERFLOW` / `HEAD TOO WIDE` / warnings.
  All flow ends identical to KIT §7 (P1-citas 2262/2300, P1-quiz 2491/2560,
  P3-ex 2495/2580, P7 col3 1963.89 = core, P8-keys 2533/2560). Re-run SVGs
  byte-identical to shipped (8/8, `run-r2.log`).
- `freeze.py baseline` (core-es scratch copy): **8/8 SVGs byte-identical**,
  core integrity re-hash clean (`freeze-baseline.log`).
- `freeze.py diff` (core SVG vs edition SVG): rc=0. Added CJK **8 total,
  all U+3000** (one per page). Added Latin strings **436**.
- `p8.py extract`: **150/150**. `p8.py compare` vs freeze-baseline core P8:
  **CLEAN**, missing=[], extra_count=0, keydiff=[137, 138] (the two TRADUCE
  keys, French translations — expected, per W50 es-fr precedent).
- Registry three-way (own dump script on scratch copies, never the
  edition's `dump_reg.py` in place): edition vs core registry
  keydiff=**[137, 138, 150]** (137/138 TRADUCE; 150 translated
  open-question label). Printed P8 keys parsed from the shipped PDF text
  layer vs edition registry: **0 mismatches** (149 parsed + 150, the
  "✓ Voir le texte modèle…" line).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent), **0 flags**.
- `boxtitle_check.py`: 34 titles, 283 body lines, **0 DEFECT, 2 OBSERVE**,
  0 marginal. Both observes inherited from the core: P2 'Les marchés de
  Noël' over +202.0px (core +112.0px), P5 'En chiffres' over +93.7px
  (core +17.7px).
- `spill_sweep.py`: 30 boxes, 77 candidates, **0 SPILL**, 77 OBSERVE.
  The build-4 SPILL is gone (see §3).
- `style_check.py` on the shipped slimmed print PDF: rc=0; badges 138,
  no mismatches; paper #fbfaf6 present; CJK chars in visible text 0;
  VOL.4/VOL.5 counts 0; P8 min font 10.12pt (whole-doc min 10.12pt,
  above the SOP §1.1 floor of 9.75pt).
- D2 eaten-space junction scan (own script on the shipped PDF's PyMuPDF
  spans): **1 flag** — P1 sommaire row 7, "Tres niveles, tres
  herramientas" / "A2" (see §6, observation 2; adjudicated, not a defect).
- `pdftotext` print vs web on the shipped slimmed files: **byte-identical,
  50,250 bytes**; 8 pages, 1462.5 × 2025 pts.

## 3. P1 BREVES spill fix — VERIFIED on the rendered P1 card

SVG-measured in `svg/p1-portada.svg`: BREVES rect
`<rect x="1439.5" y="1874" width="422.5" height="432"/>` → bottom **2306**
(height 432, as in siblings es-it/es-de/es-ru/es-ko/es-nl).
"bajo la lluvia." baseline **y=2300.4, 5.6 px inside** the box bottom;
olive rule at y=2312; quiz header ("QUIZ RELÁMPAGO") at y=2348,
**42 px clear** of the box bottom. Visually confirmed on the rendered
P1 card at 150 DPI (`p1-breves-r2.png`, `p1-breves-2x-r2.png`):
"bajo la lluvia." sits inside the beige box with beige space below it
before the box edge; the green line below the box is the full-width
olive rule, not the box edge; the quiz header is well clear below.
The build-4 SPILL is fixed; the spill gate reports 0 SPILL.

## 4. P8 last baseline — MEASURED from PDF span origins

Lowest answer baseline on P8, from the shipped print PDF span origins
(PyMuPDF, not a flow cursor): **"111. arancel — …" origin y=1911.54 pt
→ SVG y=2548.7**. Footer text origin y=1968.0 pt → SVG 2624.0.
Clearance: **56.46 pt = 75.3 SVG px** to the footer text;
47.3 SVG px to the footer rule (SVG y=2596). P8-keys flow end
(2533/2560) is not the baseline. Confirms the builder's 75.3 px figure
exactly. Bottom-of-page crop (`p8-bottom-r2.png`) shows keys 148–150
and the footer clean, with clear space between them.

## 5. The two corrected notes — VERIFIED (exact strings)

- **Note 135** (`text.md:1355`, P8 key 135, one line, crop
  `p8-key135-r2.png`): "El sábado es la gala de los Forqué.
  **(Temps + V + sujet)**" — **correct, and the builder's adjudication
  is sound.** "El sábado" is a fronted time adjunct, not the subject;
  the post-verbal NP "la gala de los Forqué" is the subject — the same
  fronted-time + postposed-subject structure as sibling key 133
  ("El martes se sortea El Gordo", Temps + verb + subject). The brief's
  example "(Temps + verbe + attribut)" would leave the sentence
  subject-less: if "el sábado" is Temps and "la gala" is attribut, no
  constituent is left to be the subject. The only reading under which
  "la gala" is attribut ("Saturday is the gala [day]") is the
  identificational reading, not the natural reading of this listing
  sentence. "(Temps + V + sujet)" is the precise analysis.
- **Note 45** (`text.md:1175`, P8 key 45, wraps to 2 lines, crop
  `p8-key45-r2.png`): "Granada será Capital Europea de la Cultura
  en 2031. **(S + V + attribut + temps)**" — **correct.** "será" is
  copular; "Capital Europea de la Cultura" is the attribut du sujet,
  not an object; "en 2031" is time. Bare "C" would read as complément
  (d'objet), which a copula cannot take.
- **Copular-error sweep:** all eight sentence-formation analysis notes
  reviewed — 43 "S+V+temps", 44 "S+V+temps", 45 (above), 46 "indirecte.",
  133 "Temps, verbe ensuite", 134 "Le temps d'abord", 135 (above),
  136 "Mot interrogatif en tête". No other copular-error instance.
  `grep` over `content*.py`, `bslib4.py`, `svglib.py`: zero "objet" /
  "COD" / "complément d" remain, as claimed.
- **Note 14:** "La Navideña de la **Plaza de España**" — correct square,
  unchanged (3 occurrences in `svg/p2-vida.svg`; key 14 note:
  "La Navideña de la Plaza de España dure jusqu'au 7 janvier").

## 6. Full read, keys, arithmetic, weekdays, visuals

- Read `2026-w51-es-fr.text.md` end to end (1,385 lines). **All 150 keys
  verified against their stems and the articles** (spot list in the
  scratch log; every key number checked in the read). Examples:
  7=B mardi 22, 8=C 125.000, 22=B 23 décembre, 23=B tronco,
  24=B Plaza de España, 30=C 232, 48=A 21:00, 49=C 21:00, 56=más
  importante, 57=muchísimos, 58=peor, 59=mejor, 60–64 pretérito perfecto
  (ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado),
  75–78 gerunds, 104=B tendré, 112=B 1er décembre, 121–128 P8-B,
  129–132 P8-C (Lucía / Diego / décimo / "Dos ciudades, una semana"),
  141–144 matching (c/a/b/d), 145–149 dialogue (all A), 150 open
  question. MODELO word count re-counted from the text.md model text:
  **99 words**.
- Arithmetic re-checked: 29 Nov → 23 Dec = **24 days**; 29 Nov → 15–20
  Jan = **47–52 days**; 176 + 174 = **350**; 8.6% is more than double
  4.1% (2×4.1 = 8.2) ✓; 2,870 − 98 = 2,772 (2025 total, implied) ✓.
- Every weekday pair re-checked with `date -d` (Europe/Paris): Mon 14,
  Tue 15, Wed 16, Thu 17, Fri 18, Sat 19, Sun 20, Mon 21, Tue 22,
  Wed 23, Fri 25, Thu 31 Dec 2026; Sun 29 Nov; Thu 26 Nov; Fri 27 Nov;
  Sat 21 Nov; Thu 3 Dec; Sun 6 Dec; Thu 10 Dec; Tue 26 / Thu 28 /
  Sat 30 Jan 2027; Sat 6 Feb 2027; Fri 15 / Wed 20 Jan 2027; Thu 7 Jan
  2027; Sat 14 Nov — **all consistent with the edition text**.
- All 8 rendered cards viewed in full at 150 DPI (`view-1.png` …
  `view-8.png`): **no overflow, overlap, truncation, or footer
  intrusion** on any page. French badge/footer on all 8 pages; TO-FILL
  **19** in both the text export and the SVGs; no non-U+3000 CJK in
  visible text.
- P7 quotes verified programmatically: all 8 verbatim in the P7 quotes
  box **and** in the P1–P6 article text (8/8 both ways).

## 7. Freeze-diff adjudication (word level) + the 437 → 436 note

My independent `freeze.py diff` gives **436 added Latin strings**,
matching the builder's build-5 freeze JSON (436) — not the 437 the
KIT recorded for build 4. The 437→436 explanation is **confirmed**:
the fanout scratch `freeze-diff.json` is timestamped 2026-12-08
08:31:58, **before** `fix_gates.py` ran (~08:34, `build4.log`
08:35:27), so it still listed the pre-fix P1 strings ('En chiffres',
2-line gloss); the true post-fix build-4 count was already 436.
This is a KIT record observation, not a content defect.
Word-level adjudication of the 436 (`freeze-adjudication-r2.log`):
a French-indicative-token filter left 81 suspects, each checked by
hand — all are masthead furniture ("HEBDOMADAIRE ESPAGNOL VOL.8"),
section labels ("Sommaire", "Vie", "Culture", "Sport", "Jeunesse",
"EXERCICES", "Associer", "Reformuler", "Erreurs", "Focus langue"),
U+3000 separators, wrap fragments of French glosses quoting Spanish
terms, or P8 keys in the "N. \<Spanish key\> — \<French note\>" format
(the Spanish is the answer key itself, present in the core).
Removed strings >40 chars with no CJK are all P8-key rewrap prefixes;
each has its full key present among the added strings — except key 149,
which is a TRADUCE key (core "149. A — ¿a qué hora cierra la
administración?" → edition "149. A — À quelle heure ferme
l'administration ?"), expected like 137/138. **No Spanish target
sentence was added or lost. Spanish target text frozen.**

## 8. Fresh fact-checks (2026-12-08 web sources, not the core's citations)

- **El Gordo:** Tue 22 Dec 2026, 9:00, Teatro Real; 2,870M € (+98M),
  205 series, 100,000 numbers, décimo €20, Gordo €400,000, 2nd
  €125,000, 3rd €50,000 — confirmed (SELAE figures via multiple
  outlets). "1.807 de los premios" is the prize drum's 1,807 balls.
- **Granada ECOC 2031:** announced Thu 3 Dec 2026, Museo Arqueológico
  Nacional, by Tanja Mlaker (Comité de Expertos president); beat
  Cáceres, Las Palmas de Gran Canaria, Oviedo; shared with Victoria,
  Gozo; motto "Una llave para Europa"; process began with nine cities
  — confirmed (La Moncloa, 3 Dec 2026).
- **Goya:** nominations Tue 15 Dec, 11:00, Irene Escolar & Ricardo
  Gómez, Academia YouTube channel, 232 Spanish features, 41st edition,
  gala Sat 6 Feb 2027, Navarra Arena, Pamplona — confirmed.
- **Forqué:** Sat 19 Dec, 32nd edition, Palacio Municipal IFEMA Madrid,
  presented by Gorka Otxoa & Rocío Muñoz; fiction nominees «El ser
  querido», «La bola negra», «Tres adioses», «Yo no moriré de amor»;
  series nominees «Celeste T2», «El castillo», «Ravalear»,
  «Se tiene que morir mucha gente»; César Benítez Medalla de Oro;
  «La bola negra» 5 Forqué / 10 Feroz nominations, Spain's Oscar
  candidate — confirmed.
- **Benidorm Fest 2027:** 18 songs unveiled Thu 17 Dec; 896 songs
  received; artists as listed (Vicco, Merche, Isabel Aaiún, Bombai,
  Ladilla Rusa, Andrés Koi ex-Dvicio, Pipiolas); semis Tue 26 / Thu 28
  Jan 2027, final Sat 30 Jan, Palau d'Esports L'Illa — confirmed
  (RTVE, 14 Oct 2026).
- **Stranger Things:** Vol. 1 Thu 26 Nov (4 episodes), Vol. 2 Fri 25 Dec
  (3 episodes: "Shock Jock", "Escape from Camazotz", "The Bridge"),
  finale Thu 31 Dec, also in US cinemas — confirmed.
- **Words of the year:** Oxford "slopaganda" 1 Dec (+1,300% usage),
  Cambridge "human" 18 Nov, Collins "mogging" 3 Nov, Dictionary.com
  "maxxing" 25 Oct; FundéuRAE 2025 "arancel" 17 Dec — confirmed.
  (One tracker dates Cambridge to 17 Nov; Cambridge's own announcement
  and most sources say 18 Nov, as the edition states.)
- **P6 economy:** OCU Christmas basket **+8.6%**, 17 fresh foods, highest
  since 2018 (OCU, 3 Dec 2026) ✓; IPC Nov **4.1%**, pensions **+3.5%**
  from Jan 2027 with the final figure confirmed **Tue 15 Dec** — which
  is exactly why the edition leaves it TO-FILL ✓; retirement age 67
  on 1 Jan 2027 (scheduled statutory rise) ✓; Randstad **588,365**
  contracts **+9.1%** ✓; unemployment **−4,234** in November to
  2,418,399 (~2.4M) ✓.
- **29-N / investiture:** PP won 29 Nov; PP+Vox above 176; investiture
  mid-January — Senate president Pedro Rollán: "entre el 15-20 de
  enero" ✓; Cortes constituted Wed 23 Dec, 10:00 ✓; escrutinio general
  4–7 Dec ✓; PSOE gestora **22 members**, chaired by Francina Armengol,
  approved Sat 5 Dec ✓. The official 29-N result stays TO-FILL, as it
  should (provisional counts differ by source pending the general count).
- **Premieres:** «Vengadores: Doomsday» Thu 17 Dec, «Dune: Parte tres»
  Fri 18 Dec in Spain; «Dune» / «Dune: Parte dos» re-releases from
  4 Dec; «Puedes verlo todo» 25 Dec — confirmed.
- **Christmas markets (P2):** Plaza Mayor 27 Nov–31 Dec, 104 stands;
  Santa Llúcia since 1786; Feria del Belén Sevilla until 22 Dec;
  Madrid lights 21 Nov–6 Jan; Vigo since 14 Nov; La Navideña ice rink
  until 7 Jan; Santo Tomás Bilbao Mon 21 Dec — consistent with the
  edition text (dates as stated; no contradiction found in spot checks).
- **No factual error found** in any article.

## 9. No checks.py — equivalent coverage done instead

No edition-local `checks.py` exists for es-fr (never had one). I ran
none and claim no checks.py PASS. Equivalent coverage, done by hand in
this round: the 8 P7 quotes verified verbatim 2× each (article + P7
box, programmatically, §6); French badge/footer verified on all 8 pages
(style check: 138 badges, no mismatches, plus full visual read);
TO-FILL counted 19 in the text export and in the SVGs; 0 non-U+3000 CJK
in visible text (style check + freeze diff); all 150 keys verified
against stems/articles (§6) and printed-vs-registry parsed with
0 mismatches (§2).

## 10. Observations (not defects, no action)

1. **Settled — do not re-open:** the `.text.md` export header (week slug,
   "production source manuscript", build source file names, "## Page P1"
   headings) is the shared `export_text_fanout.py` template. Verified:
   the header matches the es-* siblings (line 1 "# The Lucerna" is the
   norm in 10 of 11 es-* siblings; only es-de says "# La Lucerna").
   Systemic template observation, not a defect for this edition.
2. P1 sommaire row 7: the level tag "A2→B2" sits 3.6 SVG px after the
   title "Tres niveles, tres herramientas" (measured with
   `svglib.text_w`; next-tightest row is 16.3 px), so it reads tight in
   the crop — but the glyphs do not touch, the tag is olive bold vs the
   dark regular title, and the layout is byte-identical in the FINAL
   core. Cosmetic, inherited, not a defect.
3. Keys 43/44 use compact "S+V+temps" while key 45 uses spaced
   "S + V + attribut + temps" — pre-existing style inconsistency
   (also noted in round 1); both readable, analyses correct.
4. Key 138 renders "El jueves suenan las canciones" loosely as "Jeudi,
   les chansons sont dévoilées" (unveiled vs sounded/played) — but it
   matches the core's own key semantics ("周四歌曲亮相") and the
   article's "se dan a conocer"; defensible paraphrase, inherited from
   the FINAL core, not a defect.
5. P7 error note "« cuando » + futur : le subjonctif" is terse shorthand
   (the rule is cuando + present subjunctive for future reference); the
   Spanish correction («Cuando se sortee El Gordo») is right and the
   note is not wrong in substance.

## Verdict

**Verdict: FINAL — 0 issues.**
