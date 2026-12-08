# Proofread — round 2 (INDEPENDENT) — W51 es-ja (Spanish target, Japanese reader)

Edition `2026-w51-es-ja`, build 6. Proofreader: independent (did not build
this edition). Read: the full exported text `2026-w51-es-ja.text.md`
(1,383 lines) end to end; `proofread-round1.md` and
`proofread-fix6-dec08.md` (neither taken on trust — every claim below was
re-verified from the shipped artifacts); `FIX-LOG.md` fix4; `WEEKLY-KIT.md`.
All gates re-run fresh by this round (see §2). All 8 rendered cards viewed
in full. Fresh fact-checks against 2026-12-08 web sources.

## Result: NOT FINAL — 1 issue

One factual error, core-inherited, found by the coordinator's scope
addition and verified in full by this round: the P5 «Stranger Things»
item presents season 5 as arriving in December **2026**. It aired in
**2025**. It touches the P5 article, the fact box, the shb/etvous lines,
and the keys/stems of Q68/Q69/Q76/Q78/Q81/Q120 (full evidence in §6).
Everything else in the edition is clean, including all three fix4 notes,
the Q140 junction, and the Q150 key decision.

## 1. SHAs / sizes — all verified, all match

Measured on disk with `sha256sum` (not copied from any sibling):

| artifact | bytes | sha256 | verdict |
|---|---|---|---|
| print PDF `La-Lucerna-VOL8-es-ja.pdf` | 560,127 | `93b7a1b26f948ac2b6f11c3699a4ba03533fa6d7ab0923cb5a0a0badb1bde274` | MATCH |
| web PDF `La-Lucerna-VOL8-es-ja-web.pdf` | 744,328 | `a761bf0e02df6d18074eed9efe3c9948f477bb93ba51bf1e552c2453e6bc7598` | MATCH |
| text `2026-w51-es-ja.text.md` | 55,636 | `2f4d24c2ef2aab42dc6d16a457efe20626127e311f089ec13d8d85aec682fc26` | MATCH |
| `ABSTRACT.txt` | 281 | `c2e55f3a580ee27f42b7d260a2cb4b90ba4ec651b8b2369f46da59c45bb33b80` | MATCH |

SVG hashes vs KIT §5 — all 8 match:

- p1 `c7257d51…0775db`, p2 `d0c441e4…a5bf27`, p3 `635359f8…60ff28`,
  p4 `5684e83c…ddaf38`, p5 `fa243ab2…90b92b`, p6 `dcf2de9a…533475`,
  p7 `4c8b79fb…649b7ba9`, p8 `9ed4d603…481bdb` — MATCH.
- Only the p8 SVG changed vs build 5: build-5 hash file
  (`edition-svg-build5.sha256`) vs build-6 hash file differ in exactly one
  line — p8 `ecdcf61c…` → `9ed4d603…`; p1–p7 byte-identical.

## 2. Gates — all re-run fresh by this round

Scratch: `hidden_files/w51/scratch-proof-es-ja-r2-dec08/`
(`run-r2.log`, `dump_reg-r2.log`, `three_way_check-r2.log`,
`freeze-r2.log`, `freeze-diff-r2.json`, `p8-extract-r2.log`,
`p8-compare-r2.json`, `occlusion-r2.log`, `boxtitle-r2.log`,
`spill-r2.log`, `style-r2.log`, `edge-r2.log`, `d2-r2.json/log`,
`p8-baseline-r2.log`, `ink_gap*.py`, `d2-r2*.png` crops).
`run.py` was run on a scratch copy of the sources (not in the edition
dir); the re-generated SVGs are byte-identical to the shipped ones
(all 8 hashes match §1), so the shipped SVGs are a true build-6 output.

| check | tool / method | result |
|---|---|---|
| run.py | `tools/venv/bin/python run.py` (scratch copy) | rc=0; TOTAL 150; A2 48 / B1 74 / B2 28; pages 10/18/18/18/18/18/12/38; MODELO 99 words; 0 overflow lines; ALL DONE |
| registry | own copy of `dump_reg.py` (repointed to my scratch) | rc=0; 150 entries |
| three-way keys | own copy of `three_way_check.py` | rc=0; (a) 147/150, diff=[137, 138, 150] (adjudicated, §5); (b) printed keys 150/150, registry vs printed 150/150, missing=[]; (c) key-in-article 150, missing=[] |
| freeze baseline | `tools/freeze.py baseline` | rc=0; 8/8 core SVGs byte-identical; core integrity intact |
| freeze diff | `tools/freeze.py diff` | rc=0; TOTAL added CJK 3532 / Latin 93 — identical to build 5/6 claims; word-level adjudication below |
| p8 extract | `tools/p8.py extract` (edition + core) | rc=0; noted set 150/150 both |
| p8 compare | `tools/p8.py compare` | rc=0; CLEAN, missing=[], extra_count=0, keydiff=[137, 138] |
| occlusion | `tools/occlusion_audit.py` (selftest + `--core`) | selftest OK (6/6 planted classes); audit 0 flags; core 0; NEW vs core 0 |
| boxtitle | `tools/boxtitle_check.py` | rc=0; 34 titles, 447 body lines, 0 DEFECT, 2 OBSERVE (P2 +134.0px, core +112.0px; P5 +17.7px, core +17.7px — both inherited, both verified on cards to land in empty next-column space) |
| spill | `tools/spill_sweep.py` | rc=0; 30 boxes, 104 candidates, 0 SPILL, 104 OBSERVE |
| style | `tools/style_check.py` (print PDF + svg/) | rc=0; 8 pages; min fonts P1 11.62 / P2 12.75 / P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt; badges 138 (A2 42 / B1 71 / B2 25), no mismatches, badge non-ASCII hits none |
| edge scan | `tools/pdf_edge_scan.py` | rc=0; 8 pages, 0 TOUCH, 0 NEAR |
| D2 junctions | copy of `d2_check.py` (from fix scratch) | rc=0; PASS; 74 junctions, min ink gap 0.486 pt; four sub-1.0pt junctions adjudicated by true-ink measurement below (§3) |
| P8 baseline | copy of `p8_baseline6.py` | rc=0; measured from PDF span origins (§4) |
| print==web | `pdftotext` plain + `-layout` on both PDFs | byte-identical, both comparisons |
| checks.py | `ls` | NO edition-local checks.py exists for es-ja (confirmed). No checks.py PASS is claimed. Equivalent coverage: three_way_check + p8 compare + freeze diff + run.py registry above; there is no family keycheck tool that applies to this edition. |

### Freeze-diff word-level adjudication

`freeze-diff-r2.json`: per-page `removed_strings` vs `added_strings`
compared by hand. **No Spanish content was lost.** Every removed Latin
string reappears as an added Latin string with the same words,
re-segmented by Japanese insertions shifting line breaks (e.g. removed
`compartir un décimo ` → added `compartir un décimo, `; removed
`· el alumbrado` → added `· el alumbrado, `; removed P8
`140. Sin la mayoría absoluta, hay que pactar. — hay que = ` → added
`140. … hay que =  `, the fix3 double space). The only genuinely
replaced Latin strings are the three already adjudicated: the masthead
`LUCERNA SPANISH WEEKLY` ×8 (replaced by `スペイン語週刊`, verified
present in the P1 SVG, 1 hit); `belén` ×1 on P2 (was embedded in the
core's Chinese reader-letter prompt; katakana `ベレン` in Japanese,
verified 1 hit in the P2 SVG); and the P8 note attributions (core
Chinese notes citing article titles, replaced by Japanese notes). The
93 added Latin strings are re-wrapped Spanish fragments, P8 answer-key
line prefixes, and the Q140 run — no new Spanish content added.

## 3. D2 — the four sub-1.0pt junctions, adjudicated by true ink gaps

D2 re-run fresh: PASS, 74 junctions, min bbox gap 0.486 pt; the same
four sub-1.0pt junctions as build 5 (all p8 `=`→CJK):

| junction | bbox gap (D2) | true ink gap on rendered card |
|---|---|---|
| `investidura = 就任投票`, SVG y=2073.2 | 0.77 pt | **5 px = 3.75 pt** (`=` ink ends x=1177, `就` ink starts x=1183) |
| `cesta de Navidad = クリスマス`, SVG y=2174.6 | 0.49 pt | **9 px = 6.75 pt** (`=` ink ends x=1814, `ク` ink starts x=1824) |
| `semifinal = 準決勝`, SVG y=2494.4 | 0.62 pt | **6 px = 4.5 pt** (`=` ink ends x=711, `準` ink starts x=718) |
| `favorito = 優勝候補`, SVG y=2524.0 | 0.63 pt | **4 px = 3.0 pt** (`=` ink ends x=686, `優` ink starts x=691) |

Method (independent of the builder's): the `=` glyph and the following
CJK glyph were located from the PDF rawdict bboxes (search window only);
the gap was then measured on the shipped rendered card
`cards/p8-ejercicios.png` (1950×2700, 1 px = 1 SVG unit = 0.75 pt) by
reading the actual ink columns at threshold <200 (catches the light
anti-aliased `=` bars), with each junction confirmed on an ASCII pixel
map and on a 4× zoom crop (`d2-r2j-*.png`, `d2-r2view-*.png`,
`d2-r2-q139-line.png` in my scratch). All four show a clear visible
gap in the crops.

The `=`-bbox artifact is **proven, not assumed**: for the Navidad
junction the PDF `=` bbox is x 1813.6–1820.9 px while the card ink is
x 1810–1814 px — the bbox is both shifted and wider than the ink, so
the 0.486 pt bbox reading understates a true 6.75 pt gap by more than
6 pt. The same pattern holds at the other three junctions. No source
change is needed for any of them.

**Q140 junction** (fix3): the `=` no longer forms a same-line spaced
junction at all — after fix3 the CJK run reflowed to the next line, so
Q140 does not appear in the D2 junction list. Verified on the rendered
card at full resolution (`d2-r2view-q140.png`): `140. Sin la mayoría
absoluta, hay que pactar. — hay que =  なければ` / `ならない` — the
double space after `=` is intact (content8.py:76 and text.md:1363 both
carry `hay que =  なければならない`), `なければ` ends line 1,
`ならない` wraps cleanly to line 2, no junction, no overlap. The
fix3 change is intact.

The 9 unmatched SVG junctions are the same as build 5 (8× footer
masthead `刊→V` at y=2624, 1× p8 header `✓ = モデル文` at y=1302 —
U+3000 separator lines not matched as spaced junctions by the PDF-line
alignment; not defects).

## 4. P8 last baseline — measured from PDF span origins

Re-measured fresh on the shipped print PDF with `p8_baseline_r2.py`
(copy of the fix agent's script, paths unchanged):

- Entry-150 note span (` ✓モデル文は`): origin (baseline) **1910.85 pt**
  (SVG y=2547.80 units; SVG→PDF cross-check 1910.85 vs 1910.85 pt).
- Span bbox yMin 1899.20 / yMax 1913.75 pt; deepest content ink bottom
  **1918.17 pt** (span `最終回`).
- Clearances: last baseline → footer rule (1947 pt) **36.15 pt**;
  last baseline → footer text (1968 pt) **57.15 pt**; deepest ink →
  footer rule **28.83 pt**.
- Identical to build 5 (the three note fixes changed no layout line).
  The P8 keys end well above the footer rule; verified visually on the
  full P8 card.

## 5. The three fix4 notes — verified correct

All three verified in sources, registry, text export, P8 SVG text runs,
and on the rendered P8 card at full resolution
(`p8-r2-note14/45/135.png` in my scratch):

- **Note 14** — text.md:1111, content12.py:264:
  `14. 7 — スペイン広場のナビデーニャは1月7日まで` ✓. Fresh-checked
  against 2026-12-08 web sources (not the builder's or core's
  citations): La Navideña 2026–27 is at Plaza de España, 21 Nov–
  7 Jan, with an ice rink (diario.madrid.es, "Pistas de hielo en
  Madrid Navidad 2026"; topesdegama.com). The 7 January end date is
  unanimous across sources. The three correct Plaza Mayor mentions
  (content12.py:188,282, content7.py:121 — 27 Nov–31 Dec, 104 casetas)
  are untouched. `マヨール広場のナビデーニャ` occurs 0 times in
  sources, registry, text export, and P8 SVG (grep rc=1).
- **Note 45** — text.md:1173, content34.py:106:
  `45. Granada será Capital Europea de la Cultura en 2031. (主語 + 動詞 + 補語 + 時間)` ✓.
  `será` is copular; `Capital Europea de la Cultura` is the
  predicative complement （補語）, not a direct object. Wraps cleanly
  over two lines on the card, as other long notes do.
- **Note 135** — text.md:1353, content8.py:65:
  `135. El sábado es la gala de los Forqué. (時間 + 動詞 + 主語)` ✓.
  `el sábado` is a time adverbial, `es` the copular verb, `la gala de
  los Forqué` the subject; no direct object exists.
- **Copular-error class sweep**: `目的語` occurs **0** times in
  `content*.py`, the text export, and the P8 SVG. All other
  sentence-formation notes were re-checked for the same error class:
  43/44 `(主語 + 動詞 + 時間)` are correct (`se anuncian` / `llega`
  with a time adverbial, no object); 133 `(時間が先、動詞は2番目)`,
  134 `(時間が先)`, 136 `(疑問詞は文頭に)` are all correct. No
  remaining instance of the error class exists.
- **Q150 key decision — holds**: registry key 150 is
  `自由回答 — モデル文はこのページの下にあります`; text.md:1383
  carries it reader-facing (`150. [B1] 作文 — 自由回答 — …`). The
  core key for 150 is the Chinese `（开放题，范文如下）` (three-way
  check (a) diff output) — freezing it would leak Chinese into this
  edition's reader-facing text. No Chinese leakage anywhere in the
  edition: sweep for `圣诞/周二/周四/开放题/范文` over text.md and
  all SVGs returns 0 hits. es-en's frozen Chinese key remains a wart
  there, not a rule to follow.

## 6. ISSUE 1 — «Stranger Things» season 5 presented as arriving in December 2026; it aired in 2025

**Severity: factual error, blocks FINAL.** Core-inherited
(core-es `content56.py`); inherited does not excuse a defect. The fix
(one-year-anniversary reframe, all keys preserved) is for the fix agent
using the pattern being established on es-pt build 10; this round is
verification + verdict only.

**The truth** (fresh-checked against 2026-12-08 web sources, not the
builder's or core's citations): Stranger Things season 5 was released
on Netflix in 2025 — Volume 1 (4 episodes) **Wednesday 26 November
2025**, Volume 2 (3 episodes: «Shock Jock», «Escape from Camazotz»,
«The Bridge») **Thursday 25 December 2025**, finale («The Rightside
Up») **Wednesday 31 December 2025**, also in US cinemas that evening.
Sources: Wikipedia, "Stranger Things season 5" (original release
November 26 – December 31, 2025); ScreenRant episode table (Wed 26
Nov / Thu 25 Dec / Wed 31 Dec 2025). `date -d` confirms: 2025-12-25
Thursday, 2025-12-31 Wednesday — while 2026-12-25 is Friday and
2026-12-31 is Thursday.

**What the edition says** (issue week 14–20 Dec 2026, so every
undated December reference reads as December 2026):

- Article, text.md:603 / content56.py:24: `el viernes 25 de diciembre
  llega a Netflix el volumen 2 de la temporada final de «Stranger
  Things»` — "Friday 25 December" is the **2026** weekday; the true
  Vol 2 date was Thursday 25 December 2025. Same paragraph:
  `El capítulo final, el jueves 31 de diciembre` — "Thursday 31
  December" is the **2026** weekday; the true finale was Wednesday
  31 December 2025. Same paragraph: `El volumen 1 se estrenó el 26
  de noviembre` — true only for 26 November **2025** (Wednesday);
  in the edition's December-2026 frame it reads as a premiere that
  has just happened in November 2026, which never happened.
- Fact box, text.md:613 / content56.py:29: `25 — de diciembre,
  viernes: «Stranger Things», volumen 2` — "Friday" is wrong for the
  true 2025 date (Thursday).
- shb, text.md:623 / content56.py:39: `el viernes 25 llega
  «Stranger Things»`.
- etvous, text.md:631 / content56.py:51: `¿Ves «Stranger Things» el
  25 o esperas al final?` — asks the reader whether they will watch
  on the 25th or wait for the finale, i.e. both events still in the
  future.
- Q68 — text.md:1219 (key B, note `「ストレンジャー・シングス」第2巻は12月25日に配信`); stem text.md:649:
  `El volumen 2 de «Stranger Things» llega el... A. 26 de noviembre ·
  B. 25 de diciembre · C. 31 de diciembre` — the stem's present-tense
  `llega` inherits the article's false December-2026 framing.
- Q69 — text.md:1221 (key C, note `最終回は12月31日木曜日、アメリカの映画館でも上映`); stem text.md:651:
  `El capítulo final es el...` — the note itself states the wrong
  weekday: 31 December 2025 was a **Wednesday** (水曜日), not
  Thursday （木曜日）.
- Q76 — text.md:1235 (key `viendo`); stem text.md:675:
  `El 25 estaremos ___ «Stranger Things». (ver)` — "on the 25th we
  will be watching": future viewing of a release that aired a year ago.
- Q78 — text.md:1239 (key `esperando`); stem text.md:679:
  `Todos están ___ el capítulo final. (esperar)` — "everyone is
  waiting for the finale": the finale aired 31 December 2025.
- Q81 — text.md:1245 (key `Verdadero`, note `第1巻は11月26日に配信され、プラットフォームが一時動かなくなった`); stem text.md:687:
  `El volumen 1 se estrenó el 26 de noviembre. ¿Verdadero o falso?` —
  under the edition's implied 2026 frame this is false (nothing
  premiered 26 November 2026); it is true only for 2025.
- Q120 — text.md:1323 (key B, note `「ストレンジャー・シングス」は12月25日に戻ってくる`); stem text.md:987 /
  content8.py:32: `«Stranger Things» ___ el 25 de diciembre.
  (A. duerme · B. vuelve)` — key `vuelve` ("returns") with a
  "comes back on 25 December" note: future/return framing for a
  2025 release.

The date values in the keys themselves (25 Dec, 31 Dec, 26 Nov) are
the true 2025 dates, so the fix can preserve all keys — only the
framing (present/future tense, the two wrong weekdays, the
"waiting/returning" premises) has to move to a one-year-anniversary
frame, as the coordinator directs.

## 7. Everything else — checked, clean

- **Full text read**: all 1,383 lines read end to end; all 150 keys
  checked against their stems/articles; no other content, language,
  or key error found.
- **Arithmetic re-checked independently**: 2,870M = 70% of 4,100M;
  +98M vs 2025; 400,000 / 125,000 / 50,000 per décimo; 205 series;
  100,000 numbers; 1,807 prizes; 350 seats, absolute majority 176
  (= 350/2 + 1), remainder 174; 29 Nov → 23 Dec = 24 days; 29 Nov →
  15 Jan = 47 days, → 20 Jan = 52 days; escrutinio general 4–7 Dec
  = 4 days; basket +8.6% vs Nov CPI 4.1% (more than double);
  588,365 contracts +9.1% vs 539,210 (588,365/539,210 = 1.0912);
  paro −4,234 to 2,418,399 (≈2.4M); model text counted independently
  at **99 words** (split count); UCL Madrid 15 pts (5 wins), Barça
  12 pts. All correct.
- **Weekdays re-checked with `date -d` (Europe/Madrid)**: Mon 14 /
  Tue 15 / Wed 16 / Thu 17 / Fri 18 / Sat 19 / Sun 20 Dec 2026; Mon
  21 Dec; Tue 22 Dec (El Gordo, 9:00 Teatro Real); Wed 23 Dec
  (Cortes constituted, 10:00); Thu 3 Dec (Granada announcement; RAE
  first vote); Sun 6 Dec (DANA); Thu 10 Dec (RAE second vote);
  Fri 11 Dec (J16 opens); Tue 8 / Wed 9 Dec (Champions MD6);
  Sun 29 Nov 2026 (election); Wed 14 Oct (Benidorm artists);
  Tue 26 / Thu 28 Jan 2027 (semis); Sat 30 Jan 2027 (Benidorm
  final); Sat 6 Feb 2027 (Goya gala); Fri 15 / Wed 20 Jan 2027
  (investiture window); Fri 1 Jan 2027 (retirement age 67). All
  correct — except the two Stranger Things weekdays, which are
  correct for 2026 and wrong for the true 2025 dates (§6).
- **Fresh fact-checks** (2026-12-08 web sources): La Navideña
  (§5); LaLiga J17 fixtures confirmed in full, including
  Sevilla–Racing Sat 19 Dec 14:00, Valencia–Espanyol 16:15,
  Osasuna–Villarreal 18:30, Barça–Real Sociedad 21:00, Rayo–Málaga
  14:00, Celta–Atlético 16:15, Alavés–Elche 18:30, Deportivo–Real
  Madrid 21:00, Athletic–Betis Mon 21 21:00, Getafe–Levante
  unprogrammed (laliga.com, sevillafc.es) — the edition's J17 list
  matches exactly. El Gordo figures, Goya (Tue 15 Dec 11:00, Irene
  Escolar + Ricardo Gómez, 232 features, 41st edition, gala Sat
  6 Feb 2027 Navarra Arena), Forqué (32nd, Sat 19 Dec, IFEMA,
  Gorka Otxoa + Rocío Muñoz), Granada 2031 (Thu 3 Dec, Tanja
  Mlaker, beat Cáceres / Las Palmas / Oviedo), election 29-N,
  tourism, OCU basket, words of the year — all consistent with the
  round-1 fresh checks; no further discrepancy found.
- **Language**: Spanish article text, stems, keys — no errors found.
  All 8 «Frases de la semana» quotes verified verbatim against
  their articles. Japanese explanation layer read in full — no
  errors found (figures, dates/weekdays, glosses, error-clinic
  notes, reader-letter disclosure). Q46 indirect question correctly
  unmarked; Q71 `escuchas` plural agrees with `las`.
- **TO-FILL**: 19 spots, all boxed and carried verbatim (RAE
  director 1; Goya nominations 1; Forqué winners 1; J16 results 2;
  Champions J6 results 2; fixtures note 1; P6 result box 10;
  pensions definitive figure 1). None filled, none dropped.
- **Cards**: all 8 viewed in full — no overflow, overlap,
  truncation, or footer intrusion on any page. Masthead/tagline fit;
  P1 BREVES box intact; P7 frases rows clean; P8 keys end above the
  footer rule.

## 8. Observations (not issues, no fix required)

- **P6 timeline ordering** (carried from round 1): the `DEL 29N A LA
  INVESTIDURA` box lists `15–20 ENE — La investidura` before `ENERO
  — El Rey abre la ronda de consultas`, although the consultations
  precede the vote. The prose order is correct and the `ENERO` item
  carries no day, so this reads as a floating note, not an error.
  Left as-is.
- **`.text.md` export header** (coordinator-adjudicated, systemic):
  the week slug, "production source manuscript", build source file
  names, and `## Page P1` headings are the shared
  `export_text_fanout.py` template, byte-identical in every sibling
  and already in all 54 published W51 editions. A systemic template
  observation, NOT a defect for this single edition. Not blocking.
- **P3 `B LAS PALABRAS` header** sits at the foot of column 1 with
  its items (34–37) continuing at the top of column 2 — core flow,
  no overflow. **P2/P5 title overhangs** are the inherited boxtitle
  OBSERVEs (§2), verified on the cards.

## Files

- Report (this file): `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-ja/proofread-round2-independent.md`
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ja-r2-dec08/`
  (gate logs + JSONs, `ink_gap*.py`, `d2-r2*.png` junction crops,
  `d2-r2view-q140.png`, `p8-r2-note14/45/135.png`, `print-r2.txt`,
  `web-r2.txt`, `edcopy/` scratch run.py copy with byte-identical SVGs)

**Verdict: NOT FINAL — 1 issue.**
