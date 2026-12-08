# Proofread — round 2 (independent) — 2026-w51-it-en

Date: 2026-12-07. Independent round, fresh eyes on the rendered product.
Scope: all 8 cards + both PDFs + `.text.md` + ABSTRACT.txt, checked against
the FINAL core-it (round-3) and against fresh web sources — not against the
builder's own notes. Work done from a scratch copy in
`hidden_files/w51/scratch-proof-it-en-r2-dec07/`; no edition file was modified
except this report. No commit, no push, no git touch. All tool runs used
`tools/venv/bin/python`.

## 0. Claimed SHAs — verified on disk first, all four match exactly

| file | bytes | SHA-256 | match |
|---|---|---|---|
| print `Lucerna-VOL8-it-en.pdf` | 333,217 | `28cf7a1747aa02d714a082058cad46c1ce48e2f385523ada639027ea6c489ff8` | yes |
| web `Lucerna-VOL8-it-en.web.pdf` | 960,678 | `7240cac2bfc734d384348e66aaf1fcd7920b056fa66c13558a92b62f4d930b83` | yes |
| text `2026-w51-it-en.text.md` | 46,203 | `3accd6e3126f9b8d219c631c48b782599f27a2854041feac289de44817856e84` | yes |
| `ABSTRACT.txt` | 264 | `a43552ce08900d3d22fb9ddbd54871e91d47c55fd3835e87bae61197efa9c905` | yes |

Re-checked at the end of the round: all four SHAs still match (nothing changed
under me). Core SVGs also re-hashed after all runs: all 8 unchanged
(5f8ad3d4… / e6fb108e… / e4178de7… / ff3de14b… / 8afb3841… / 6118ad27… /
60dad645… / f0c5cb90…).

## 1. HEADLINE — print-PDF slimming: CLEAN, correct product, not over-compressed

The print PDF was slimmed 10,979,253 B → 333,217 B (JPEG passthrough +
A4×150 q80). Verdict: **the slimmed PDF is a correct product**.

- **8 pages, right size**: `pdfinfo` — 8 pages, 1462.5 × 2025 pts, PDF 1.7,
  same as the web PDF.
- **All 7 images present**: `pdfimages -list` on the slimmed PDF shows one
  image on each of pages 1, 2, 3, 4, 5, 7, 8 — the same pages as the web PDF
  and the core print PDF. None missing, none blank.
- **Placement math is per spec**: every embedded image is 61 ppi in PDF
  points, i.e. 61 / 0.407 ≈ 150 ppi at A4 (page is 1462.5 pt = 20.3 in wide;
  A4 is 8.27 in). Sizes 165×218 to 554×312 px, 5.0–16.5 KB each, all JPEG
  DCTDecode. This is the A4×150 q80 rule from the 2026-12-02 instruction,
  not an aggressive extra squeeze.
- **Rendered all 8 pages at 150 dpi and inspected every image at 100%**,
  slim vs web-PDF render side by side (same edition geometry; the core
  render was rejected as reference because core/edition geometry differs on
  P2/P3/P4/P5/P8 — e.g. the P8 letter image sits at a different y in the
  core, which first produced a bogus MAD of 122.63). Slim-vs-web mean
  absolute difference per image: P1 0.73, P2 4.56, P3 3.78, P4 3.98,
  P5 3.38, P7 1.35, P8 2.68 (0–255 scale). Visual result: no blockiness, no
  JPEG 8×8 blocking, no washed-out photos, no missing images. P2 (Vienna
  watercolour, the softest at 2.45× magnification) is indistinguishable
  from the web render at A4 scale; P1 dunes, P3 Mina 1960, P4 stadium,
  P5 singer, P7 Manzoni, P8 Vermeer are all clean at 100%.
- **Text layer complete and byte-identical to the web PDF**: `pdftotext`
  plain 46,815 B each, `pdftotext -layout` 103,928 B each, `cmp` identical
  for both. No text lost in slimming.
- **Edge scan on the delivered slimmed PDF**: `pdf_edge_scan.py` — 8 pages,
  0 TOUCH, 0 NEAR (min ink distance to any edge ≥ 48.6 pt).

Observation (not an issue): the builder's "slimmed from 10,979,253 B" is
5,443 B above the core print PDF on disk (10,973,810 B). The edition's own
pre-slim build carries a different text layer than the core's, so the
figure is plausibly the edition's own pre-slim size; it is not verifiable
from disk artifacts and changes nothing about the delivered file.

## 2. Builder's two fixes — both verified independently

### Fix 1 — P8 "Writing" key check (W50 bug)
- `content8.py:134` now reads `if e_["type"] == "Writing":` (core `:134`
  reads `"Scrittura"`); the edition's Q150 exercise type is `"Writing"`.
- `p8.py extract` edition 150/150, core 150/150; `p8.py compare` **CLEAN,
  keydiff=[]**, missing=[] extra_count=0.
- Printed key Q150 = `✓` in BOTH core and edition (`p8-core.json` /
  `p8-ed.json`); the rendered P8 line reads
  `150. ✓ Model text in box H (87 words)`. The W50 bug is fixed here.

### Fix 2 — prefix-collision scoping of five note replacements
- All five strings verified intact in the edition, in their article/key
  positions: `Sanremo 2027 si tiene dal 16 al 20 febbraio.`
  (content34.py:104, the Make-sentences key), `Alex Fontana ha vinto
  X Factor giovedì 3 dicembre.` (content56.py:104, Vero-o-falso body),
  `Il suo inedito è «Vivian»:` (content56.py:17, article),
  `La manovra è la legge di bilancio:` (content56.py, article),
  `Ogni misura deve avere la sua copertura:` (content56.py, article).
- Systematic target-text check (stronger than the FIX-LOG's claim):
  all 44 core `f.para` article paragraphs appear verbatim in the edition
  SVG text; freeze-diff adjudication — 0 of the 270 genuinely-removed
  strings is a substring of any core article paragraph, and 0 removed
  strings are longer than 80 chars (all are short explanation-layer
  strings: notes, instructions, type labels, furniture). `e.ex` calls:
  138 in both, same order, **0 question-stem mismatches**; the single
  registry-key mismatch is Q150's parenthetical
  `(open task, model text below)` vs core `(tema aperto, testo modello
  sotto)` — explanation layer, printed as `✓` in both.
- The only other content-file diffs are the English layer (band headers,
  bridges, instructions, notes, type names) and the `OUT` path. `run.py`
  identical; `bslib4.py` 6 diff lines, `svglib.py` 2 (paths/names only).

## 3. P8 last key baseline — 2543.94, inside 2560

Measured from SVG `<text y>` (not line-bbox bottom): the last body baseline
on P8 is **y = 2543.94** (`150. ✓ Model text in box H (87 words)`),
52.06 px above the footer hline (y = 2596). Footer text itself is y = 2624.
Claimed 2543.94 confirmed exactly. Visually confirmed on the P8 card: the
Q150 line sits clear of the footer.

## 4. D2 — U+3000 junctions re-measured independently: 118, min 15.10 px, 0 zero-width

My own script (`scratch-proof-it-en-r2-dec07/d2_measure.py`, ink boxes via
`tools/boxtitle_check.ink_bbox` with the edition's own svglib fonts):
118 junctions measured, **min gap 15.10 px, 0 zero/negative, 0 < 4 px,
0 < 10 px**. All 118 U+3000 are standalone `<text>` runs between two same-
baseline texts. Note: the builder claimed min 16.93 px; my minimum is the
footer junction `ITALIAN WEEKLY ‖ VOL.8` at 15.10 px on all 8 pages, and
the smallest non-footer junction is 16.80 px (P4 y=168,
`A: la 14ª giornata ‖ Serie A: matchday …`), close to their figure — the
difference is footer inclusion/method, and every gap is wide and clean
either way. Not a defect.

## 5. p8 compare — CLEAN, keydiff=[]

See §2 Fix 1. `p8.py extract` 150/150 both; `compare` CLEAN. Q150 key `✓`.

## 6. ABSTRACT.txt — English, single line, practice framing, no ASCII quotes

264 B, 1 line + trailing newline, 0 ASCII double quotes, English:
"La Lucerna Italian weekly VOL.8: the Dunesday at the cinema, the
expensive Christmas, the Sanremo 2027 cast, Serie A, Alex Fontana wins
X Factor and the budget bill — 8 pages, A2–B2 level, 150 exercises with
answers. 150 exercises based on this week's topics." Practice framing
("150 exercises…", level, topics) present; week dates in the title line
of the .text.md (14–20 dicembre 2026) match the issue.

## 7. TO-FILL — 8 markers, 5 items, all boxed and unfilled

`checks.py` TO-FILL = 8; SVG locations: P3 ×3 (article sentence + `I 23 BIG
(TO-FILL)` heading + box text), P4 ×4 (MD14 Monday results, MD15 results,
Champions MD6 results, table footnote), P6 ×1 (16 December votes).
Five items: (a) the 23 Big list + Giovani winner, (b) MD14 Monday results,
(c) MD15 results, (d) Champions MD6 results, (e) 16 December manovra votes.
All are explicit "will be inserted before printing" placeholders, none
filled with invented data; visually confirmed unfilled on cards P3/P4/P6.

## 8. Full SOP §8 sweep (all re-run fresh, in the scratch copy)

- `run.py`: **TOTAL 150** (A2 46 / B1 71 / B2 33; by page 10/18/18/18/18/18/
  12/38; model words 87), **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**
  (full-log grep, 0 hits). Scratch SVGs hash-identical to shipped SVGs
  (all 8), so the rebuild reproduces the shipped product.
- `checks.py`: **PASS** (8 phrases with exact counts, footer ×8, TO-FILL 8,
  forbidden `2026-w51`/`W51`/`TODO` 0, standalone `cover` 0, Page N of 8 ×8).
- `freeze.py baseline` (core rebuild): **8/8**, core SVGs unchanged.
- `freeze.py diff` (core vs edition): adjudicated — added CJK chars 44,
  all U+3000 (footer separators from the longer English footer);
  added Latin strings 388 = the English explanation layer; removed strings
  adjudicated per §2 (no article text lost).
- `p8.py`: extract 150/150, compare CLEAN, keydiff=[] (§2, §5).
- `occlusion_audit.py`: **0 flags**, selftest OK (all 6 planted classes fired).
- `boxtitle_check.py`: 24 titles, 210 body lines, **0 DEFECT, 0 OBSERVE**.
- `spill_sweep.py`: 29 boxes, 73 candidates, **0 SPILL** (73 OBSERVE).
- `pdf_edge_scan.py` on the slimmed print PDF: 0 TOUCH, 0 NEAR (§1).
- `pdftotext` print vs web: plain + layout **byte-identical** (§1).
- Three-way key check (registry dumps in scratch):
  registry vs core — level/page identical 150/150, keys identical except
  Q150 parenthetical; registry vs printed P8 keys — **0 mismatches**
  (Q150 → `✓` rule); printed edition vs printed core — **0 diffs**.
- Key-in-article: all 150 keys read in the full text read-through below;
  the three scrambled matching exercises (P2 25–28, P4 52–55, P7 141–144)
  list definitions in shuffled order by design and the P8 keys give the
  correct pairings in every case (e.g. 25. tredicesima = extra month's pay,
  27. baita = little wooden house; 52. capolista = top of the table,
  53. imbattuta = never lost; 141. Dunesday = day of Dune and Avengers,
  144. Avvento = four Sundays before Christmas). Verified, not defects.
- Facts re-checked against fresh sources (2026-12-07 searches):
  Dunesday Italy Wed 16 / US Fri 18 Dec, "Dunesday", Barbenheimer 2023,
  Villeneuve/Frank Herbert (culturera, showblitz, wonderchannel);
  Sanremo — Sarà Sanremo Fri 11 Dec 21:30 Rai 1, De Martino + Mariasole
  Pollio, six finalists with exact song titles, 23 Big + Giovani winner
  = 24, Festival 16–20 Feb 2027, 77ª edizione, Ariston (eolo,
  allmusicitalia, atomheartmagazine); X Factor — Alex Fontana, 27,
  Secondigliano, Jake La Furia, «Vivian», Warner, final Thu 3 Dec
  Unipol Forum, 7,500+, 2nd Mad-Dog, 3rd Patrizia Napolano, 4th Giacomo
  Calò (ecampania, sisal, metrotoday); Serie A MD14 — all 8 results,
  Kessié penalty 20' + Krstović 27' / Floriani Mussolini 35' + Zaccagni
  46', Frosinone–Inter 4–4 (Pio Esposito brace, Luis Henrique), Roma's
  13-match unbeaten run ended, Lazio only unbeaten, table
  36/33/33/33/29/24/24, Monday games Venezia–Sassuolo 18:30 /
  Fiorentina–Cagliari 20:45, MD15 fixtures (tuttoatalanta,
  italiansoccerseriea, ilmionapoli); Moretti — 144,028 presenze /
  €1,061,425, Ficarra e Picone 142,325 / €1,062,022, Cinetel ranks by
  presenze since 1 Dec, out 3 Dec, Trinca + Garrel (ANSA via
  corrierealpi, cinecittanews, cineguru); Antonelli — 3rd Abu Dhabi
  Sun 6 Dec, Verstappen won, Piastri 2nd, champion already secured,
  youngest champion, first Italian since Ascari 1953 (auto361,
  motorimagazine, dailyvoa); Ballando — final Sat 19 Dec, first
  semifinal Sat 5 Dec, Safroncik + Lini 107 episode points + 100-point
  bonus + all three tesoretti, top overall (tallkz, mistermovie);
  manovra — approved 28 Oct, ~€26bn, 157 articles, deficit 3.4% 2027,
  Irpef 33% to €55,000 (art. 9, 2027 only), forfettario €100,000 pending
  EU approval, health fund €146.3bn (+€3.4bn), ~6,558 amendments / ~700
  segnalati, Aula 18 Dec, tredicesima detassata not in the manovra
  (confcommercio, onoratiepartners, ripartelitalia); Atreju — Meloni
  €2.5bn energy intervention, Sat 5 Dec (ANSA via corrierealpi,
  ilpoliticoweb); Caro Natale — €17.8bn +8.4%, gifts €9.2bn, avg €216
  +6%, 1 in 4 lower budget, cenoni €74 +17%, heating +26%
  (borsaitaliana/Radiocor, ore12italia); tregua — 17 Dec local /
  18 Dec rail-air-road → 7 Jan 2027 inclusive, legge 146/1990, CGSSE,
  freight strike Fri 18 Dec 24h (pixidia, citynext, avvisoscioperi).
  All match the edition.
- Dates verified with `date -d` (Europe/Rome): 1 Dec Tue, 3 Dec Thu,
  4 Dec Fri, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 8 Dec Tue, 9 Dec Wed,
  10 Dec Thu, 11 Dec Fri, 12 Dec Sat, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue,
  16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 25 Dec Fri,
  7 Jan 2027 Thu, 16 Feb 2027 Tue, 20 Feb 2027 Sat — all match the text.
  (Jalisse won Sanremo 1997, thirty years before 2027, also confirmed.)
- Full text read-through (`.text.md`, all 1,327 lines, all 150 exercises +
  all 150 answers): Italian spelling/accents/agreement checked; every
  answer re-derived from its question/article — 150/150 correct,
  including arithmetic (85. 36−33=3; 86. 33+33=66), grammar
  (subjunctive cambi/voti/trovi/decida, porti/vinca/sia;
  conditional cambierebbero/leggeremmo/avessi; comparatives più/meno/
  più bella/meglio; passato prossimo è uscito/ha cambiato/hanno vinto/
  è stato, sono arrivati/abbiamo guardato; futuro andremo/vedremo/
  vincerà/canterà/durerà/ci saranno), and cross-references (P7 ERRORI
  TIPICI = P8 section E 137–140, word for word). Model text: 87
  whitespace tokens (86 excluding the lone en-dash in «Dune – Parte
  Tre»), inside the 80–100 range; core and edition agree on 87.
- English layer: `Nota` (Italian) 0 hits in the text, `Note` (English) 11;
  grammar terms translated (subjunctive ×13, conditional ×5) while Italian
  terms are kept where the design keeps them (congiuntivo, condizionale);
  Vero-o-falso bodies stay Italian by design with English instruction.
- 8 cards visually inspected at full resolution: no overflow, overlap,
  cut-off, footer intrusion, or missing image on any page; P8 answers
  block complete and legible to the last line.
- No international politics: text-layer scan for Ukraine/Russia/Gaza/
  Israel/Palestine/war/geopolitics/NATO/Putin/Zelensky/Trump/Biden = 0
  (the only `nato` substring hits are inside `confezionato` and
  `campionato`). Meloni/Atreju is Italian domestic politics (allowed).
  No week codes / TODO / standalone "cover" on any reader-facing page
  (checks.py PASS).
- `WEEKLY-KIT.md` present; `FIX-LOG.md` records both fixes accurately.

## 9. Observations (not issues, no fix needed in this edition)

1. The `.text.md` export header ("Edition `2026-w51-it-en` — … Exported
   from the production source manuscript (build-dir sources)…") is the
   standard W51 fan-out template — byte-identical in form in it-de,
   en-ja and de-en. Systemic template matter, out of scope for this
   edition's verdict.
2. Builder's pre-slim size (10,979,253 B) vs core print PDF on disk
   (10,973,810 B): 5,443 B apart, plausibly the edition's own pre-slim
   build; unverifiable from disk, immaterial (§1).
3. D2 minimum gap 15.10 px (footer) vs claimed 16.93 px; smallest
   non-footer 16.80 px (§4). Substance holds; not a defect.
4. Model-text "87 words" counts the lone en-dash as a token (86 words
   without it); either way inside 80–100 and consistent with the core (§8).

## Issues found

None.

**Verdict: FINAL — 0 issues.**
