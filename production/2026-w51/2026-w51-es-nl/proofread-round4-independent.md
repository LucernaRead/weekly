# Proofread round 4 — independent — 2026-w51-es-nl (build 5)

Date: 2026-12-08. Proofreader: independent (round 4; not the builder).
Method: full SOP §8 proofread from scratch on build 5 as rendered. Read the
KIT (§7/§9 build-5 claims), FIX-LOG (fixes F/G/H) and both round-3 reports
first, then re-verified everything independently: all SHAs against disk, the
three round-3 fixes in the rendered P8 card + SVG + `.text.md` + both PDF
text layers, all 8 pages end-to-end (1,383-line `.text.md` + all 8 rendered
cards viewed), all 150 keys against their stems/articles (three-way:
registry vs `.text.md` vs P8 SVG), all weekdays/dates with `date -d`
(Europe/Amsterdam), all arithmetic, keydiffs 137/138/150, Dutch and Spanish
throughout, 19 TO-FILL verbatim, all gates re-run by me, D2 junction scan,
P8 last baseline measured from PDF span origins, facts fresh-checked
against 2026-12-08 sources, a full `voorwerp` sweep plus a sweep of every
sentence-formation note for the same copular-error class, and the build-5
slimming (fat vs slim text layers). Nothing taken from the builder's word.
Logs in
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-nl-r4-dec08/`.

## 0. Deliverables — SHAs verified against disk (all match the build-5 claims)

| file | bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-es-nl.pdf` (print, slimmed) | 256,934 | `e0c2dc5c678707dd85cdc9594065cb8194f385cf3216422aaf506486d6497ece` |
| `La-Lucerna-VOL8-es-nl-web.pdf` (web, slimmed) | 276,075 | `0e3e6910c4f6ed841866bc37c0fbe7eb14c3727d5751c67ddaa2f08f3af88c41` |
| `2026-w51-es-nl.text.md` | 52,700 | `7488c359c5d2298e774eee7a6c0b422ff9cdd290c256f68fc49ff5f496315a04` |
| `ABSTRACT.txt` | 285 | `134c358f222b4fcf038624f1640a2987e543ae5a9a6190faf3001635384fb2c0` |

8 SVG hashes match KIT §9 build 5 exactly (P1 `51347e2c…`, P2 `8869db79…`,
P3 `bf1b7d72…`, P4 `92405146…`, P5 `04d608fc…`, P6 `a8c38b0d…`,
P7 `2b4c140f…`, P8 `47ca5aab…`). P1–P7 byte-identical to build 4; only P8
changed (`f4f01934…` → `47ca5aab…`), as claimed. `ABSTRACT.txt` is one
Dutch line, no ASCII double quotes, names real topics (El Gordo,
investituur, Goya, Forqué, Benidorm Fest, La Liga), A2–B2, 150 exercises —
matches the edition.

`.text.md` diff vs build 4 is exactly the 3 fixed lines — proved, not
assumed: reversing the three fixes from the build-5 file reproduces a file
of 52,672 bytes with SHA `c283701c…`, exactly the build-4 `.text.md`
(`recon-b4.text.md` in my scratch dir). Byte delta +28.

## 1. The three round-3 fixes — verified in every layer (all correct)

- **Fix F (note 14)**: `content12.py:264` now reads
  `La Navideña op de Plaza de España is open tot 7 januari`.
  `.text.md:1111` carries it; P8 SVG one line at y=1791.56; print PDF text
  layer 1× on p8 (`14. 7 — La Navideña op de Plaza de España is open tot
  7 januari`); rendered crop `qc-p8-014.png`: one clean line, no wrap, no
  overlap with 13 above / 15 below. The correct Plaza Mayor fact is
  untouched: article, caption, stems 13/23/24, key-23 note, and the P7
  quote ("De markt op de Plaza Mayor is open van 27 november tot
  31 december") all stay as-is. `Plaza Mayor is open` is 0× on P8 and 1×
  in the whole edition (the P7 quote, in SVG + `.text.md` + both PDF text
  layers).
- **Fix G (note 135)**: `content8.py:65` now reads
  `Tijd vooraan, werkwoord, dan onderwerp`. `.text.md:1353` carries it on
  one line; P8 SVG two lines at y=2071.58/2087.24 (`…werkwoord,` /
  `dan onderwerp`); print PDF text layer carries it split across the wrap
  newline; rendered crop `qc-p8-135.png`: two clean lines, no overlap
  with 134 above / 136 below. Siblings 133 ("Tijd vooraan, werkwoord op
  plaats 2") and 134 ("De tijd staat vooraan") consistent.
- **Fix H (note 45)**: `content34.py:106` now reads
  `onderwerp + koppelwerkwoord + naamwoordelijk deel + tijd`.
  `.text.md:1173` carries it on one line; P8 SVG two lines at
  y=1550.78/1566.44; print PDF text layer 1×; rendered crop
  `qc-p8-045.png`: two clean lines, no overlap with 44 above / 46 below.
  Sibling notes 43/44 keep `onderwerp + werkwoord + tijd` — correct there
  (`se anuncian` is pronominal passive, `llega` intransitive; neither
  claims an object).
- **Old strings 0× everywhere**: `onderwerp + werkwoord + voorwerp`,
  `voorwerp` (anywhere), `(wij luisteren)`, `Cambridge’ woord` are 0× in
  all 8 SVGs, `.text.md`, and both PDF text layers (exact grep / PyMuPDF
  counts). New strings present: `Plaza de España is open` 1× on P8,
  `koppelwerkwoord` 1× on P8, `Tijd vooraan, werkwoord, dan onderwerp`
  in `.text.md:1353` and split across the P8 wrap.
- **Round-2 fixes D/E intact**: note 103 P8 SVG lines y=2295.78/2311.44
  (`escucharemos (wij zullen / luisteren)`), crop `qc-p8-103.png` clean;
  note 110 one line y=2519.06 (`Cambridges woord van het jaar: human`),
  crop `qc-p8-110.png` clean; print PDF text layer carries both.

## 2. Gates re-run by me (all logs in `scratch-proof-es-nl-r4-dec08/`)

| gate | result |
|---|---|
| `checks.py` (edition-local — it EXISTS in the edition dir, and **I ran it myself**) | **PASS, rc=0**: 8 quotes ×2 each; badge 1; footer `SPAANS WEEKBLAD VOL.8` ×8; TO-FILL 19; forbidden `2026-w51`/`W51`/`TODO`/`cover` 0; CJK-in-SVG 0; `Pagina N van 8` once per page 1–8 |
| `run.py` (in scratch copy only; OUT never repointed at the edition) | rc=0, TOTAL 150; A2 48 / B1 74 / B2 28; per page 10/18/18/18/18/18/12/38; MODELO 99 words (hand-counted by me = 99, matches); 0 FLOW OVERFLOW / HEAD TOO WIDE; P7 col3 ends 1963.89; P8-keys flow ends y=2548 (bottom 2560). Scratch-copy SVGs byte-identical to edition SVGs; edition SVGs re-hashed unchanged after the run |
| `freeze.py baseline` (core rebuild) | **8/8** SVGs byte-identical; core SVGs unchanged by the run (hashes match KIT §5) |
| `freeze.py diff` (core vs edition) | **rc=0**; added CJK 8, all U+3000 (furniture separators, 1 per page); added Latin 450 (same as build 4); added strings contain 0 CJK. Core Spanish text frozen — see §3 for the word-level adjudication |
| `p8.py extract` | **150/150**, numbers 1–150 continuous, no gaps/dupes |
| `p8.py compare` | **CLEAN** (missing=[], extra_count=0, uncertain=[]), keydiff=[137, 138] — see §4 |
| `occlusion_audit.py` | selftest OK (6 planted classes fired, clean controls silent); **0 flags** |
| `spill_sweep.py` | **0 SPILL**, 77 OBSERVE |
| `boxtitle_check.py` | **0 DEFECT**, 2 OBSERVE, both inherited from core (P2 `Kerstmarkten` +132px vs core +112px; P5 `Cijfers` +46.7px vs core +17.7px) — visually confirmed on cards: overhang into blank space, no collision |
| `style_check.py` (print PDF + SVG dir) | **rc=0**: P1–P8 min font 11.62/12.75/11.62/12.75/11.62/12.75/11.62/10.12pt; visible-text CJK 0; 138 badges, no mismatches; fills-outside-palette list is chart/image colours only, no FAIL |
| print/web PDF text (final slimmed files) | byte-identical per page, 49,088 bytes each, SHA `031739f8…`; TO-FILL 19 each, per page [1,0,2,5,0,11,0,0] (the bare `[TO-FILL]` substring counts 10 — 9 markers are split across span boundaries in extraction, all 19 verified present with context) |
| slimming check (new in build 5) | fat vs slim `pdftotext` raw text byte-identical for both PDFs (50,122 bytes each); layout extraction also identical (112,040 bytes each) |
| P8 min font (PyMuPDF, final print PDF) | **10.125 pt** (≥ SOP §1.1 floor 9.75 pt) |
| P8 last baseline, MEASURED | PDF p8 key-150 spans origin **y=1899.11 pt** (spans `150.` / ` ✓` / `Zie de modeltekst in deel H op deze pagina (99 woorden)`); SVG last key line y=2532.14 (×0.75 = 1899.11). The lowest body span on P8 is key 111 at **y=1911.54 pt** (SVG y=2548.72, = flow end 2548); footer rule y=2596 px = **1947 pt** → **35.46 pt clear**. No overflow past the footer rule. See §7 |
| D2 junction scan (char-level, print PDF) | **0 Latin–CJK junctions; 0 U+3000 chars; 0 CJK chars in the PDF text layer**. The SVG U+3000 furniture separators render as spacing; footer segments show clear gaps on all 8 cards. No eaten-space defect |
| Three-way key check (registry vs `.text.md` vs P8 SVG) | registry vs `.text.md`: **0 mismatches** (key, level, type, note, all 150); registry vs P8 SVG: 1 diff — key 150 only, registry-level (see §4) |

## 3. Freeze-diff adjudication (word-level: what Spanish content was added/lost)

- **Added**: 0 strings contain CJK; the 8 added CJK characters are all
  U+3000 (1 per page, furniture separators). All 450 added Latin strings
  are the Dutch explanation layer.
- **Removed**: 439 CJK-containing strings (the Chinese explanation layer)
  and 399 pure-Latin strings. Every pure-Latin removed string was checked
  against the edition SVGs; each falls into one of four legitimate
  classes, none of which is lost Spanish content:
  - *Re-segmented Spanish runs*, present in the edition as
    differently-split runs (e.g. `104 casetas`, `euros cuesta un décimo`,
    `Vigo, desde el 14 nov`, `el jueves 17`, `588.365` for core `588,365`).
  - *Chinese-gloss-only fragments*: numbers that appear in the core only
    inside Chinese glosses (`1807`, `9800`, `28.7`, `12.5`); the Spanish
    article text and the Dutch notes carry the correct equivalents
    (`1.807`, `2.870`, `98 meer`, `125.000`, `2.870 miljoen`).
  - *Dutch re-formatting*: decimal comma / thousands dot (`4,1 %` for
    `4.1%`, `8,6 %` for `8.6%`, `588.365`), date ranges reworded
    (`11 tot 14 december`, `8 en 9 december`, `47 tot 52 dagen`,
    `19 en 20 december`), `voy a + infinitief` for `voy a + infinitivo`,
    `El Gordo wordt getrokken op dinsdag 22 december` for the core's
    Chinese note, `Oxford maakt zijn woord bekend op 1 december` for
    `Oxford 12 月 1 日公布年度词`.
  - *Furniture replaced by the Dutch equivalents*: `LUCERNA SPANISH
    WEEKLY` → Dutch footer, `(Página N)` → `(Pagina N)`,
    `— PÁGINA N —` → `— Pagina N —`, `Para entender la semana` →
    `Wat Spanjaarden lezen, in het Spaans`.
- **Conclusion: no Spanish content was added or lost.** Core Spanish text
  is frozen.

## 4. Keydiff adjudication (137 / 138 / 150) — all legitimate (re-checked)

- **137**: core key `周二是圣诞彩票开奖日。`; edition key `Dinsdag is het
  El Gordo.` Correct Dutch translation of the stem `El martes es El
  Gordo.` Legitimate.
- **138**: core key `周四歌曲亮相。`; edition key `Donderdag klinken de
  liedjes.` Correct Dutch translation of `El jueves suenan las canciones.`
  Legitimate.
- **150** (registry-level only): core registry key `（开放题，范文如下）`,
  edition `(Open vraag; modeltekst hieronder)` — reader-language pointer,
  same class as 137/138. Printed P8 line is `150. ✓ Zie de modeltekst in
  deel H op deze pagina (99 woorden)` in both editions; `p8.py` extracts
  key `✓` for it. Legitimate.

All 150 keys re-verified against their stems by hand, including matching
sets 25–28 (a/b/c/d cross-checked), 34–37, 52–55, 141–144; comparatives
56–59; pretérito perfecto 60–64; gerunds 75–78; V/F 79–82; chart reading
83–88; translations 137–140; dialogue 145–149; word order 133–136 and
43–46; P8 A–H 113–150. All correct.

## 5. Dates / weekdays (all `date -d`, Europe/Amsterdam) and arithmetic

14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun Dec 2026; 21 Mon,
22 Tue, 23 Wed, 25 Fri, 26 Sat, 31 Thu Dec; 6 Wed / 7 Thu Jan 2027;
15 Fri / 20 Wed Jan; 26 Tue / 28 Thu / 30 Sat Jan; 1 Fri Jan 2027;
6 Sat Feb 2027; 3 Thu / 10 Thu / 6 Sun / 1 Tue Dec; 18 Wed Nov, 3 Tue Nov,
25 Sun Oct, 27 Fri Nov, 21 Sat Nov, 14 Sat Nov, 29 Sun Nov, 4 Fri–7 Mon
Dec, 8 Tue / 9 Wed Dec, 11 Fri Dec. All weekdays stated in the edition
match. Day counts: 29 Nov → 23 Dec = **24**; → 15 Jan = **47**; → 20 Jan =
**52**; escrutinio 4–7 Dec = 4 days; Congress 176/350, remainder 174;
14 Dec → 22 Dec = 8 days (`NOG 8 DAGEN`); 8.6 % is more than double 4.1 %
(2×4.1 = 8.2). All correct.

## 6. Facts fresh-checked against 2026-12-08 sources (checked by me)

- **La Navideña**: at **Plaza de España**, 21 Nov 2026–7 Jan 2027, ice
  rink (600 m²) + market (diario.madrid.es, eldiariodemadrid.es,
  capital.es, planinfantil.es, guiadelocio.es). — The corrected note 14
  is right, and the article, stem 14 and key 24 agree with it.
- **Plaza Mayor market**: 27 Nov–31 Dec 2026, **104 casetas** (multiple
  Madrid Christmas-market guides, updated 3 Dec 2026). A different market
  from La Navideña; the article, stems and P7 quote are right.
- **El Gordo**: Tue 22 Dec 2026, 9:00, Teatro Real; 2.870M € (98M more
  than 2025); 205 series; décimo 20 €; Gordo 400.000 €, 2nd 125.000 €,
  3rd 50.000 € (SELAE via navidad.es, 101tvsevilla.es). Matches.
- **Goya 2027**: nominations Tue 15 Dec 11:00, Escolar & Gómez, YouTube;
  232 films; gala Sat 6 Feb 2027, Navarra Arena, 41st edition
  (Academia via dodmagazine.es, mundocine.com, box-office.es). Matches.
- **Forqué**: 32nd, Sat 19 Dec, Palacio Municipal IFEMA, Otxoa & Muñoz;
  fiction nominees «El ser querido», «La bola negra», «Tres adioses»,
  «Yo no moriré de amor»; series «Celeste T2», «El castillo»,
  «Ravalear», «Se tiene que morir mucha gente»; César Benítez Medalla de
  Oro (rubik-audiovisual.com, audiovisual451.com, vanidad.es). Matches.
- **Benidorm Fest 2027**: artists presented 14 Oct (incl. Vicco, Merche,
  Isabel Aaiún, Bombai, Ladilla Rusa, Andrés Koi, Pipiolas), chosen from
  896 songs; songs revealed 17 Dec; semis Tue 26 / Thu 28 Jan 2027,
  final Sat 30 Jan, Palau d'Esports L'Illa (masdecibelios.es, RTVE via
  elfocodiario.com, es.wikipedia.org). Matches.
- **Not re-verified by me this round** (round 3 verified them earlier
  today, 2026-12-08, with sources; I read them and found no
  contradiction, and my own searches corroborate adjacent claims):
  Champions League J6 (Tue 8 / Wed 9 Dec fixtures; Real Madrid 15 pts
  first after J5, Barça 4th on 12); RAE 2nd vote Thu 10 Dec (1st vote
  3 Dec: Fernández-Ordóñez 15, Cebrián 10, third candidate 1, withdrew);
  Copa del Rey round of 32 (15–17 Dec, single leg; all fixtures);
  «Puedes verlo todo» (Spanish cinema release Fri 25 Dec 2026);
  Real Academia Galega Palabra do Ano vote closes Wed 16 Dec 2026;
  El Gordo details (above, now also verified by me); Goya/Forqué/
  Benidorm/Stranger Things 5 (vol. 1 26 Nov, vol. 2 Fri 25 Dec, finale
  Thu 31 Dec); 29-N election (PP 132, PSOE 116, Vox 52; 176 needed;
  escrutinio 4–7 Dec; Cortes Wed 23 Dec 10:00; PSOE gestora 22,
  Armengol); words of the year (Oxford `slopaganda` 1 Dec; Cambridge
  `human` 18 Nov; Collins `mogging` 3 Nov; Dictionary.com `maxxing`
  25 Oct; FundéuRAE 2025 `arancel` 17 Dec); Granada 2031 (Thu 3 Dec,
  Museo Arqueológico Nacional, Mlaker; beat Cáceres, Las Palmas, Oviedo;
  9 cities; shares with Victoria, Gozo; motto `Una llave para Europa`);
  tourism 89.97M / €127.524B Jan–Oct (INE); OCU basket +8.6%, Nov CPI
  4.1%; DANA Valencia Sun 6 Dec >100 l/m²; Espanyol–Celta Mon 14 Dec
  (J16).

## 7. P8 last baseline — MEASURED from PDF span origins (not a flow cursor)

- Key 150 (last numbered answer) spans: origin **y=1899.11 pt** — identical
  to build 4, as claimed. SVG last key line y=2532.14 px (×0.75 = 1899.11).
- Lowest body span on P8 overall: key 111, origin **y=1911.54 pt**
  (SVG y=2548.72 px, = run.py P8-keys flow end 2548).
- Footer rule: SVG y=2596 px = **1947 pt**; footer text baseline y=2624 px
  = 1968 pt.
- Clearance from the lowest body baseline to the footer rule:
  **1947 − 1911.54 = 35.46 pt**. Bottom crop (`qc-p8-footer.png`)
  confirms visually: line 150 sits well above the rule. The three longer
  notes did not move the flow end: total line count unchanged, flow still
  ends y=2548 (bottom 2560, 12 px slack intact).

## 8. Cards — all 8 viewed

P1–P8 all viewed at full resolution. No overflow, overlap, truncation,
text-into-footer, or image/caption defect. P1 BREVES fix confirmed
visually (last line "bajo la lluvia." inside the box, 6px clear of the
quiz rule). P2 `Kerstmarkten` and P5 `Cijfers` box-title overhangs sit in
blank space with no collision (inherited from core, 0 DEFECT). P6 charts
read correctly (176 vs 174 bars; 1/4/24/47–52 day bars). P7 quotes all one
line; word-box and letters-box clean; "LA PRÓXIMA SEMANA" band clear of
the footer (band bottom 2578.89, footer rule 2596). P8 exercises A–H and
answers 1–150 all legible; notes 14 (one line), 45 (two lines), 135 (two
lines), 103 (two lines) and 110 (one line) clean; last line 150 clear of
the footer.

## 9. Copular-error class sweep (beyond the two fixed notes)

The word `voorwerp` is 0× in all build sources, `.text.md`, all 8 SVGs and
both PDF text layers. Every note in the registry containing `onderwerp`
was re-checked individually (4 notes total): 43 (`onderwerp + werkwoord +
tijd`, pronominal passive — correct), 44 (`onderwerp + werkwoord + tijd`,
intransitive `llega` — correct), 45 (fixed), 135 (fixed). No other
sentence-formation note mislabels a copular or intransitive verb. The
defect class is closed in this edition.

## 10. Issues

None. The three round-3 issues are fixed and verified in every layer; no
new defect was found; all gates pass on the shipped artifacts.

## 11. Notes (not defects)

- The round-2 fixes D and E are both correct and complete (see §1).
- P3 `¿Y TÚ?` renders the film titles in Dutch (`Avengers: Doomsday` /
  `Dune: Deel drie`) in the reader-layer question while the Spanish text
  keeps the originals — deliberate, consistent within the question.
  The same Dutch rendering appears in key 32's note
  (`«Avengers: Doomsday»: donderdag 17 december`) — consistent.
- P2 `¿SABÍAS QUE…?` repeats two facts already in the P2 article —
  inherited core design.
- `.text.md` header (week slug, "production source manuscript", build
  source file names, "## Page P1" headings) is the shared
  export_text_fanout.py template, byte-identical in form in every sibling
  and already in all 53 published W51 editions — a systemic template
  observation per the coordinator's adjudication, NOT a defect for this
  single edition. It does not block this verdict.
- Three CJK ideographs (`三色蛾`) appear in the raw `svg/p1-portada.svg`,
  inside the `<title>Lucerna 三色蛾</title>` of the embedded moth-logo
  asset (`assets/lucerna-moth.svg`, "three-colour moth") — logo
  metadata, not rendered reader text; nothing visible on the P1 card.
  That is why checks.py (which scans `<text>` elements only) correctly
  reports CJK-IN-SVG 0. Pre-existing brand asset, not a defect.
  The P7 letters-box fullwidth parens `（ejemplo, escrito por la
  redacción）` are inherited from core and render as ordinary
  parentheses on the card.
- `checks.py` PASS is real: the edition-local script exists and I ran it
  myself (rc=0); the builder's "checks.py PASS" line is supported.
- `style_check.py` was run by me with the correct two arguments (print
  PDF + SVG dir); a bare one-argument call fails with a usage error,
  which is a tool CLI quirk, not an edition issue.

**Verdict: FINAL — 0 issues.**
