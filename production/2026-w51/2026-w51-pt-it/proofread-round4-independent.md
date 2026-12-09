# Independent proofread round 4 — 2026-w51-pt-it (Portuguese target × Italian reader, VOL.8)

Proofreader: independent round-4 (not the builder, not the FIX4 agent). Issue week 2026-12-14 – 2026-12-20.
Fan-out of core-pt (round-3 FINAL). Method: SOP §8 fresh full round from scratch —
SHA check, full 1,333-line text read, all 150 answers re-verified, all gates
re-run with the shared tools, all 8 cards viewed. Trigger: FIX4 (FIX4-LOG.md),
which fixed two defects in-map after the round-3 FINAL (core-pt untouched);
this round re-confirms FINAL.

## SHA verification (all four match the coordinator's values)

- text `2026-w51-pt-it.text.md` (51,002 B):
  `5d6bdf8d820eb4774281a98b35d9e587ee889fadd2adde9932e11cd4fbc8897e` ✓
  (Note: the file is named `2026-w51-pt-it.text.md`, not `text.md`; the SHA
  and size match the brief's expected values.)
- print PDF `Lucerna-VOL8.pdf` (9,426,714 B):
  `53794860bb99dab15341f70c3cafd45056515210399150491ca4319b436b1931` ✓
- web PDF `Lucerna-VOL8.web.pdf` (934,254 B):
  `8eeb1ae4309606db9fde22691ba39d03f80c3ea156771592aa2aae2d337a7fd3` ✓
- `ABSTRACT.txt` (332 B):
  `b7cc01931b22880da7c29920037baeef818683f4472ea09fbb7a2d8738bd3dac` ✓ (unchanged)

## FIX4 verification — both defects confirmed fixed at every layer

### Defect 1 — Q98 key singular → plural

- text.md:1229 reads exactly:
  `98. [B2] Completa la frase — internações (internações = degenza in ospedale)` ✓
- Source sync: `content56.py:234` key `"internações"`, note
  `"internações = degenza in ospedale"` ✓ (matches FIX4-LOG).
- Word-bank box untouched (singular citation form retained, deliberate):
  text.md:669 gloss `internação — restare in ospedale per le cure`, line 773
  bridge `Usa le parole del riquadro: internação · linhagem · adesão · reforço` ✓.
- P6 card: Q98 stem `As ___ por covid-19 estão crescendo em dez estados.`
  (plural slot) now matches the plural key; the article itself says
  `as internações … estão crescendo` (text.md:661). The plural key also
  appears verbatim in the article body, so Q98 now passes key-in-article.
- P8 card + P8 SVG: `98. internações — internações = degenza in ospedale` ✓.
- `p8.py compare` vs core-pt: **CLEAN**, missing=[] extra_count=0,
  **keydiff=[98]** — the documented deliberate deviation, accepted
  (same pattern as the pt-fr / pt-zh-tw Q98 fixes). No other keydiff.

### Defect 2 — P4 day-strip dates (both dates re-verified independently)

Fresh web searches by this round (not taken from FIX4-LOG):

- **Benfica–Nacional, Sat 5 Dec 2026, 0–4, Primeira Liga matchday 13.**
  Sources: Wikipedia 2026–27 S.L. Benfica season ("5 December 2026 …
  Nacional 0–4 Benfica"); Sky Sports live commentary 05.12.2026 (FT
  Nacional 0, Benfica 4); OneFootball (published 2026-12-05T17:30:48Z,
  Pavlidis hat-trick, 4-0 at Nacional); SportMetrics ("Kick-off Saturday
  5 December 2026, 15:30 UTC · matchday 13"); PitchLab ("Saturday
  5 December 2026"); LiveScore ("Sat Dec 05 2026"). Calendar:
  `date -d 2026-12-05` = Saturday ✓.
- **Grêmio–Mirassol, Wed 2 Dec 2026, 1–0, Brasileirão round 38.**
  Sources: Sportradar ("Matchday 38 on Wednesday, 2 December 2026 …
  Winner: Gremio 1-0"); OneFootball ("beat Mirassol 1-0 on Wednesday",
  round 38, published 2026-12-03T02:32:12Z); Flashscore ("02.12.2026
  19:30", 1-0); PitchLab ("Grêmio won 1–0 … on Wednesday 2 December").
  Calendar: `date -d 2026-12-02` = Wednesday ✓.

Strip as printed (text.md:437–467, P4 SVG, print PDF p.4, web PDF p.4 —
all four agree):

| Date | Competition | Match |
|---|---|---|
| Sáb 21.11 | Brasileirão | Palmeiras 1 × 1 Flamengo — o título é decidido |
| Qua 02.12 | Brasileirão | Flamengo 0 × 0 Chapecoense — a festa da taça no Maracanã |
| Qua 02.12 | Brasileirão | Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem |
| Sáb 05.12 | Portugal | Braga vence; Porto 2 × 2 Santa Clara |
| Sáb 05.12 | Portugal | Benfica 4 × 0 Nacional |
| Dom 06.12 | Copa do Brasil | Palmeiras 2 × 1 Grêmio — o penta, no Mané Garrincha |
| Dom 24.01 | Supercopa 2027 | Flamengo × Palmeiras — o primeiro título do ano (prévia) |

- Rows in chronological order ✓; the other 5 rows unchanged ✓.
- `Dom 06.12` occurs exactly **1×** in text.md (Copa final only) ✓,
  1× in the P4 SVG ✓, 1× in print PDF text ✓ (web PDF byte-identical).
- Counts in the P4 SVG: `Qua 02.12` ×2, `Sáb 05.12` ×2, `Dom 06.12` ×1 ✓.
- Press-time note agrees ("…os jogos de novembro e de 2 de dezembro já
  tinham acontecido…") ✓. Article body ("jornada do fim de semana de
  5 e 6 de dezembro") agrees with Sat 5 / Sun 6 ✓.

### Q150 — not regressed

- text.md:1333 reads `150. ✓ Testo modello sotto (100 parole)` ✓.
- P8 card + P8 SVG: same line, ✓ a real text element ✓.
- Model text re-counted independently: 101 whitespace tokens minus the
  one standalone "—" token = **100 words** ✓. Model text byte-identical
  to the P8 `Texto modelo:` paragraph.

## Gates re-run (independent, shared tools, scratch `scratch-proof-pt-it-r4-dec08`)

- `freeze.py baseline` (core rebuilt from `core-pt` sources): **8/8** —
  all eight core SVGs byte-identical to the fresh rebuild (core p8
  `aba91276bff825bb…`, 605,203 B — the stale-variant anomaly recorded in
  round 3 is gone; the shipped core p8 is now the KIT-matching one).
  Core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff` (rebuilt core vs edition): added CJK characters **1**
  (one U+3000 furniture separator on P1, same as rounds 2–3); added Latin
  strings **399** — Italian explanation layer / P8 Italian notes / re-wrap
  fragments only. Per-page: p1 +29/−27, p2 +30/−30, p3 +37/−38,
  p4 **+31/−31** (was +29/−29 in round 3 — the delta is exactly the FIX4
  strip change: added `Qua 02.12` ×1 / `Sáb 05.12` ×1, removed
  `Dom 06.12` ×2), p5 +34/−34, p6 +22/−23, p7 +38/−39, p8 +179/−194.
  On the touched pages the only changed strings are the intended ones:
  p6 "internação" hits are only the translated word-bank gloss/bridge
  (singular citation form retained); p8 Q98 pluralised, plus the
  pre-existing Italian Q35 note (unchanged since round 3).
- `p8.py extract`: noted set **150 of 150**. `p8.py compare` vs core-pt:
  **CLEAN** (missing=[], extra_count=0, uncertain=[], keydiff=[98] —
  deliberate, see above).
- `occlusion_audit.py` (real run, selftest OK — all six planted classes
  fired, clean controls silent): edition **0 flags**, core 0 flags,
  NEW vs core 0.
- `boxtitle_check.py`: 20 titles, 226 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 31 boxes, **0 SPILL, 68 OBSERVE** — all 68 are
  below-threshold near-box texts (same 68 as round 3, checked against the
  8 viewed cards, none is a spill).
- Text layer: `pdftotext -layout` print vs web **byte-identical**
  (104,506 bytes); both PDFs 8 pages.
- P8 min answer font (PyMuPDF, re-measured): **10.125 pt** (≥ 9.75 pt
  floor, same as core and round 3).
- P8 true last baseline (SVG text max y, footer excluded): **2547.52 px**
  (answer 79, col 1); footer hline 2596 — **48.5 px clean gap**. P1 true
  last baseline **2517.9 px**; no ink crosses the footer line.
- `gates_core.py`: exactly the **4 known pre-existing FAILs** and nothing
  else — `P1 VOL.8 + week dates`, `footer+page line 8/8`,
  `P1 top-strip gap >= 40px`, `readers corner disclosure`. Verified: all
  four are the core-pt self-check expecting Portuguese-reader furniture
  while this edition is Italian-reader (P1 `14–20 DICEMBRE 2026`,
  footers `Pagina N di 8`); none touches P4, P6, Q98 or any string
  changed by FIX4; the other 14 checks PASS. Not defects.

## Full text read (1,333 lines) — findings

- Answers 1–150 continuous, no gaps or duplicates (verified by regex:
  first 1, last 150, count 150) ✓; every answer re-checked against its
  stem and the article — all correct, including Q56–59 comparatives
  (82>75, 5<6, 4>2, 21<82), Q76/77 both `sairá` (two singular stems),
  Q78 `sairão` (plural stem), Q93 `estão`, Q123 quina, Q125 Multishow
  Wed 9, Q128 Thomas Nast desenhista, Q141–144 match mapping
  (estreia→b, 13º→a, vela→c, penta→d), Q145–149 (all A, each verified).
- Dates/weekdays re-verified with `date -d`: issue week Mon 14 – Sun 20
  Dec 2026; Wed 16 / Thu 17 / Fri 18 / Sun 20 (cinema + 13º); Sun 6 /
  Mon 7 Dec (Fuvest days 1–2); Thu 3 Dec (InfoGripe bulletin); Wed 9 Dec
  (Multishow); Mon 21 Dec (summer starts, 17h50); Fri 25 Dec (Christmas);
  Sat 26 Dec (Encontro de Natal); Fri 1 Jan 2027 (Mega draw, 11h);
  Sun 24 Jan 2027 (Supercopa); Tue 26 / Wed 27 Jan 2027 (Fuvest 1st call
  / Unesp final); Mon 18 Jan 2027 (Enem scores); Sat 21 Nov 2026
  (Brasileirão decider); Sat 12 / Sun 13 Dec (Djavan); Thu 31 Dec
  (Réveillon); Sun 29 Nov / 6 / 13 / 20 Dec (Advent Sundays). All match
  the printed weekdays.
- Chart arithmetic: 50.4% + 49.6% = 100.0%; ten states listed + DF;
  8,193 SRAG deaths figure used consistently.
- P7 quotes: all 8 verified verbatim from this issue's articles with the
  correct source page (P1 ×2, P2, P3, P4, P5, P6, P7).
- Nast caption checked, not just taken from core: the P7 image
  (`assets/natal.jpg`) is the famous full-page "Merry Old Santa Claus"
  (Santa with pipe, doll, sack of toys) — Wikimedia Commons
  File:MerryOldSanta.jpg dates it **1 January 1881**, Harper's Weekly
  (the 1863 Nast Santa is the different "Santa Claus in Camp" cover).
  Caption "di Thomas Nast, 1881" and answer Q128 "(1881)" are correct.
- Italian explanation layer: glosses, instructions, prompts, captions,
  answer notes and furniture all read as correct Italian; Portuguese
  target content is byte-identical to core (freeze diff). Deliberate
  keeps verified: P7 quote glosses and `(Página N)` in Portuguese; P4
  press-time note in Portuguese; Q150 stem in Portuguese; P3 Multishow
  TO-FILL in Portuguese.
- Abstract: `ABSTRACT.txt` — Italian, single line, no ASCII double
  quotes, names VOL.8, the real topics (Dunesday, 13th instalment, Mega
  da Virada, Palmeiras penta, Fuvest, covid), 150 exercises, A2–B2,
  dates 14–20 dicembre 2026. Facts taken only from this issue.
- TO-FILL appears **once** (P3 Prêmio Multishow 2026 winners, ceremony
  9 December, after press time) — carried verbatim from core, not a
  defect. VOL.7 appears once, in the core-inherited readers'-corner
  disclosure sentence. No TODO / FIXME / W50 / VOL.6 / W49.

## 8 cards viewed (overflow / overlap / truncation / orphan / wrong image / footer)

- P1 capa: clean; masthead `A Lucerna`, VOL.8, 14–20 DICEMBRE 2026;
  Washoe Theater photo + Italian caption; quiz ends above the footer.
- P2 vida: clean; money-week strip QUA 16 / SEX 18 / SÁB 19 / DOM 20;
  match-set D header fits on one line.
- P3 cultura: clean; Roberto Carlos photo + Italian caption; TO-FILL
  printed as the core placeholder; Advent Sundays box correct.
- P4 esporte: clean; strip rows in chronological order with the FIX4
  dates (Qua 02.12 Grêmio, Sáb 05.12 Benfica, Dom 06.12 Copa only);
  press-time note; exercises 47–64 all fit; footer clean.
- P5 jovens: clean; library photo + Italian caption; exercises 65–82 fit.
- P6 aprofundamento: clean; chart bars match 50.4/49.6; word-bank
  singular `internação` retained as designed; Q98 plural stem; footer clean.
- P7 língua: clean; three level columns in place, error clinic in the
  right rail, Nast image + 1881 caption, quotes with correct page
  attributions, VOL.9 next-week bar.
- P8 avaliação: clean; F-section header `141–144. Abbina parola e
  definizione` fits on one line; answers 1–150 all present, last line
  `150. ✓ Testo modello sotto (100 parole)`; Q98 plural key visible;
  Copacabana photo + Italian caption; footer clean.

## Observations (non-blocking, recorded — not defects in this edition)

1. Round-3 observation 1 (Q98 singular key) is now **fixed by FIX4** and
   verified above; no longer open.
2. Round-3 observation 2 (P1 gloss box lists `bolão` / `quina`; `quina`
   also appears in P8 Q123) — identical box in core, inherited, not a defect.
3. Round-3 observation 3 (KIT prose says "9 misses" for key-in-article
   but its own class list sums to 10) — KIT prose slip only, not an
   edition defect; the measured count remains 10, all core-inherited
   classes (conjugated verb forms, composed rewrite sentences, writing
   placeholder), zero edition-only misses. Q98 is no longer in that set.
4. `gates_core.py`'s 4 FAILs are the known Italian-reader furniture
   class (see Gates section) — pre-existing by design, not defects.

**Verdict: FINAL — 0 issues.**
