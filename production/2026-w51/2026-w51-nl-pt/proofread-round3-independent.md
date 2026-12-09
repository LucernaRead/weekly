# Proofread — round 3 (independent) — W51 nl-pt, VOL.8

- Agent: independent proofreader (R3), 2026-12-09 ~03:00–03:30 UTC
- Scope: full independent re-verification from scratch of the FIX2 build
  (Marquês → Marques one-word fix + web PDF slim). SHAs first, then build
  re-run in a scratch copy, all gates re-run with the shared tools, own D2,
  three-way and P8-measure scripts, full read of text.md, all 8 cards viewed,
  P7 attributions re-verified, the fixed name re-checked against live sources.
  Kinsoku sweep: NOT applicable (pt reader, no Japanese text).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-pt-r3-dec08/`
  (sha.txt, run-r3.log, freeze-baseline-r3.log, freeze-diff-r3.json/.log,
  freeze-diff-strict-r3.log, freeze-r2-vs-r3.txt, p8-extract/compare-r3,
  occlusion-r3 (+ selftest), boxtitle-r3 (+ core), spill-r3 (+ core),
  style-r3.log, edge-r3.log, d2_r3.py/.log, dump_reg_r3.py, dump_one_r3.py,
  registry-ed/core-r3.json, threeway_r3.py/.log, p8_measure_r3.py/.log,
  print.txt / print-layout.txt / web.txt / web-layout.txt,
  p4-darts-crop-r3.png, view-p*.png)
- Render lock: never claimed, never ran render.py. `run.py` was re-run only
  inside my scratch copy of the edition dir. The edition dir itself was not
  modified except for this report.

## 1. SHA verification (all four match exactly)

| File | Bytes | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-nl-pt.text.md` | 56,869 | `90906ab3abe4dd2052c701b30cb88c3afd0eb9610fd68b94b5cce9052128f0a5` | yes |
| `Lucerna-VOL8.pdf` (print) | 20,279,831 | `cc8b5d1dd0a5ffa7fe05057068a12957ac6fbac048c1f3cb465370d352cbe096` | yes |
| `Lucerna-VOL8.web.pdf` (slimmed) | 439,820 | `73a3d820265a924e1770022d0b7a447c6f1e0bd597142736287a56da3cb9610a` | yes |
| `ABSTRACT.txt` | 582 | `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841` | yes |

## 2. THE FIX2 FIX — verified from scratch

- `content34.py:126` reads `José Marques` (1×); `Marquês` 0× in every
  edition build source (`*.py`), 0× in `text.md`, 0× in all 8 edition SVGs.
- `José Marques` exactly 1× in each of: `text.md:479`, `content34.py:126`,
  P4 SVG (`p4-sport.svg`, line `tegen José Marques (vrijdag 18`), print PDF
  text layer, web PDF text layer. `Marquês` 0× in both PDF text layers.
- Core-nl untouched: `core-nl/content34.py` still reads `Marquês` 1×
  (and `José Marques` 0×) — the fix is in-map in this edition only.
- Name re-checked independently against live sources (search, this round):
  Sporting Life, dartsnews, eventmasters, Wikipedia 2027 PDC World
  Championship draw table, freetips, Sportradar all list
  "Michael van Gerwen v José Marques" (no circumflex), Friday 18 December
  evening session — exactly as the edition prints it. The fix is correct.
- No reflow, verified three ways: (a) my freeze-diff JSON vs R2's
  freeze-diff JSON differs in exactly ONE string on P4
  (`tegen José Marquês (vrijdag 18` → `tegen José Marques (vrijdag 18`);
  every other page's added/removed string multisets are identical to R2's;
  (b) `run.py` flow ends identical to R2 (P4-feature 1511, P4-ex 2435,
  P8-keys 2551/2560, P8 photo ends 1253.8); (c) my re-run reproduces all 8
  shipped SVGs byte-identically (see §3).
- P4 card visually confirmed from my own crop (`p4-darts-crop-r3.png` in
  scratch): "tegen José Marques (vrijdag 18 december, avondsessie)."
  renders cleanly, no circumflex.

## 3. Build re-run (scratch copy, `run.py` rc=0)

- TOTAL 150 (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38;
  model essay 98 words — recount confirmed 98, see §8). Zero `!!`.
- Reproduced SVGs byte-identical to shipped edition SVGs, 8/8.
- Cards are the FIX2 render (mtime 2026-12-09 02:50–02:51 UTC, after the
  02:38 SVG re-run); print PDF 02:52, web PDF 02:54 — consistent order.

## 4. Web slim — verified from scratch

- Web PDF 439,820 B (was 1,566,401 B unslimmed per FIX2-LOG; slimmed copy
  kept in fix agent's scratch only). Print PDF 20,279,831 B.
- Image filters counted myself (PyMuPDF xref objects): print PDF 8×
  `/FlateDecode`; web PDF **8× `/DCTDecode`, 0 Flate** — all 8 images swapped.
- `pdftotext` print vs web **byte-identical both ways** — `-layout`
  117,932 B each, no-layout 54,406 B each (1 byte less than R2 in each mode,
  exactly the ê→e). Both PDFs 8 pages. Text layer present in web PDF.

## 5. Gates re-run (shared tools, repo venv)

- `freeze.py baseline` (core-nl reproduction): **8/8 byte-identical**,
  core SVGs re-hashed unchanged afterwards. rc=0.
- `freeze.py diff` (core-nl vs edition): rc=0. Per page +/− strings
  47/73, 54/76, 38/59, **41/67**, 50/76, 46/69, 60/148, 193/793.
  P4 is +41/−67 vs R2's +40/−66: exactly the one-word fix.
  Added CJK total **9, all U+3000** (2/1/1/1/1/1/1/1 per page).
  Added Latin strings 461 (R2: 460 — same +1 for the fixed string).
- `freeze.py diff --strict-cjk`: rc=1, failing ONLY on those 9 added
  U+3000 separators. Judgement: these are the SAME 9 adjudicated
  separators R2 recorded — my R2-vs-R3 JSON comparison shows the added-CJK
  multiset per page is unchanged (2/1/1/1/1/1/1/1, all U+3000) and the only
  string-multiset delta anywhere is the P4 Marques line. The flag was not
  used by the builder or R2 either. Not a new defect.
- `p8.py extract`: noted set **150/150**. `p8.py compare`: **CLEAN**,
  missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]. rc=0.
- `occlusion_audit.py` (real run, selftest OK, all 6 planted classes
  fired): **0 flags**. rc=0.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** — P4 title
  `SPEELRONDE 16: NOG ONBEKEND` +40.5 px. Re-ran on core-nl: the same
  item is a DEFECT +40.5 px in core itself. Inherited, confirmed.
- `spill_sweep.py`: **1 SPILL, 73 OBSERVE** — the SPILL is P2
  `lijnnummers IC, ICD en S.` +7.77 px below the WIST JE DAT? box.
  Re-ran on core-nl: identical 1 SPILL, same text, same +7.77 px,
  same coordinates. Inherited, confirmed. (rc=1 is the tool's
  SPILL-found exit code, expected.)
- `style_check.py` (print PDF + svg dir): rc=0; P8 min font 10.12 pt;
  CJK in visible text 0; badges 144, no mismatches. The "fills outside
  palette" list matches core-nl's own style_check output (chart/photo
  colours, not a regression — same list FIX2 recorded).
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** (min distances
  ≥35.3 pt).
- CJK inventory of edition SVGs (own scan): visible CJK is only U+3000
  separators (118 occurrences) plus the 3 moth-title ideographs 三色蛾 on P1
  (non-rendered `<title>`, byte-identical to core). No other CJK anywhere.
- Q105: `content7.py:37` reads `wij + zullen: zullen horen` (ASCII `:`);
  fullwidth colon `：` count **0** in all 7 build sources and in text.md.
- Stale strings absent from print text
  (`Uma forma de memorizar`, `NEERLANDÊS A SÉRIO, TODA A SEMANA`,
  `Os grandes acontecimentos da semana`, `O gráfico (dados de treino)`,
  `A semana em números` all 0×); new strings present (`Lembrar`,
  `Os grandes eventos`, `Gráfico (treino)`, `Palavra da semana` all 1×).
- Model essay recount: **98 words** (within the 80–100 requirement).

## 6. D2 junctions — own independent method (PyMuPDF span bboxes on the print PDF)

Gap = PT span x0 − Dutch span x1 in PDF points (1em = 0.75 × font size).
The P1 top line is letter-spaced, so it is measured via its per-word spans
(Dutch last word NEDERLANDS ends 769.2 pt, PT NEERLANDÊS starts 783.3 pt).

| Junction | Gap (PDF pt) | 1em | Result |
|---|---|---|---|
| P1 top line (letter-spaced) | 14.10 | 12.75 | ok |
| P1 agenda subtitle | 12.77 | 14.25 | ok |
| P1 stats box title | 16.20 | 17.25 | ok |
| P1 kicker | 12.24 | 12.75 | ok |
| P1 byline | 10.85 | 12.75 | ok |
| P2 mnemonic box title | 16.16 | 17.25 | ok |
| P6 chart title | 17.82 | 18.00 | ok |
| P7 HET WOORD title | 15.71 | 17.25 | ok |
| P8 keys header | 17.96 | 18.75 | ok |

**9/9 junctions ≈1em, 0 eaten.** Gaps identical to R2's independent
measurement to 0.01 pt. (The pdftotext rendering of the P1 top line shows
letter-spacing artefacts — `SÉRIOWEEK` — an extraction artefact only; the
card shows a clear gap.)

## 7. Three-way — own script (`threeway_r3.py`, fresh registry dumps)

- (a) Registry keydiff vs core: **[137, 138, 150]** only (137/138 are the
  two translated translation keys; 150 is the registry-only writing
  placeholder). PASS. (typediff 150 is just the PT vs core type labels —
  the fan-out translation, same as FIX2 recorded.)
- (b) Printed keys in print PDF answers block: **149/149 in the no-layout
  extraction**. In the `-layout` extraction it reads 148/149 with Q140
  missing — confirmed as a column-interleaving artefact, NOT a defect:
  the no-layout text has the full key at lines 2811–2813
  (`140. De Eerste Kamer kan het Belastingplan alleen aannemen of
  verwerpen, niet wijzigen. — Três verbos: aannemen / verwerpen /
  wijzigen`), while `-layout` splits it across two lines with the
  neighbouring column's text interleaved between the halves.
- (c) Token-aware key-in-article for the 64 sentence-completion keys
  (first token, whole-token, page-aware, corpus = text.md before the
  Answers appendix): **60/64**. Missing are exactly the 4 adjudicated
  core-design exceptions — Q45 `34` (cross-page: `de 34e editie` is a P2
  fact), Q46 `1981` (arithmetic 2000−19), Q59 `scoorde` (grammar form,
  past of `scoren`), Q85 `70` (arithmetic 41+29). **No other key is
  missing from the article prose.**

## 8. P8 measurements (own, SVG + PDF agree; keys region bounded 1328–2560)

- Last key baseline **2551.3** (SVG max y and PDF span origin agree;
  bottom 2560, **8.7 px spare**). Last key: `38. stembus — stembus =
  autocarro do voto`. No key is clipped; the last line sits visibly clear
  of the footer rule on the card.
- The 8 text nodes below y=2560 are the footer itself (`De Lucerna`,
  `SEMANÁRIO NEERLANDÊS VOL.8`, `TEXTO EM NEERLANDÊS`,
  `EXPLICAÇÕES EM PORTUGUÊS`, `Página 8 de 8`, plus 3 U+3000 separators) —
  bounded out of the keys region as instructed, not mistaken for keys.
  The 5 PDF spans below the footer line (y>1947 pt) are the footer text
  itself.
- Min answer font **10.12 pt** (floor 9.75 pt). Key spans counted: 150.

## 9. Full read of text.md + all 150 answers re-checked

- All 150 answers re-verified against their exercise, the article, and
  (where numeric) recomputation. No wrong answer found. Spot list (same
  coverage as R2, re-checked on the FIX2 text): Q7–10 B/B/A/B; Q11–14
  B/B/A/A; Q15–24 keys match P2 (incl. Q22 9,5; Q23 35; Q24 3); Q25–28
  matching b/a/d/c (definitions lettered a–d in order: nummer/tijd/
  werknemers/schema); Q29–33 all B; Q34–38
  lijst/lichtkunstwerken/tijdslot/afscheid/stembus; Q39–42 perfectum
  heeft geschreven/gewerkt/gestaan/hebben meegezongen; Q43–46
  28/19/34/1981 (2000−19=1981 ✓); Q47–51 B/A/B/A/B; Q52–56 word-bank
  words; Q57–60 won/maakte/scoorde/reed; Q61–64 Waar/Niet waar/Waar/Waar;
  Q65–69 B/C/B/B/A; Q70–75 dj's/line-up/streamen/reünie/doneren/overleven;
  Q76–79 gaan + infinitive at end; Q80–82 Waar/Niet waar/Waar;
  Q83–87 chart 41/29/70/12/100 (41+29=70 ✓, 41+29+18+12=100 ✓);
  Q88–92 B/B/B/B/A; Q93–96 minimumleeftijd/identificatieplicht/
  helmplicht/leverancier; Q97–100 sentence formation (word order
  correct); Q101–104 fatbike/lijnnummer/B/C; Q105–108 zullen/zal/zal/C
  (Q105 ASCII colon); Q109–112 geldt/weet/kies je/B; Q113–120
  B/A/A/A/B/B/A/A (P8 chronicle fill-ins, each re-checked against the
  article dates/numbers); Q121–128 all B except Q124 A, Q127 B;
  Q129–132 B/B/C/B; Q133–136 sentence formation (time-before-place order
  correct); Q137–140 translations match the cited articles (Q139
  PT→NL "De kerstvakantie begint op zaterdag 19 december" matches P2
  verbatim; Q140 matches the P6 sentence verbatim); Q141–144 matching
  c/a/d/b; Q145–149 B/A/B/B/B; Q150 open writing task with 98-word model.
- Dutch grammar spot-checks: `scoorde` (weak `scoren`), `reed`
  (`rijden`), `heeft geschreven/gewerkt/gestaan`, `hebben meegezongen`,
  `zullen/zal` agreement, `als`-clause verb-first order, `gaan` +
  infinitive final position — all correct.
- Portuguese layer: European Portuguese throughout (`tu` forms,
  `comboio`, `época`, `Amesterdão`, `Neerlandês`); no Brazilian forms
  spotted; gloss notes match the article terms they gloss.
- Cross-references: P1 `IN DEZE EDITIE` page/level rows match the
  edition; P2 `Let op` points to p.5 Glazen Huis ✓; P3 `(pagina 2)` ✓;
  P4 `(pagina 6)` in P1 article ✓; P6 `(pagina 1)` ✓; P7 VOLGENDE WEEK
  promises (Top 2000 list, Eerste Kamer vote, speelronde 16 results,
  letters, best p.8 texts) match KIT §8 TO-FILL.
- Weekdays re-checked (`date -d`, Europe/Amsterdam): 7 Dec Mon, 11 Dec
  Fri, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu,
  18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 24 Dec Thu, 3 Jan 2027 Sun,
  4 Jan 2027 Mon, 28 Feb 2027 Sun, 4 Dec Fri, 8 Dec Tue, 2 Dec Wed,
  1 Dec Tue — all match the edition's weekday claims. R2's live
  fact-checks (Buma/VVD/Top 2000/Dickens/Serious Request/Intersolve/
  Eredivisie/F1/fatbike/Spotify/Robinson/NS/Kramer) stand; nothing in the
  FIX2 build changed any of them, and the one changed fact (Marques) was
  re-verified live this round (see §2).

## 10. Cards viewed (all 8, FIX2 render)

- **P1 — CLEAN.** Top line clear of date line; headline band, agenda box,
  stats box, `HET WOORD VAN DE WEEK` gloss all inside their boxes;
  Binnenhof photo + caption + credit correct; BLIKSEMQUIZ 7–10 present;
  footer correct. Observation (inherited core design, not a defect): the
  headline-band second line runs two teasers together.
- **P2 — CLEAN** except the inherited SPILL (see §5): the line
  `lijnnummers IC, ICD en S.` sits 7.77 px below its box's bottom edge,
  fully legible, overlapping nothing. Westertoren photo + caption +
  credit correct; four word boxes fit; exercises 11–28 present.
- **P3 — CLEAN.** Gracht photo + caption correct; `TOP 2000 IN CIJFERS`
  box fits; exercises 29–46 present. Observation (inherited core layout):
  the B word-bank wraps so `stembus` sits at the top of the next column.
- **P4 — CLEAN** except the inherited boxtitle OBSERVE (see §5): the
  `SPEELRONDE 16: NOG ONBEKEND` title overhangs its box's right edge by
  40.5 px onto white paper, overlapping nothing. Elftal 1912 photo +
  caption correct; exercises 47–64 present. Darts paragraph reads
  "Michael van Gerwen tegen José Marques (vrijdag 18 december,
  avondsessie)" — confirmed at full resolution in the crop.
- **P5 — CLEAN.** `ZO DOE JE MEE`, `JONGEREN IN CIJFERS`, `EN JIJ?`
  boxes fit; island photo + caption correct; exercises 65–82 present.
- **P6 — CLEAN.** Chart box `DE GRAFIEK　Gráfico (treino)` fits; bars +
  numbers 41/29/18/12 + `OEFENDATA` caption + `Dados de treino` note fit;
  `DE FATBIKE IN DRIE KENMERKEN` box fits; Fietsen photo + caption
  correct; exercises 83–100 present. Observation (inherited core layout):
  the C word-bank wraps, last words at the top of the next column.
- **P7 — CLEAN.** A2 Decemberwoorden, B1 zullen + infinitief, B2
  als-zinnen, PAS OP! (3 errors, all with corrections), HET WOORD box
  fits, BRIEVEN VAN LEZERS (Joris example letter + disclosure + VOL.9
  promise), boeken photo + caption; golden sentences fully visible with
  free space above the VOLGENDE WEEK box; exercises 101–112 present.
- **P8 — CLEAN.** Sections A–H present; H writing task + model essay
  (98 words) + pen photo + caption, photo placed, caption clear of the
  ANTWOORDEN rule; answers block: all 150 keys present, last key
  `38. stembus` clear of the footer; footer `Página 8 de 8` correct.

## 11. P7 attributions — re-verified line by line (verbatim in source page + on P7)

1. «Sybrand Buma haalt de deadline van donderdag 17 december niet.»
   (Pagina 1) ✓ — P1 article, verbatim.
2. «Het kabinet van D66, VVD en CDA heeft geen meerderheid in de Tweede Kamer.»
   (Pagina 1) ✓ — P1 article, verbatim.
3. «Zaterdag 19 december begint de kerstvakantie.» (Pagina 2) ✓ — P2, verbatim.
4. «Zondag 13 december gaat de nieuwe dienstregeling van NS in.»
   (Pagina 2) ✓ — P2, verbatim.
5. «Maandag 14 december is het zover: dan hoor je de hele Top 2000-lijst — alle 2000 liedjes.»
   (Pagina 3) ✓ — P3, verbatim.
6. «Speelronde 17 is volgend weekend, van vrijdag 18 tot zondag 20 december — de laatste volledige ronde vóór de winterstop.»
   (Pagina 4) ✓ — P4, verbatim.
7. «Vrijdag 18 december begint het: 3FM Serious Request.» (Pagina 5) ✓ — P5, verbatim.
8. «De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen.»
   (Pagina 6) ✓ — P6, verbatim.

Verified programmatically: each sentence occurs verbatim in its source
page's SVG and in the P7 SVG. 8/8 verbatim, pages correct.

## 12. ABSTRACT.txt

Portuguese, single line, no ASCII double quotes, SHA unchanged from R2.
All facts check out (Buma deadline 17 Dec / advice ~15 Jan; Top 2000 full
list Mon 14 Dec; round 17 last before winter break; Serious Request from
the Glazen Huis in Arnhem; fatbike min age 14; Senate votes Tue 15 Dec;
150 exercises A2–B2; answers p.8). VOL.8 correct.

## 13. Observations (not issues — no fix required)

1. The `--strict-cjk` flag exits 1 on the same 9 added U+3000 separators
   R2 recorded; the flag was not used by the builder or R2 either, and my
   R2-vs-R3 JSON comparison proves the 9 are byte-identical to R2's
   adjudicated separators (same per-page counts, no other string delta
   anywhere). Adjudicated, not a defect.
2. The `-layout` extraction drops Q140 (column-interleaving artefact);
   the no-layout extraction has all 149 keys. Extraction artefact, not a
   defect.
3. Inherited core-design observations, visible on the cards but not
   defects: P1 headline-band second line runs two teasers together;
   P3/P6 word-bank wraps put the last word(s) at the top of the next
   column. Same in core-nl by construction.
4. Process note: my first registry-dump script used `importlib.reload`
   on bslib4, which reset REG to 0 — caught by the assert, redone as two
   separate processes (dump_one_r3.py), registries 150/150. No edition
   files were involved; scratch only.

## 14. Inherited items (confirmed, non-blocking, core design)

- P2 SPILL +7.77 px (`lijnnummers IC, ICD en S.`) — identical in core-nl.
- P4 boxtitle OBSERVE +40.5 px (`SPEELRONDE 16: NOG ONBEKEND`) — a DEFECT
  in core-nl itself; the edition inherits it unchanged.
- Three-way (c) exceptions Q45/Q46/Q59/Q85 — core design (see §7).
- Keydiff [137, 138] + registry-only Q150 — translation design.
- 5 TO-FILL inherited from core (KIT §8, VOL.9) — not filled, as instructed.
- P1 moth-title ideographs 三色蛾 — non-rendered `<title>`, byte-identical
  to core.
- No stray core files remain in the edition dir (verified: no `nl-nl`,
  `De-Lucerna`, or core proofread files).

## Verdict

**Verdict: FINAL — 0 issues.**
