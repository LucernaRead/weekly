# Proofread round 3 — independent — 2026-w51-es-it (2026-12-08)

Spanish target, Italian explanations. **Build 5 (correction build)** — corrects
the PUBLISHED build 4 (remote HEAD 941f1021) in three P8 answer notes only;
core untouched. Full SOP §8 proofread from scratch on the shipped build-5
artifacts; the builder's claims were treated as unverified until re-measured
below. No git operations except a read-only `git show` of the published
build-4 text.md for the freeze diff; no commits/pushes, no other
edition/week/core touched, no Discord. All scratch logs in
`hidden_files/w51/scratch-proof-es-it-r3-dec08/`.

## 0. Artifacts verified against disk (SHA-256)

| Artifact | Claimed | On disk |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-it.pdf` (252,348 B, slimmed) | `63a94ae2dbab87797c88b5a3fdc2a4ae1c6e805a34c9eb4d66b1fba2a6fbd690` | match |
| Web PDF `La-Lucerna-VOL8-es-it-web.pdf` (271,513 B, slimmed) | `5575802771b7af22d07677c91c16a7c41de3c253c638f88bb615911880c12246` | match |
| Text `2026-w51-es-it.text.md` (53,341 B) | `e08d096c333e762de99c234ce1f3a80d4ba7bb88e0e5bb398b14478bd042b05f` | match |
| `ABSTRACT.txt` | `7aba9695c1d1a38ec2a30b6e914ba79293ebddfe3b1d13a621a03d044687b77c` | match |

Edition SVGs re-hashed against KIT §10: p1 `158f8ea8…`, p2 `77e020aa…`,
p3 `ce8fd571…`, p4 `9a96a057…`, p5 `43179bef…`, p6 `297e7333…`,
p7 `d9373fcd…`, p8 `d442a556…` — all 8 match. p1–p7 are byte-identical to
build 4: the same seven hashes were verified in the round-2 independent
report on the published build 4, and the build-4 p8 was `8cbe271f…` — only
p8 changed, as claimed.

Correction to my brief (not to the edition): the brief stated ABSTRACT.txt
as "422 B". On disk it is **228 B** (single Italian line, no ASCII double
quotes), unchanged from build 4, and its SHA-256 matches KIT §10 exactly.
The 422 B figure in the brief was wrong; the file is correct.

## 1. Tools actually run (no `checks.py` exists)

There is **no file named `checks.py` in `tools/`** (verified: `ls
tools/checks.py` → No such file or directory). No "checks.py PASS" line is
claimed or repeated here. Every gate below was run by me with
`tools/venv/bin/python`:

| Tool / check | Result |
|---|---|
| `run.py` in a scratch copy (`scratch-proof-es-it-r3-dec08/run-copy`, OUT repointed) | **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38; by type Completare frasi 47, Scelta multipla 52, Abbinare parole 16, Formare frasi 7, Trasformare frasi 6, Vero o falso 4, Cloze (scelta) 13, Traduci 4, Scrivi 1; MODELO **99 words**; flow ends identical to build 4 (P8-ex 1024/1252, P8-keys cursor 2564/2560); repro SVGs **8/8 identical** to shipped |
| `freeze.py baseline` (core-es) | **8/8 byte-identical**; core SVGs unchanged by the run |
| `freeze.py diff` core vs edition | Added CJK **13, all U+3000** full-width spaces; added Latin **447**; no Spanish target string added/removed (see §2) |
| `p8.py extract` | **150/150 noted** |
| `p8.py compare` core vs edition | **CLEAN**, missing=[], extra=0, keydiff=[137, 138] |
| `occlusion_audit.py` (selftest OK, all 6 classes fired; audit run separately) | **0 flags** (core 0, NEW 0) |
| `spill_sweep.py` | **0 SPILL**, 78 OBSERVE (P1 BREVES box height 432 intact) |
| `boxtitle_check.py` | **0 DEFECT, 2 OBSERVE** (same inherited pair as build 4; the core dir itself, passed as second arg, shows its own 2 DEFECT — that is the core's, not this edition's) |
| `style_check.py` (slimmed print PDF + svg/) | rc=0; badges **138, no mismatches**; CJK in visible text **0**; P8 min font **10.12 pt** (≥ 9.75); paper `#fbfaf6` present; out-of-palette fills all also present in the core (P6 chart colours) |
| `pdf_edge_scan.py` (delivered slimmed print PDF, 200 dpi) | **0 TOUCH, 0 NEAR** on all 8 pages |
| `pdftotext` print vs web | **byte-identical, 115,954 bytes each** (`-layout`; default extraction also identical, 50,459 bytes) |
| `three_way_check.py` (builder's script, re-run against the **build-5** registry) | (a) registry vs core **147/150**, diffs only 137/138/150; (b) printed keys **150/150**, registry vs printed **150/150**; (c) key-in-article **150 checked, 0 missing** |
| "D2 eaten-space junction scan" | No tool by that name exists in `tools/`. The eaten-space concern lives inside `p8.py` (line 232: a U+3000 eaten by svglib's `rstrip()` at a line break) — that tool was re-run above: extract 150/150, compare CLEAN. The junction language in `tools/adjudicate_ru.py` is a Russian-edition helper, not applicable here. Equivalent coverage: p8.py + occlusion audit (0 flags) + edge scan (0 TOUCH/NEAR), all re-run and green. |
| `gates.py` / `keycheck_ed.py` | **Not run — not applicable**: both are hard-coded to W47 (gates.py takes a W47 edition dir; keycheck_ed.py reads `2026-w47-en-<lang>/registry.json`). No W51 equivalent exists in tools/. |

## 2. Freeze diff vs build 4 — word-level adjudication

Build-4 `2026-w51-es-it.text.md` recovered read-only from the published
commit (`git show 941f1021:…`, SHA `5cac03c8…`, 53,334 B — matches KIT §10)
and diffed against the shipped build-5 text. The diff is **exactly three
lines, nothing else**:

- text.md:1111 — note 14: `La Navideña di Plaza Mayor dura fino al 7 gennaio` → `La Navideña di Plaza de España dura fino al 7 gennaio`
- text.md:1173 — note 45: `(Soggetto + verbo + oggetto + tempo)` → `(Soggetto + verbo + predicativo + tempo)`
- text.md:1353 — note 135: `(Soggetto + verbo + oggetto)` → `(Tempo + verbo + soggetto)`

No Spanish content was added or lost: no article sentence, stem, key, box
or exercise line differs. Byte delta +7 = +4/+4/−1, exactly the three note
changes. Freeze diff core-vs-edition totals (CJK 13, Latin 447) are
identical to build 4's, as claimed. p1–p7 SVGs byte-identical to build 4
(§0); only the p8 SVG changed.

## 3. The three corrected notes — verified in source, SVG, PDF text and card

1. **Note 14 — wrong square, FIXED.** Source content12.py:264, P8 SVG
   (y=1791.6), print-PDF text and the rendered card crop all read
   `14. 7 — La Navideña di Plaza de España dura fino al 7 gennaio`, one
   line, clean. Fresh web check this session (2026-12-08, independent of
   the builder's/core's citations): diario.madrid.es, eldiariodemadrid.es,
   capital.es, geocalia.com, planinfantil.es, guiadelocio.es all agree —
   **La Navideña 2026–27 is at Plaza de España, 21 Nov 2026 – 7 Jan 2027,
   with a 600 m² natural ice rink**. Correct.
2. **Note 135 — wrong grammar analysis, FIXED.** Source content8.py:65,
   P8 SVG (y=2055.9), PDF text and card crop all read
   `135. El sábado es la gala de los Forqué. — Tempo + verbo + soggetto`,
   one line, clean. `es` is copular; a copular sentence never has a direct
   object (EducaMadrid: "En una oración copulativa, con los verbos ser,
   estar y parecer, nunca hay complemento directo"); "el sábado" is a time
   adverbial, "la gala" the subject. The label follows the sentence's own
   word order. Correct.
3. **Note 45 — wrong grammar analysis, FIXED.** Source content34.py:106,
   P8 SVG (y=1550.8/1566.4, two lines), PDF text and card crop all read
   `45. Granada será Capital Europea de la Cultura en 2031. — Soggetto +
   verbo + predicativo + tempo`, two lines, clean, no overlap. `será` is
   the copula; "Capital…" is the predicative complement, "en 2031" time;
   no direct object exists. Correct in substance (see observation O9 on
   the wording choice).

Old strings (`La Navideña di Plaza Mayor dura`, `Soggetto + verbo +
oggetto`) are absent from all sources, all SVGs, the shipped text.md and
both PDF text layers. The one remaining `Plaza Mayor dura` line
(text.md:937, P7 golden sentence "Il mercatino di Plaza Mayor dura dal 27
novembre al 31 dicembre. (Página 2)") is the **correct** Plaza Mayor market
fact — fresh-checked: the Plaza Mayor market runs 27 Nov–31 Dec 2026 with
104 casetas (lamaletainquieta.com, viajeroscuriosones.es, eldecano.es,
tourtime.es, roxmadrid.com). A different market, correctly left untouched.

## 4. Whole-edition sweep for the same error class

- `grep -w "oggetto"` over all edition sources, all SVGs, the text.md and
  the PDF text: **0 matches** — no standalone direct-object label remains
  anywhere. Bare `grep "oggetto"` hits are only the substring inside
  "soggetto" (notes 43/44/135).
- All 7 Formare frasi notes re-checked individually: 43 "Soggetto + verbo
  + tempo" (passive `se anuncian`, correct), 44 "Soggetto + verbo + tempo"
  (correct), 45 fixed (above), 133 "Il tempo prima, il verbo dopo"
  (correct), 134 "Il tempo prima" (correct), 135 fixed (above), 136 "La
  parola interrogativa prima" (correct). **No other copular-error in the
  class.**
- All remaining "Plaza Mayor" mentions (text.md:191, 205, 215, 285, 313,
  319, 935, 937, 1125) refer to the market (27 Nov–31 Dec, 104 casetas)
  or to the quiz distractor — all correct.

## 5. Full-text read (`.text.md`, 1384 lines, P1–P8 + Answers)

Build 5 changes only the three notes, so this read re-verified the whole
text with the fixes in place; nothing else moved since round 2.

- **Numbering**: exercises 1–150 continuous, no gap or duplicate
  (programmatic check).
- **Answers re-verified against stems/articles**: all 150 keys correct.
  Matching sets re-mapped letter by letter (P2 25–28, P3 34–37, P4 52–55,
  P6 141–144) — every letter maps to the right definition. MCQs,
  fill-ins, comparatives/superlatives, pretérito perfecto, gerunds,
  vero/falso (82 correctly Falso), P8 cloze A/B sections — all match
  their articles.
- **Italian explanations**: correct Italian throughout — glosses, bridges,
  instructions, box/band subtitles, footer, P8 header and answer notes.
  No residual Chinese (0 CJK chars in `.text.md`, 0 in SVG visible text).
- **Golden sentences**: 8/8 Spanish verbatim vs P1–P6 articles, each with
  a correct Italian gloss + (Página N) with the right page number.
- **Model text**: 99 words by independent count (matches run.py and the
  "99 parole" label); the H section prints it in full on P8.
- **TO-FILL**: 19 occurrences, verbatim and unfilled — P1 RAE 1; P3 Goya +
  Forqué 2; P4 J16 + Champions 2 + Copa-table footer 1; P6 result box 10
  + pensions 1. Count matches KIT §6.
- **Dates/weekdays** re-checked with `date -d` (Europe/Rome): 14–22 Dec
  2026 Mon–Tue; 3 Dec Thu, 6 Dec Sun, 10 Dec Thu, 21 Dec Mon, 23 Dec Wed,
  31 Dec Thu; 25 Dec Fri, 26 Nov Thu, 27 Nov Fri, 29 Nov Sun, 21 Nov Sat,
  14 Nov Sat; 15/20 Jan 2027 Fri/Wed, 19 Jan Tue, 26/28/30 Jan 2027
  Tue/Thu/Sat, 6 Feb 2027 Sat, 1 Jan 2027 Fri, 1 Dec Tue, 18 Nov Wed,
  3 Nov Tue, 25 Oct Sun. All match the edition.
- **Arithmetic**: 2,772 M + 98 M = 2,870 M; 350 − 176 = 174; 29 Nov → 23
  Dec = 24 days; 29 Nov → 15–20 Jan = 47–52 days; 176 = absolute majority
  of 350; 8,6 % is more than double 4,1 %. All consistent across articles,
  boxes, exercises and notes.
- **P2 calendar facts fresh-checked** (closing the round-2 §8 caveat):
  Santa Llúcia 27 Nov–23 Dec 2026, since 1786, oldest in Catalonia
  (official site firadesantallucia.cat); Feria del Belén Sevilla 7 Nov–
  22 Dec 2026; Santo Tomás Bilbao Monday 21 Dec 2026, one day; Vigo
  lights from 14 Nov; Madrid lights from 21 Nov. All match the edition.

## 6. Keydiff 137/138 — legitimate, not a fan-out error

- **137**: stem `El martes es El Gordo.` → key `Martedì è il giorno
  dell'estrazione di El Gordo.` Correct, natural Italian; the A2 Traduci
  items are designed to have Italian keys (KIT §4). Legitimate.
- **138**: stem `El jueves suenan las canciones.` → key `Giovedì si
  ascoltano le canzoni.` Correct Italian (si-passive, plural agreement).
  Legitimate.
- 150 prints as `✓ Vedi il testo modello nella sezione H (99 parole)` in
  both core and edition (no key in either) — hence keydiff is [137, 138]
  only. Registry keydiff [137, 138, 150] explained the same way.

## 7. P8 last baseline — MEASURED (not flow cursor)

PyMuPDF spans on the shipped slimmed print-PDF page 8: last **answer**
span origin **1913.5 pt** (`38. 15 — Le candidature ai Goya si
annunciano il 15 dicembre`) = SVG y **2551.3**. Footer hline confirmed in
the SVG (`<line … y1="2596" …>`) and in the PDF (drawing at 1947.0 pt).
Gap **44.7 px**. The flow cursor 2564 (4 px past the 2560 bottom) prints
nothing — the last printed baseline is inside. Identical to build 4.
(The 1968.0 pt span is the footer text itself, SVG y 2624.)

## 8. Cards viewed

All 8 cards viewed end to end: p1-portada, p2-vida, p3-cultura,
p4-deporte, p5-juventud, p6-afondo, p7-lengua, p8-ejercicios. No overflow,
overlap, clipped text, struck-through line, or footer intrusion seen on
any page. Targeted crops of the three corrected P8 notes (from the shipped
card, made by me): note 14 one line, note 45 two lines, note 135 one line
— all read correctly, no overlap, no clip. P7 LA PRÓXIMA SEMANA box ends
clear of the footer; P1 BREVES box contains `bajo la lluvia.`; P1 word
note is a single line clear of the row-B hline; P7 quote-6 gloss is a
single line with no overlap.

## 9. Observations (accepted, no change — none is an issue)

- **O1** (round 1, agreed): P1 "Cinque chiavi" gloss drops the `: il
  risultato arriva nel VOL.9` clause; the same information stands in the
  band text directly above.
- **O2** (round 1, agreed): boxtitle 2 OBSERVE, both inherited from the
  core and visually benign — P2 `I mercatini di Natale` +204 px (core
  +112) and P5 `In cifre` +53.7 px (core +17.7); both overhang into empty
  column space, no overlap or clip (seen on the cards).
- **O3** (round 1, agreed): P1 citas box and P5 `BENIDORM O SERIES` box
  carry no Italian gloss — confirmed: the core has none for either.
- **O4** (round 1, agreed): registry keydiff [137, 138, 150] explained
  in §3/§6 above; p8 compare CLEAN.
- **O5** (round 1, agreed): P7 letter's full-width parens `（ejemplo,
  escrito por la redacción）` are core Spanish target content, kept
  verbatim.
- **O6** (round 2, agreed): P1 top strip — the Italian strip ends at
  x≈1387.8 and the date string starts at x=1393.5, a **~6 px gap**. Tight
  but no touch and no overlap (occlusion 0 flags); legible on the card.
- **O7** (round 2): the note-135/45 "oggetto" labels — **now fixed by
  build 5** (§3). Closed.
- **O8** (round 2, agreed): answer 149 glosses `la administración` as `la
  lotteria` (`A che ora chiude la lotteria?`) — loose (the lottery
  office, not the lottery itself) but understandable in context.
- **O9** (new, mine — terminology nuance, not an issue): note 45 calls
  the copular complement "predicativo". Strictly, in a copular sentence
  the complement is the *atributo* (predicato nominale); "complemento
  predicativo" is the term for the predicative complement of a *verbal*
  predicate. The wording is the coordinator's settled suggestion, the
  substance is correct (no direct object exists in a copular sentence),
  and the label does its pedagogical job — distinguishing the complement
  from an "oggetto". No change.
- **O10** (adjudicated by the coordinator, already settled — not a
  defect): the `.text.md` export header (week slug, "production source
  manuscript", build source file names, "## Page P1" headings) is the
  shared `export_text_fanout.py` template, byte-identical in every sibling
  and already in all 53 published W51 editions. Systemic template
  observation only; it does not block this edition's verdict.

**Verdict: FINAL — 0 issues.**
