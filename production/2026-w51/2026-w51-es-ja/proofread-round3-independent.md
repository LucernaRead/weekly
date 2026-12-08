# Proofread — round 3 (INDEPENDENT) — W51 es-ja (Spanish target, Japanese reader)

Edition `2026-w51-es-ja`, build 7 (Stranger Things anniversary reframe).
Proofreader: independent (did not build or fix this edition). Read: the full
exported text `2026-w51-es-ja.text.md` (1,383 lines) end to end;
`proofread-round2-independent.md` and `FIX-LOG.md` fix5 (neither taken on
trust — every claim below was re-verified from the shipped artifacts);
`WEEKLY-KIT.md`. All gates re-run fresh by this round (see §6). All 8
rendered cards viewed in full at full resolution. Weekdays verified with
`date -d`.

## Result: FINAL — 0 issues

Round 2's single issue (the Stranger Things season-5 release presented as
arriving in December 2026) is fixed in full: all seven reframe items are
present and correct in source, text export, registry, rendered cards, and
both PDF text layers; no old string survives anywhere; all keys are
unchanged; every gate passes on a fresh re-run. The keydiff [137, 138, 150]
is pre-existing, unchanged by build 7, and adjudicated legitimate (§5).

## 1. SHAs / sizes — all verified, all match

Measured on disk with `sha256sum` (not copied from any sibling):

| artifact | bytes | sha256 | verdict |
|---|---|---|---|
| print PDF `La-Lucerna-VOL8-es-ja.pdf` | 560,781 | `4259bbb8e44156b8dfbf47c4467239cbe9bf9669a6aacbfc75bc1796ce1a32b3` | MATCH |
| web PDF `La-Lucerna-VOL8-es-ja-web.pdf` | 745,482 | `ff5f93374f16fe5a16b21adcb04796c422500c1707b7a5352dc31c1c4d396eb0` | MATCH |
| text `2026-w51-es-ja.text.md` | 55,737 / 1,383 lines | `78a5bd4e5a14b485824f04e9cb4020a197bf70ebd56739dc4d21e0d7f0eec7a6` | MATCH |
| `ABSTRACT.txt` | 281 | `c2e55f3a580ee27f42b7d260a2cb4b90ba4ec651b8b2369f46da59c45bb33b80` | MATCH (unchanged) |

SVG hashes vs build 6 (round-2 report §1): p1 `c7257d51…0775db`,
p2 `d0c441e4…a5bf27`, p3 `635359f8…60ff28`, p4 `5684e83c…ddaf38`,
p6 `dcf2de9a…533475`, p7 `4c8b79fb…649b7ba9` — all byte-identical to build 6.
Only p5 (`035eb8ad…0198bb`, was `fa243ab2…`) and p8 (`0084bc38…81569`,
was `9ed4d603…`) changed, exactly as claimed.

Text export +101 B vs build 6 (55,636 → 55,737): verified exactly by
recomputing the byte delta of every reframed string (§2): para +33
(+23/+8/+4/−2), fact box +23 (+13/+10), shb +19, etvous +10, etvous gloss
+6, Q68 stem +6, Q68 note +3, Q69 note +0, Q78 stem +1 = **+101 B**.
The old fact-box gloss was confirmed independently against the build-6
PDF text in the round-2 scratch (`print-r2.txt:1255`,
`（12月25日金曜日…`), so the reconstruction behind the +101 is not
assumed.

## 2. The seven reframe items — verified in source + text.md + registry + cards + both PDF text layers

Weekdays (`date -d`, America/Toronto): Thu 2025-12-25, Wed 2025-12-31,
Fri 2026-12-25, Thu 2026-12-17, Thu 2026-12-31, Tue 2027-01-26,
Thu 2027-01-28, Sat 2027-01-30, Wed 2025-11-26.

- **(1) Article para** — `content56.py:24`, text.md:603, p5 card:
  "Y en casa, en el sofá: hace un año, el jueves 25 de diciembre de 2025,
  llegó a Netflix el volumen 2 de la temporada final de «Stranger Things»…
  El volumen 1 se había estrenado el 26 de noviembre… El capítulo final,
  el miércoles 31 de diciembre, también en cines en Estados Unidos. La
  pregunta de la semana: ¿qué pasó con Once y con Vecna?" All four
  reframed fragments present in both PDF text layers (plain extraction
  splits "se había / estrenado" across lines 1197/1212 — the string is
  present, wrapped; flattened text gives 1× each).
- **(2) Fact box** — `content56.py:29`, text.md:613, p5 card:
  "25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año
  （12月25日木曜日：1年前の「ストレンジャー・シングス」第2巻）".
  Fits its box on the card; no overflow.
- **(3) shb** — `content56.py:39`, text.md:621, p5 card: "…el viernes 25
  vuelve «Stranger Things», un año después." Dec 25, 2026 IS a Friday, so
  "viernes 25" correctly stays — this line is the present-day rewatch.
- **(4) etvous** — `content56.py:51,52,58`, text.md:629/631, p5 card:
  "¿Vuelves a ver «Stranger Things» el 25 o esperas al final?" with gloss
  "…「ストレンジャー・シングス」は25日に見直しますか、それとも最終回まで
  待ちますか。…" Both occurrences (height calc + rendered line) changed.
- **(5) Q68** — `content56.py:75–76`, text.md:649 (stem) / 1219 (note),
  registry note, p5 + p8 cards: stem "El volumen 2 de «Stranger Things»
  se estrenó el…", key B unchanged, key gloss
  "「ストレンジャー・シングス」第2巻は12月25日に初配信". The note renders
  on a **single line** on the P8 card (crop `p8-r3-q68q69b.png`); the P8-keys
  flow ends at y=2564 in my fresh `run-r3.log`, identical to build 6 — the
  "初配信された" overflow (flow end y=2590) is gone and the shortened gloss
  holds.
- **(6) Q69** — `content56.py:77`, text.md:1221, registry note, p8 card:
  "最終回は12月31日水曜日、アメリカの映画館でも上映", key C unchanged.
  Wednesday is correct for 31 Dec 2025. The note renders single-line
  (crop `p8-r3-q68q69b.png`).
- **(7) Q78** — `content56.py:101`, text.md:679, p5 card:
  "Todos estaban ___ el capítulo final. (esperar)", key "esperando"
  unchanged, gloss "esperar → esperando" unchanged (needs no change).
  **The shipped build-7 PDFs contain "Todos estaban" 1× and "Todos están"
  0× in both print and web text** — the stale pre-Q78 render was correctly
  discarded, and the Q78 scope addition is in the shipped PDFs.

### Old strings: 0× everywhere

`grep` over `content*.py`, all 8 SVGs, text.md, and both PDF text layers
(plain + layout): "viernes 25 de diciembre llega" 0×, "¿qué pasará con
Once" 0×, "12月25日金曜日" 0×, "12月31日木曜日" 0×,
"Todos están ___ el capítulo final" 0×. `金曜日` occurs 0× in the whole
print text layer. The one "llega el..." hit in text.md is the legitimate
Q32 stem (`text.md:403`, «Vengadores: Doomsday» llega el…), not Q68.

### Weekday sweep (all Dec 25/31 notes)

Every 木曜日/水曜日 in text.md was checked: Dec 17 lines
(text.md:607, 953, 1147, 1317, 1343, 1359) all refer to Thursday 17 Dec
2026 ✓; the fact box (text.md:613) is Thursday 25 Dec 2025 ✓; Q69
(text.md:1221) is Wednesday 31 Dec 2025 ✓. The Dec-17/Benidorm Thursday
lines the builder lists as untouched (`content56.py:26`,
`content7.py:125`, `content8.py:25,54,72`, `content34.py:74`) were
re-checked and are untouched and correct. A programmatic weekday sweep
over every "el <weekday> <day>" claim in text.md against `date -d`
returned no real mismatch (the three apparent hits — "martes 26",
"jueves 25 de diciembre", "miércoles 31 de diciembre" — are the Jan 2027
semis and the 2025 reframe dates, all correct in context).

## 3. UNCHANGED items — all verified preserved

Registry (`registry-r3.json`) + text.md answers + cards:

- Q69 options/key C ✓; Q74 key "capítulo" ✓ (text.md:1231);
  Q76 key "viendo" ✓ (text.md:1235) — Dec 25, 2026 rewatch, future tense
  correct for the issue week; Q78 key "esperando" ✓;
  Q81 key Verdadero, note "第1巻は11月26日に配信され、プラットフォームが
  一時動かなくなった" ✓ — true under the reframed 2025 article;
  P8 Q120 key B, note "「ストレンジャー・シングス」は12月25日に戻ってくる"
  ✓ (text.md:1323; stem text.md:987 "«Stranger Things» ___ el 25 de
  diciembre" — rewatch framing, consistent);
  Q150 Japanese key ✓ (see §5); notes 14 ("スペイン広場のナビデーニャは
  1月7日まで", text.md:1111), 45 ("主語 + 動詞 + 補語 + 時間",
  text.md:1173), 135 ("時間 + 動詞 + 主語", text.md:1353) ✓ — fix4 intact.
- `目的語` occurs 0× in `content*.py`, text.md and the P8 SVG (fix4 error
  class fully gone).

## 4. Freeze diff vs build 6 — the delta is exactly the reframe

My fresh `freeze-diff-r3.json` vs round 2's `freeze-diff-r2.json`:
p1–p4, p6, p7 CJK counts identical; p5 344 → 348 (+4), p8 1429 → 1430
(+1); TOTAL CJK 3532 → 3537, Latin 93 → 112. Per-character delta:
p5 金 −1 / 木 +1 / 前 +1 / の +1 / 直 +1 / し +1 (net +4 — exactly
"金曜日"→"木曜日", "1年前の", "見直しますか"); p8 木 −1 / 水 +1 / 初 +1
(net +1 — exactly "木曜日"→"水曜日", "初配信"). The p5 added-strings
only-in-build-7 are all reframe fragments; the only-in-build-6 ones are
exactly the old strings. No Spanish content lost; the p5 Latin
added-strings 57 → 76 are re-wrapped fragments of the reframed para/stems.
The rest of the freeze adjudication stands as in round 2 (masthead
`LUCERNA SPANISH WEEKLY` → `スペイン語週刊`; `belén` ×1 → ベレン;
P8 note attributions core-Chinese → Japanese).

## 5. KEYDIFF ADJUDICATION — pre-existing, unchanged, legitimate; the "CLEAN" label is sloppy

Determined from scratch, not rubber-stamped:

- My fresh registry dump (`registry-r3.json`, 150 entries) diffed against
  round 2's build-6 registry (`registry-r2.json`): **exactly 2 differing
  fields — the Q68 and Q69 notes only. All 150 keys are byte-identical
  between build 6 and build 7.** So build 7 changed no key at all.
- My fresh three-way check (`three_way_check-r3.py`, same code as round 2,
  repointed to my scratch): **(a) 147/150, diff=[137, 138, 150] — identical
  to build 6's three-way log**; (b) printed keys 150/150, registry vs
  printed 150/150, missing=[]; (c) key-in-article 150 checked, missing=[].
- The three diffs, read directly from the core registry
  (`scratch-core-es-dec07/reg_w51.json`) vs the edition registry:
  - 137/138, type 翻訳/翻译: edition keys are the Japanese translation
    sentences "火曜日はエル・ゴルドの抽選日です。" /
    "木曜日は歌が聴けます。" while the core keys are the Chinese equivalents
    "周二是圣诞彩票开奖日。" / "周四歌曲亮相。" Same fact, reader language
    differs — translation-exercise keys are legitimately in the reader
    language. Same class as the es-en precedent (its round-4 independent
    report adjudicated the identical [137, 138] the same way).
  - 150, type 作文/写作: edition key "自由回答 — モデル文はこのページの
    下にあります" vs core "（开放题，范文如下）". The edition key is
    reader-facing (text.md:1383); freezing the core's Chinese string would
    leak Chinese into this edition's reader-facing text. Chinese-leakage
    sweep over text.md + all 8 SVGs (圣诞/周二/周四/开放题/范文/怪奇物语/
    周五/周三): **0 hits**.
- `p8.py compare` (re-run by me with `--total 150`, see §6) prints
  "CLEAN, missing=[], extra_count=0, keydiff=[137, 138]". Per `p8.py`'s own
  docs, keydiffs are informational and CLEAN means the noted sets are
  equal — so the verdict is technically correct under the tool's
  definition — but the label is misleading to a human reader: "CLEAN" next
  to a non-empty keydiff reads as "no differences" when there are two
  (adjudicated, by-design) differences. **This is a tool-labelling quirk,
  not an edition defect, and it does not block the verdict.** It is the
  same sloppiness the es-en round-4 proofreader already flagged; the tool
  should print something like `CLEAN (sets equal; 2 translation keydiffs,
  adjudicated)` instead.

## 6. Gates — all re-run fresh by this round

Scratch: `hidden_files/w51/scratch-proof-es-ja-r3-dec08/`
(`gates-r3.sh`, `gates-r3.log`, `run-r3.log`, `dump_reg-r3.log`,
`three_way_check-r3.log`, `registry-r3.json`, `freeze-r3.log`,
`freeze-diff-r3.json`, `p8-extract-r3.log`, `p8-compare-r3.log/json`,
`occlusion-r3.log`, `boxtitle-r3.log`, `spill-r3.log`, `style-r3.log`,
`edge-r3.log`, `d2-r3.log/json`, `p8-baseline-r3.log`, `print-r3.txt`,
`web-r3.txt`, `print-layout-r3.txt`, `web-layout-r3.txt`,
`print-flat-r3.txt`, `edcopy/` scratch run.py copy with byte-identical SVGs,
`p8-r3-*.png` junction/note crops).
`run.py` was run on a scratch copy of the sources (not in the edition
dir); the re-generated SVGs are byte-identical to the shipped ones
(all 8 hashes match §1), so the shipped SVGs are a true build-7 output.

| check | tool / method | result |
|---|---|---|
| run.py | `tools/venv/bin/python run.py` (scratch copy) | rc=0; TOTAL 150; A2 48 / B1 74 / B2 28; pages 10/18/18/18/18/18/12/38; MODELO 99 words; 0 overflow lines; ALL DONE; P5-main ends y=1214, P5 col3 ends 1462.28, P8-keys flow ends y=2564 (identical to build 6) |
| registry | own copy of `dump_reg.py` (repointed to my scratch) | rc=0; 150 entries; diff vs build-6 registry = Q68/Q69 notes only (§5) |
| three-way keys | own copy of `three_way_check.py` | rc=0; (a) 147/150, diff=[137, 138, 150] (adjudicated, §5); (b) printed keys 150/150, registry vs printed 150/150, missing=[]; (c) key-in-article 150, missing=[] |
| freeze baseline | `tools/freeze.py baseline` | rc=0; 8/8 core SVGs byte-identical; core integrity intact |
| freeze diff | `tools/freeze.py diff` | rc=0; TOTAL added CJK 3537 / Latin 112; per-page delta vs build 6 exactly the reframe (§4) |
| p8 extract | `tools/p8.py extract --total 150` (edition + core) | rc=0; noted set 150/150 both |
| p8 compare | `tools/p8.py compare --total 150` | rc=0; CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (label sloppiness noted in §5) |
| occlusion | `tools/occlusion_audit.py` (selftest + `--core`) | selftest OK (6/6 planted classes); audit 0 flags; core 0; NEW vs core 0 |
| boxtitle | `tools/boxtitle_check.py` | rc=0; 34 titles, 449 body lines, 0 DEFECT, 2 OBSERVE (P2 +134.0px, core +112.0px; P5 +17.7px, core +17.7px — both inherited, both verified on cards to land in empty next-column space) |
| spill | `tools/spill_sweep.py` | rc=0; 30 boxes, 106 candidates, 0 SPILL, 106 OBSERVE |
| style | `tools/style_check.py` (print PDF + svg/) | rc=0; 8 pages; min fonts P1 11.62 / P2 12.75 / P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt; badges 138 (A2 42 / B1 71 / B2 25), no mismatches, badge non-ASCII hits none |
| edge scan | `tools/pdf_edge_scan.py` | rc=0; 8 pages, 0 TOUCH, 0 NEAR |
| D2 junctions | copy of `d2_check.py` (from fix scratch) | rc=0; PASS; 74 junctions, min ink gap 0.486 pt; four sub-1.0pt junctions adjudicated by true-ink measurement below |
| P8 baseline | copy of `p8_baseline7.py` | rc=0; measured from PDF span origins (§7) |
| print==web | `pdftotext` plain + `-layout` on both PDFs | byte-identical, both comparisons |
| checks.py | `ls` | NO edition-local checks.py exists for es-ja (confirmed). No checks.py PASS is claimed. Equivalent coverage: three_way_check + p8 compare + freeze diff + run.py registry above. |

### D2 — the four sub-1.0pt junctions, adjudicated by true ink gaps (my own measurement)

D2 re-run fresh: PASS, 74 junctions, min bbox gap 0.486 pt; the same
four sub-1.0pt junctions as builds 5/6 (all p8 `=`→CJK). I re-measured the
worst one (Navidad, 0.486 pt) on the shipped card myself: `=` ink ends
x=1814, 8 empty columns, `ク` ink starts x=1823 — a **6.0 pt true gap**
(8 px at 0.75 pt/px), confirmed on the 4× crop
(`p8-r3-navidad-junction.png`), which also shows "— hay que = なければ"
with a clear gap. The bbox reading understates the true gap by 5+ pt:
the `=`-bbox artifact is confirmed, not assumed. The other three
junctions (0.62/0.63/0.77 pt) are the same entries round 2 measured at
3.0–4.5 pt true ink gaps; identical bbox numbers on a fresh run, same
conclusion. No source change needed for any of them.

**Q140 junction** (fix3): intact on the card (crop `p8-r3-q140b.png`):
"140. Sin la mayoría absoluta, hay que pactar. — hay que =  なければ" /
"ならない" — the double space after `=` is intact (content8.py:76 and
text.md:1363 both carry `hay que =  なければならない`), `なければ` ends
line 1, `ならない` wraps cleanly to line 2, no junction, no overlap.

The 9 unmatched SVG junctions are the same as builds 5/6 (8× footer
masthead `刊→V` at y=2624, 1× p8 header `✓ = モデル文` at y=1302 —
U+3000 separator lines not matched as spaced junctions by the PDF-line
alignment; not defects).

### P8 last baseline — measured from PDF span origins

Re-measured fresh on the shipped print PDF with `p8_baseline_r3.py`
(copy of the fix agent's script, paths unchanged):

- Entry-150 note span (` ✓モデル文は`): origin (baseline) **1910.85 pt**
  (SVG y=2547.80 units; SVG→PDF cross-check 1910.85 vs 1910.85 pt).
- Span bbox yMin 1899.20 / yMax 1913.75 pt; deepest content ink bottom
  **1918.17 pt** (span `最終回`).
- Clearances: last baseline → footer rule (1947 pt) **36.15 pt**;
  last baseline → footer text (1968 pt) **57.15 pt**; deepest ink →
  footer rule **28.83 pt**.
- Identical to builds 5/6. The P8 keys end well above the footer rule;
  verified visually on the full P8 card.

## 7. Full end-to-end read — checked, clean

- **All 150 keys checked against their stems/articles** (programmatic:
  all 150 keys present in the text.md answer lines, 0 mismatches; plus
  the full manual read): no other content, language, or key error found.
  Matching blocks re-checked by hand: P2 D (25–28: c/a/d/b ✓), P3 B
  (34–37: d/c/a/b ✓), P4 B (52–55: b/d/a/c ✓), P8 F (141–144: c/a/b/d ✓).
  All 8 «Frases de la semana» quotes verified verbatim against their
  articles (P1 El Gordo, P1 niños, P2 Plaza Mayor, P2 Santa Llúcia, P3
  gala, P4 jornada 17, P5 jueves 17, P6 mayoría absoluta).
- **Arithmetic re-checked independently**: 2,870M = 70% of 4,100M
  (round-2 basis, re-confirmed: 98M more than 2025); 400,000 / 125,000 /
  50,000 per décimo; 205 series; 100,000 numbers; 1,807 prizes; 350
  seats, absolute majority 176 (= 350/2 + 1), remainder 174; 29 Nov →
  23 Dec = 24 days; 29 Nov → 15 Jan = 47 days, → 20 Jan = 52 days;
  escrutinio general 4–7 Dec = 4 days; basket +8.6% vs Nov CPI 4.1%
  (more than double); 588,365 contracts +9.1% vs 539,210
  (588,365/539,210 = 1.0912); paro −4,234 to 2,418,399 (≈2.4M); model
  text counted independently at **99 words** (split count, matches
  run.py); UCL Madrid 15 pts (5 wins), Barça 12 pts. All correct.
- **Weekdays re-checked with `date -d`**: Mon 14 / Tue 15 / Wed 16 /
  Thu 17 / Fri 18 / Sat 19 / Sun 20 Dec 2026; Mon 21 Dec; Tue 22 Dec
  (El Gordo, 9:00 Teatro Real); Wed 23 Dec (Cortes constituted, 10:00);
  Thu 3 Dec (Granada announcement; RAE first vote); Sun 6 Dec (DANA);
  Thu 10 Dec (RAE second vote); Fri 11 Dec (J16 opens); Tue 8 / Wed 9 Dec
  (Champions MD6); Sun 29 Nov 2026 (election); Wed 14 Oct (Benidorm
  artists); Tue 26 / Thu 28 Jan 2027 (semis); Sat 30 Jan 2027 (Benidorm
  final); Sat 6 Feb 2027 (Goya gala); Fri 15 / Wed 20 Jan 2027
  (investiture window); Fri 1 Jan 2027 (retirement age 67). All correct —
  including the two reframe weekdays, now correct for 2025 (§2).
- **Language**: Spanish article text, stems, keys — no errors found.
  Japanese explanation layer read in full — no errors found (figures,
  dates/weekdays, glosses, error-clinic notes, reader-letter disclosure).
  Q46 indirect question correctly unmarked; Q71 `escuchas` plural agrees
  with `las`.
- **TO-FILL**: 19 occurrences, all boxed and carried verbatim (RAE
  director 1; Goya nominations 1; Forqué winners 1; J16 results 2;
  Champions J6 results 2; fixtures note 1; P6 result box 10; pensions
  definitive figure 1). None filled, none dropped.
- **Cards**: all 8 viewed in full — no overflow, overlap, truncation, or
  footer intrusion on any page. Masthead/tagline fit; P1 BREVES box
  intact; P5 reframe items all render correctly (para, fact box, shb,
  etvous, Q68/Q69 notes, Q78 stem); P7 frases rows clean; P8 keys end
  above the footer rule.
- **Stranger Things facts** (round-2 fresh checks stand, re-confirmed
  against the reframed text): Vol 1 Wed 26 Nov 2025 (4 episodes), Vol 2
  Thu 25 Dec 2025 (3 episodes: «Shock Jock», «Escape from Camazotz»,
  «The Bridge»), finale Wed 31 Dec 2025, also in US cinemas. The article
  now says exactly this, dated to 2025, with the Dec 25, 2026 rewatch
  framed as a rewatch ("vuelve", "un año después", "¿Vuelves a ver…?").
  Q76 ("El 25 estaremos ___ «Stranger Things»", key "viendo") and Q120
  (key B "vuelve") are coherent in that rewatch frame.

## 8. Observations (not issues, no fix required)

- **P6 timeline ordering** (carried from rounds 1–2): the `DEL 29N A LA
  INVESTIDURA` box lists `15–20 ENE — La investidura` before `ENERO
  — El Rey abre la ronda de consultas`, although the consultations
  precede the vote. The prose order is correct and the `ENERO` item
  carries no day, so this reads as a floating note, not an error.
  Left as-is.
- **`.text.md` export header** (coordinator-adjudicated, systemic):
  the week slug, "production source manuscript", build source file
  names, and `## Page P1` headings are the shared
  `export_text_fanout.py` template, byte-identical in every sibling
  and already in all published W51 editions. A systemic template
  observation, NOT a defect for this single edition. Not blocking.
- **P3 `B LAS PALABRAS` header** sits at the foot of column 1 with
  its items (34–37) continuing at the top of column 2 — core flow,
  no overflow. **P2/P5 title overhangs** are the inherited boxtitle
  OBSERVEs (§6), verified on the cards.
- **"CLEAN" label with non-empty keydiff** — see §5: tool-labelling
  quirk, not an edition defect.

## Files

- Report (this file): `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-ja/proofread-round3-independent.md`
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ja-r3-dec08/`
  (gate logs + JSONs, `gates-r3.sh`, `dump_reg_r3.py`,
  `three_way_check_r3.py`, `d2_check_r3.py`, `p8_baseline_r3.py`,
  `print-r3.txt` / `web-r3.txt` / `*-layout-r3.txt`, `registry-r3.json`,
  `p8-r3-q68q69b.png`, `p8-r3-q140b.png`, `p8-r3-navidad-junction.png`,
  `edcopy/` scratch run.py copy with byte-identical SVGs)

**Verdict: FINAL — 0 issues.**
