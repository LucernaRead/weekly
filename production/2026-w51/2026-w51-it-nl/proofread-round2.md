# Proofread — round 2 (independent) — 2026-w51-it-nl

Italian-target edition for DUTCH readers. VOL.8, issue 14–20 December 2026.
Fan-out of `core-it` (round-3 independent proofread FINAL, 0 issues).
Proofread 2026-12-07 by an independent proofreader who did NOT build this
edition, on the rendered product: full `2026-w51-it-nl.text.md` (1,373 lines),
all 8 rendered cards (`cards/p1–p8.png`), the shipped SVGs and both PDFs.
All gate tools re-run fresh with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
`run.py` was re-executed only in a scratch copy, never in the edition dir;
no re-render, no edits to the edition, no git operations.

## 0. File integrity (verified first, re-verified last — unchanged)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-nl.pdf` (print) | 332,161 | `1c4c8462756b040ddf1b4b85f86afb9a31a31ebef15926bddcf61312f8e80093` |
| `Lucerna-VOL8-it-nl.web.pdf` (web) | 959,625 | `20bbbb0043f8d4d58afea3ca7062ee26a4587291b4c0941ddcf52f0555862097` |
| `2026-w51-it-nl.text.md` | 49,769 | `cb1d7d55733617efd223d77b725f0406053fe5074cefad612532023efd68b079` |
| `ABSTRACT.txt` | 255 | `d91c45025325bd8cb2b7af0f4eef65c8996d507a69dc239b4544358080b72a07` |

All four match the task's verified SHAs exactly, before and after this round.

## 1. Extra-care items (build history) — all verified

### P8 shortened notes (Fix 1)
All 10 shortened notes re-checked against their keys' meanings; each still
matches and reads correctly in Dutch:
- Q5/8 "In de VS starten de twee films op 18 december" — correct (US, Fri 18 Dec).
- Q9 "De film van Özpetek komt op donderdag 17 december" — correct.
- Q12 "De cadeaus kosten gemiddeld 216 euro per persoon" — correct (€216, Facile.it).
- Q58 "Frosinone–Inter is de mooiste wedstrijd van de dag" — correct (key "più bella").
- Q82 "Anna Safroncik staat bovenaan in het klassement" — correct (1st, 604 pts).
- Q121 "De Dunesday is in de VS op vrijdag 18 december" — correct.
- Q125 "De manovra moet vóór 30–31 december zijn goedgekeurd" — correct.
- Q130 "Marco ziet donderdag 17 december Özpetek" — compressed (drops "de film
  van") but unambiguous in context; key A is right (Marco goes to the cinema
  for Özpetek on Thu 17 Dec). Not an issue.
- Q139 "De staking is vrijdag 18 december, niet de 19e" — correct.
P8 ends cleanly inside the guide on the rendered card (see §4).

### P7 head (Fix 2)
`ERRORI TIPICI　FOUTEN` reads correctly ("typical errors") and fits inside
the cream box on the rendered P7 card, with all four error/correction pairs
and Dutch glosses inside the box. Visually confirmed.

### Q150 (Fix 3)
Renders on the P8 card as `150. ✓ Modeltekst in kader H (87 woorden)` at
SVG y=2500.8 (own `<text>` elements: "150. " + "✓" + "Modeltekst in kader H
(87 woorden)"); PDF span origin 2500.80px agrees. Model text independently
counted at 87 words (whitespace-split, same method as the registry; the
standalone "–" in "«Dune – Parte Tre»" counts as the 13th token).

### D2 re-measurement
Re-ran `d2_scan_v2.py` fresh on the shipped print PDF, and the same scan on
the core print PDF. Results reproduce the builder's logs exactly (content
identical apart from the fitz warning header):
- it-nl: 6,479 space chars examined, **min inter-ink gap across a space:
  1.93pt**. **0 zero-width gaps at spaced junctions** (no SPACE-CHAR gap <1pt).
- 8 different-font gaps <1pt — all "→" arrow glyphs (CJK fallback font
  abutting Newsreader ink), byte-identical to the same 8 in the core scan
  (same pages, gaps, contexts: "A2→B1" ×2, "A2→B2" ×2, "ampione→___",
  "resenze→", "rcoledì→___", "ale / ?→___"). Two are negative bbox overlaps
  (−0.18, −0.03pt) — glyph-bbox overlap, not ink overlap: the arrows render
  cleanly on the cards (P1 "A2→B1", P3/P8 "→" in riordina stems) and the
  true-ink occlusion audit is clean. Inherited from the core, not a fan-out
  defect.
- Marginal different-font gaps 1–2pt: 2 (nl) vs 4 (core); the core's 2 extra
  ("iuntivo→condiz", 1.35/1.36pt) are absent here because the Dutch
  "conjunctief → conditioneel" text renders with a wider gap.
- Same-font gaps <1pt: 28,557 (kerning/quotes, e.g. UnifrakturMaguntia
  "La Lucerna", Newsreader small caps) — adjudicated as kerning, as in core.

## 2. Facts — re-checked against fresh sources (2026-12-07)

Every factual claim re-checked; all confirmed. No international politics
(manovra is Italian domestic politics, allowed; nothing on wars/foreign affairs).

- **Dunesday**: Dune – Parte Tre + Avengers: Doomsday, Italy Wed 16 Dec,
  US Fri 18 Dec, same-day clash nicknamed "Dunesday"; Villeneuve trilogy
  closer, Frank Herbert. Confirmed (Warner Bros. local pages; multiple sources).
- **Özpetek**: "Nella gioia e nel dolore" Thu 17 Dec 2026; plot (Adriana
  Parigi, diva, friends, changed marriage, hidden love) confirmed.
- **Sanremo 2027**: 16–20 Feb 2027 (Tue–Sat), Teatro Ariston, 77th edition,
  Stefano De Martino host + artistic director, 24 Campioni (23 Big + Giovani
  winner), "Sarà Sanremo" Fri 11 Dec 21:30 Rai 1. All six Giovani finalists
  with songs confirmed: Florinda "Senza 'e te", Petit "Sei tu", Santamarea
  "Tutto questo mare dentro", Lens "Che scemo", Nausica e l'Inganno "Ancora",
  Primogenito "Ho già le mie battaglie". Jalisse won 1997 ("Fiumi di parole"),
  30 years to 2027. Rumoured names correctly framed as indiscrezioni.
- **X Factor**: Alex Fontana won Thu 3 Dec 2026, 20th edition, Unipol Forum
  Assago, 7,500+ spectators, team Jake La Furia, inedito "Vivian", Warner
  Music contract, 27, Secondigliano, ten years of music; Mad-Dog 2nd,
  Patrizia Napolano 3rd, Giacomo Calò 4th. All confirmed.
- **Ballando**: 21st edition final Sat 19 Dec, Rai 1, Milly Carlucci; first
  semifinal Sat 5 Dec won by Anna Safroncik + Leonardo Lini, 107 pts
  (47 judges + 60 tesoretto), all three tesoretti, 100-point bonus, 1st in
  the general classifica (604). Favorites Aurora Ramazzotti, Noemi Bocchi
  (Giovanni Pernice), Monica Guerritore confirmed in the running.
- **Serie A MD14** (all 8 results + scorers confirmed): Bologna–Roma 1–0,
  Monza–Como 2–0, Frosinone–Inter 4–4 (Pio Esposito 73'/91', Luis Henrique
  90'), Napoli–Lecce 0–1, Genoa–Torino 2–2, Lazio–Atalanta 2–2 (Kessié rig.,
  Krstović; Floriani Mussolini, Zaccagni), Juventus–Udinese 4–0, Milan–Parma
  1–0. Classifica confirmed: Lazio 36, Roma/Inter/Milan 33, Como 29,
  Frosinone/Juventus 24. MD15 program (all 10 fixtures, days, times)
  confirmed verbatim. Roma's first defeat ends a 13-match unbeaten run;
  Lazio the only unbeaten side; 11 wins + 3 draws = 36 pts — all consistent.
- **Moretti**: "Succederà questa notte" in cinemas Thu 3 Dec, with Jasmine
  Trinca + Louis Garrel; weekend 3–6 Dec: 144,028 presenze / €1,061,425,
  first by admissions; "La notte delle fragole" 142,325 / €1,062,022, first
  by revenue; Cinetel ranks by presenze from 1 Dec. All confirmed to the digit.
- **Caro Natale**: €17.8bn (+8.4%), gifts €9.2bn, €216/person (+6%), 1 in 4
  lower budget, dinners €74/person (+17%), patate +10.4%, carne bovina +5.7%,
  pesce +3.3%, agrumi +2.4%, panettone €5.49–13.99/kg, heating +26%,
  tredicesime €57.4bn net. All confirmed (Facile.it / Consumerismo No Profit;
  Confcommercio for the tredicesime).
- **Deadlines**: IMU saldo Wed 16 Dec 2026; tregua di Natale Dec 17 (bus/metro/
  taxi) / Dec 18 (trains/flights/roads) to Thu 7 Jan 2027, legge 146/1990;
  goods-transport strike Fri 18 Dec, 24h national (USB), overtime block
  Dec 15–19; Duomo market closes 6 Jan. All confirmed.
- **Manovra**: ~€26bn, 157 articles, Council of Ministers 28 Oct 2026,
  ~6,558 amendments (~700 segnalati), votes in committee Thu 3 + Fri 4 Dec,
  resume Wed 9 Dec, relatori/government deadline Thu 10 Dec, close by
  Wed 16 Dec, Aula Fri 18 Dec, final approval by 30–31 Dec else esercizio
  provvisorio; Irpef 33% to €55,000 (art. 9); forfettario €100,000; health
  fund €146.3bn (+€3.4bn vs 2026); DPB to Brussels 15 Oct; deficit 3.4% of
  GDP 2027; Meloni at Atreju (Sat 5 Dec) announced ~€2.5bn energy
  intervention. All confirmed.
- **Antonelli**: 3rd at Abu Dhabi Sun 6 Dec 2026, world champion (title
  clinched earlier at the Mexican GP), Mercedes, 442 pts. Confirmed.
- **Weekdays** re-verified with `date -d` (Europe/Rome): Mon 14, Tue 15,
  Wed 16, Thu 17, Fri 18, Sat 19, Sun 20 Dec 2026; Fri 11 Dec; Thu 3 Dec;
  Sat 5 Dec; Sun 6 Dec; Fri 25 Dec; Wed 6 Jan 2027; Thu 7 Jan 2027;
  Tue 16 – Sat 20 Feb 2027. All agree with the edition.

## 3. Language — all 150 keys checked

- All 150 keys checked against stems, options, match lists, articles and
  the classifica: every key agrees. Arithmetic: 36−33=3, 33+33=66, Lazio 36 >
  Roma 33, Juventus 24 < Como 29, Como 29 = 5th. Conjugations (presente,
  passato prossimo, futuro, congiuntivo, condizionale, periodo ipotetico)
  all correct; riordina keys (Q44–46, Q133–136) reconstruct grammatical
  sentences; Vero o falso Q80 Vero / Q81 Falso / Q82 Falso correct.
- Dutch native layer: glosses, instruction/type labels, band appends,
  section-head appends, exercise bridges, P8 notes — correct Dutch
  throughout, no wrong-language strings. Residual checks on the SVGs:
  "Nota —" 0, "Scegli"/"Completa"/"Abbina le parole"/"Riordina"/"Correggi"
  0, "Schreiben"/"Mehrfachauswahl"/"Hinweis" 0. The 1× "Scrivi" is the
  frozen Q150 stem ("Scrivi 80–100 parole"); the 2× "Vero o falso" are
  frozen P5 exercise stems; the 9× "w51" are random substrings inside
  base64 image data, not text. Italian conjugation meta-notes, "Soggetto +
  verbo …" formula labels and arithmetic notes stay Italian by design, as
  do captions, facts boxes, schedule table, chart text, article paragraphs,
  exercise bodies, keys and model text.
- Italian frozen content: freeze diff reviewed in full (see §5) — no
  article text, key, body, caption or model text changed.

## 4. Layout / geometry — all 8 cards viewed

- P1–P8 visually inspected: no overlaps, no spill, no cut glyphs, no
  widows, no occlusion (including fine lines through text). P4 schedule
  table repeats the day label per row ("SAB 12.12" ×2, "DOM 13.12" ×2) —
  inherited core table layout, matches text.md, not a defect. P5 has a
  large blank area mid-page (short article) — inherited layout, not a defect.
- **P8 last baseline (measured independently, fresh script)**:
  PDF span origin on page 8: max key-line origin **1902.30pt = 2536.40px**
  (key 37, "indiscrezioni — indiscrezioni = onofficiële geruchten over de
  namen"). SVG `<text y>`: **2536.40px**, same line. The two agree exactly.
  Q150 line: 2500.80px (both PDF and SVG). 2536.40px is inside the 2560
  guide and inside the 2552 flow bottom. P8 min font 9.75pt (= core minimum,
  ≥9.75 required); P8 spans 372; key lines 154 (PDF) / 153 (SVG — Q150 is
  split across two `<text>` elements in the SVG); max text bbox-bottom
  2628.51px is the footer (reference only, not the acceptance measure).
- TO-FILL: 8 markers total, all boxed and unfilled — P3:3 (article + "I 23
  BIG (TO-FILL)" head + box body), P4:4 (MD14 Mon games, MD15 results,
  UCL MD6, classifica note), P6:1 (manovra votes 16 Dec). Count verified in
  SVGs per page and in text.md (8). Same as the core. No results invented.

## 5. Gates — all re-run fresh, all pass

- `run.py` (in scratch copy; SVGs reproduced byte-identical to shipped):
  **TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE**.
- `checks.py`: **PASS** — all 9 golden quotes at expected counts (incl.
  "il calendario è stretto" ×2); top strip ×1; footer "ITALIAANS WEEKBLAD"
  ×8; TO-FILL 8; forbidden strings 0 (incl. German-leak strings and
  "2026-w51"/"W51"/"cover"/"TODO"/"VOL.7"/"SOP"/"KIT"); "Pagina N van 8" ×1
  each; CJK non-U+3000 = 0.
- `freeze.py diff` (core vs edition): P1 +27/−13, P2 +37/−28, P3 +36/−27,
  P4 +33/−23, P5 +33/−24, P6 +32/−22, P7 +51/−38, P8 +151/−147. Added CJK
  total 37, all U+3000. Added Latin total 363. **Every added string and
  every removed string reviewed individually**: all added are Dutch
  explanation-layer text (heads, bridges, glosses, instruction labels, P8
  notes, separators, footer/page lines); all removed are the corresponding
  Italian explanation-layer strings. 0 unexplained added, 0 unexplained
  removed. The P8 lines whose notes stay Italian (Q40–46, Q60–64, Q76–79,
  Q85–86, Q101–103, Q111, Q134, Q136) are the documented exceptions
  (conjugation meta-notes, "Soggetto + verbo" formulas, arithmetic).
- `p8.py extract`: **150/150** noted. `p8.py compare` vs core: **CLEAN**,
  missing=[] extra_count=0 **keydiff=[]**.
- `occlusion_audit.py`: **0 flags** (edition), 0 flags (core), **0 NEW** vs
  core; selftest OK.
- `spill_sweep.py`: **0 SPILL**, 74 OBSERVE — all ABOVE/BELOW/SIDE
  neighbours, benign.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE, 0 marginal** (24 titles,
  211 body lines).
- `verify_fanout.py`: **VERIFY OK, 0 problems** (250 PAIRS; 695 frozen
  literals / 1244 total, 1:1).
- `pdftotext`: print vs web **byte-identical** in plain mode (47,480 B) and
  `-layout` mode (101,523 B). Web PDF has a real text layer.
- Print PDF 332,161 B, well under the 1 MB target.

## 6. Reader-facing hygiene

- No week numbers, language codes, "cover", internal labels or
  language·country kickers on any page (checks.py forbidden 0; SVG greps 0
  for "2026-w51"/"W51"/"cover"). Pairing badge ("Italiaanse tekst　Uitleg in
  het Nederlands") visible in the footer on all 8 pages; explanations fully
  in Dutch. Excerpt is Italian, shared across natives (per KIT; the
  `issues/2026-w51/` frontmatter does not exist yet, so the excerpt/title
  strings themselves are insert-time and could not be checked against an
  artifact in this round — see Notes). Abstract (Dutch, 255 B) is practice
  framing ("150 oefeningen bij de thema's van deze week met antwoorden"),
  never news framing, no ASCII double quotes. Title contains no masthead
  name (pattern confirmed from W50: "VOL.7 · <Target> text · <Reader>
  explanations").
- TO-FILL markers appear in reader-facing text — this is the declared
  pending-fill mechanism inherited from core-it FINAL, not a defect.

## 7. Notes (not issues)

1. KIT §7 states the p8 compare keydiff as `[150]` ("expected"); both the
   builder's own `p8-compare.json` and my fresh re-run show **keydiff=[]** —
   the actual result is cleaner than the KIT text claims. KIT wording is
   stale; the edition is unaffected.
2. Excerpt/title frontmatter: no `issues/2026-w51/` directory exists yet, so
   the excerpt (Italian, shared across natives) and title (no masthead name)
   could not be verified against a written artifact in this round. The
   pattern is established (W50 issues inspected) and the KIT states it; the
   insert step should be checked when it happens. Not an edition defect.
3. Q130's shortened P8 note ("Marco ziet donderdag 17 december Özpetek")
   is compressed but unambiguous in context; meaning preserved.

## 8. Issues found

None.

**Verdict: FINAL — 0 issues.**
