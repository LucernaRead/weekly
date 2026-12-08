# Independent proofread round 2 — 2026-w51-es-zh-cn (build 2, 2026-12-08)

Independent proofreader (did not build this edition). Full SOP §8 round from
scratch on build 2 as shipped. Builder's self-proofread (`proofread-round1.md`,
observations O1–O8) and `FIX-LOG.md` / `WEEKLY-KIT.md` were read first and
**nothing was taken on trust** — every gate below was re-run by me, and the
full text was read end to end against fresh sources.

Scratch (all logs): `hidden_files/w51/scratch-proof-es-zh-cn-r2-dec08/`.
No re-render was done: the render lock was held by a live holder
(`es-ja-w51-fix6`, pid 33924) for the whole round, so verification used the
shipped artifacts; `run.py` was re-run only on a scratch copy with output
repointed there.

## 1. SHA / size verification — all match KIT §9

Re-hashed with `sha256sum` on the shipped files:

| File | Size | SHA-256 | KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-zh-cn.pdf` (print) | 529,217 B | `11d85578254ea679a129bef523855317acc273a6cebd3ba4383cfb9d1b462370` | match |
| `La-Lucerna-VOL8-es-zh-cn-web.pdf` (web) | 657,643 B | `7006af77edc29ee44b36ad578ee73770b41c16c532a62acbb3266b78d8f025b2` | match |
| `2026-w51-es-zh-cn.text.md` | 51,006 B / 1,383 lines | `c6f4032ef3b93fe376d9b4c9cdc6e4c9e3fc3e94a9b3adaea0a9c3460b3aedd4` | match |
| `ABSTRACT.txt` | 254 B | `0746c2143f1ed03aee2b8237b83a2a24afe16b477f3857be9e0e8bc8fba166ae` | match |

8 SVG hashes re-verified against KIT §9 — all 8 match (p1 `655b4f29…`,
p2 `248b8ee5…`, p3 `f0ccf7c6…`, p4 `206c0831…`, p5 `0c96f87d…`,
p6 `eb77b149…`, p7 `a5cd0863…`, p8 `9d5da80a…`). Both PDFs are 8 pages,
1462.5 × 2025.0 pt. ABSTRACT.txt text is verbatim KIT §10.

## 2. Gates re-run (all green)

Tools run by me, from `tools/venv/bin/python` unless noted:

- `run.py` (scratch copy, `run-r2.log`): rc=0, **TOTAL 150**, levels
  A2 48 / B1 74 / B2 28, by page 10/18/18/18/18/18/12/38, by type
  完成句子 47 / 单选 52 / 词汇配对 16 / 造句 7 / 句型转换 6 /
  判断对错 4 / 完形单选 13 / 翻译 4 / 写作 1, **MODELO 99 words**,
  0 FLOW OVERFLOW / HEAD TOO WIDE. Re-run SVGs are **byte-identical to
  the shipped SVGs** (`rerun.sha256` == `shipped-svg.sha256`).
- `freeze.py baseline` (`freeze-baseline-r2.log`): **8/8** core SVGs
  byte-identical on re-run; shipped core SVGs unchanged.
- `freeze.py diff` (`freeze-diff-r2.json/.log`): rc=0. P1–P7 **0 differences**.
  P8 +61/−13 strings; added CJK **25** (`第`×8, `版`×8, `西`/`班`/`牙`×1,
  `时`/`间`/`状`×1, `系`×2, `表`×1); **added Latin strings 0**.
  Removed strings are exactly the 8 old separators `— PÁGINA N —` plus
  5 re-split note fragments (`动`×1, `宾语`×2, `词`×1, `马约尔广场`×1).
  No Spanish content added or lost (see §3 adjudication).
- `p8.py extract` (`p8-extract-r2.log`): **150/150**, numbers 1–150
  continuous, no gaps/duplicates.
- `p8.py compare` (`p8-compare-r2.log`): **CLEAN** — missing=[],
  extra_count=0, uncertain=[], **keydiff=[]**.
- Three-way key check (`three_way_check_r2.py`, `threeway-r2.log` — run
  against registries **I regenerated myself**: edition registry from my
  own `run.py` rerun, core registry from my own re-run of the core
  content files): (a) registry keys vs core **150/150**; (b) printed keys
  from P8 SVG **150/150**, registry vs printed **150/150** (Q150 registry
  key `（开放题，范文如下）`, printed `✓ 范文见本版 H 区（99 词）` —
  expected); (c) key-in-article **150 checked, 0 missing**. Full-entry
  diff edition-registry vs core-registry is exactly the 3 corrected
  notes (Q14/Q45/Q135) and nothing else.
- `occlusion_audit.py --selftest` (`occlusion-selftest-r2.log`): selftest
  OK (all 6 planted classes fired, clean controls silent);
  `--core core-es/svg` (`occlusion-r2.log`): **0 flags** (core 0, NEW 0).
- `boxtitle_check.py` (`boxtitle-r2.log`): **0 DEFECT, 2 OBSERVE** —
  P2 +112.0 px (`圣诞集市一览`), P5 +17.7 px (`数字`), both identical to
  the core's values, overhang into empty column space.
- `spill_sweep.py` (`spill-r2.log`): **0 SPILL**, 99 OBSERVE.
- `style_check.py` on shipped print PDF (`style-r2.log`): rc=0; P8 min
  font **10.12 pt**; paper #fbfaf6; VOL.4/5 count 0; CJK visible chars
  491; badges **138** (A2 42 / B1 71 / B2 25), 0 mismatches; badge
  non-ASCII 0; fills-outside-palette 11 colours, same inherited set as
  KIT §7.
- `pdf_edge_scan.py` on shipped PDFs (`edge-r2.log`): 8 pages,
  **0 TOUCH, 0 NEAR**.
- D2/D2b/D2c junction scan (`measure_junctions.py`, `junctions-r2.log`,
  on shipped cards): **141 junctions, 0 at ≤1 px** (min gap 4 px,
  distribution 4–23 px). D2/D2b/D2c code is present in the edition's
  `svglib.py` copy only (`svglib.py:304–332`); source strings unedited.
- Print/web text layers: `pdftotext` on both shipped PDFs gives
  **48,649 bytes each, byte-identical** (`cmp` clean).

**checks.py:** no edition-local `checks.py` exists in the edition
directory, and `tools/checks.py` does not exist either. No checks.py
PASS is claimed here.

## 3. Freeze-diff CJK adjudication (my own)

The 25 added CJK characters decompose exactly as: 16 separator
characters (`第`×8 + `版`×8, the reader-language P8 separators
`— 第 N 版 —`), 3 in the Q14 note (`西班牙广场`), 4 in the Q135 note
(`时间状语` + `系` in `系动词`), 2 in the Q45 note (`系` in `系动词` +
`表` in `表语`). Every one is explanation-layer furniture or note text;
zero added Han characters exist outside those three adjudicated items,
and zero Spanish strings were added or removed. The brief's literal
"added CJK must be 0 Han characters" cannot hold together with the
reader-language separator instruction; the builder correctly executed
the explicit separator instruction. **Adjudication: the 25 added CJK
are accepted as explanation-layer only. Not a defect.**

## 4. P8 last baseline — MEASURED from PDF span origins (not flow cursor)

PyMuPDF on the shipped print PDF, page 8 (1462.5 × 2025.0 pt;
SVG y = pt × 4/3):

- Lowest answer-area span: **PDF origin 1903.53 pt = SVG y 2538.04**
  (`74. capítulo — capítulo final = 大结局`, col 2, x=538.5) — exactly
  the builder's figure, independently reproduced.
- Footer hline is SVG y 2596 (confirmed in `p8-ejercicios.svg`):
  clearance **58.0 px (43.5 pt)**.
- Last separator `— 第 8 版 —` baseline SVG y **2533.56** (62.4 px clear);
  Q150 baseline SVG y **2454.58** (141.4 px clear).
- Web PDF page 8 gives the same lowest spans (2535.64 / 2538.04).
- Flow cursor 2471 was not used as the measurement.

## 5. P8 separator check (coordinator CHECK ITEM) — resolved

- P8 SVG, per-baseline reconstruction of split `<text>` runs: all 8
  separators present in the exact form `— 第 N 版 —` at SVG y 1342.0 (1),
  1579.3 (6), 1610.6 (4), 1670.8 (2), 2145.4 (7), 2237.0 (3), 2239.4 (5),
  2533.6 (8). The near-identical y of the 3rd/5th separators is fine —
  they are in different columns (x 88.0 vs 538.5).
- Both PDF text layers: all 8 present as `—第N版—` (pdftotext collapses
  the spaces; identical in print and web, same line numbers).
- **No `PÁGINA` separator remains anywhere**: 0 hits in all 8 SVGs,
  both PDF text layers, and `text.md` (the only `Página N` strings left
  are the legitimate P7 golden-sentence page references `(Página 1)`…
  `(Página 6)`).
- **"第8版" ×7 in `text.md` explained** — all legitimate
  cross-references, no separator defect: 6× `答案见第8版`
  (text.md:183, 279, 391, 525, 637, 775) + 1× P8 page header
  `第8版　La gran prueba de la semana…` (text.md:969). Likewise
  "第6版" 1× is the P6 page header `EJERCICIOS　第6版练习`
  (text.md:773). The spaced `第 2/3/4/5 版` hits (text.md:311, 395, 529,
  641) are the exercise instructions `读第 N 版文章，选出正确答案。`,
  not separators — the P8 separators themselves do not appear as lines
  in the text export (export-template behaviour; all 150 answers are
  present in the export, counted below).

## 6. Three corrected notes — verified (exact strings, source + render)

- Q14 — `content12.py:264`: `"西班牙广场 Navideña 开到 1 月 7 日"`.
  Rendered crop (`crop-p8-q14.png`): `14. 7 — 西班牙广场 Navideña 开到
  1 月 7 日`. Correct: the exercise body and the P2 article both say
  Plaza de España; Plaza Mayor is the different 104-caseta market.
- Q45 — `content34.py:106`: `"主语 + 系动词 + 表语 + 时间"`. Rendered
  crop (`crop-p8-q45.png`): `45. Granada será Capital Europea de la
  Cultura en 2031. — 主语 + 系动词 + 表语 + 时间`. Correct: `será`
  (ser) is copular and takes no direct object; `Capital Europea de la
  Cultura` is the predicative complement (表语); `en 2031` is the time
  adverbial.
- Q135 — `content8.py:65`: `"时间状语 + 系动词 + 主语"`. Rendered crop
  (`crop-p8-q135.png`): `135. El sábado es la gala de los Forqué. —
  时间状语 + 系动词 + 主语`. Correct: `es` is copular, no direct
  object; `el sábado` is the time adverbial; `la gala de los Forqué`
  is the subject.
- Copular-error sweep: **0 notes containing 宾语 remain** in the
  registry. The only other `主语 + 动词 + 时间` notes are Q43
  (`Las nominaciones se anuncian el martes 15.` — `se anuncian` is a
  lexical/passive verb, not copular) and Q44 (`«Dune: Parte tres»
  llega el viernes 18.` — `llega` is lexical); both labels are
  correct. No further instance of the defect class exists.
- Untouched neighbours confirmed: Q16 note is still the
  `voy a + infinitivo` grammar note (not the market fact); Q21 note
  `马约尔广场 104 个摊位` intact; the Plaza Mayor 104-casetas fact
  intact in the P2 box (text.md:215) and Q21 answer (text.md:1125).

## 7. Full text read — 150 keys, weekdays, arithmetic

Read `2026-w51-es-zh-cn.text.md` (1,383 lines) end to end:

- All 150 exercise stems read; all 150 answers in the P8 section
  counted (150 numbered lines) and spot-re-derived from the articles
  rather than copied from the registry: Q14/Q21/Q24 (Plaza de España
  vs Plaza Mayor), Q43–Q46, Q56–59 comparatives, Q60–64 pretérito
  perfecto, Q70–74 word bank, Q75–78 gerunds, Q79–82 V/F, Q83–96
  charts/numbers, Q97–100 keywords, Q101–104 future, Q105–108
  lottery words, Q109–112 words of the year, Q113–120 cloze,
  Q121–132 general questions, Q133–136 sentence building, Q137–140
  translations, Q141–144 match set, Q145–149 dialogue cloze, Q150
  model-text pointer. All correct.
- Match sets verified pairwise (lefts vs rights): Q25–28 (belén=c,
  caseta=a, tió=d, alumbrado=b), Q34–37 (nominación=d, gala=c,
  largometraje=a, cartelera=b), Q52–55 (jornada=b, fase liga=d,
  eliminatoria=a, pleno=c), Q141–144 (investidura=c, escaño=a,
  mayoría=b, gestora=d). All correct.
- Weekdays re-checked with `date -d` (Europe/Madrid,
  `weekdays-r2.log`, 41 dates): 12-10 Thu, 12-03 Thu, 12-06 Sun,
  12-14 Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat,
  12-20 Sun, 12-21 Mon, 12-22 Tue, 12-23 Wed, 12-25 Fri, 12-31 Thu,
  11-29 Sun, 11-27 Fri, 11-26 Thu, 11-14 Sat, 11-21 Sat, 2027-01-15
  Fri, 01-20 Wed, 01-26 Tue, 01-28 Thu, 01-30 Sat, 2027-02-06 Sat,
  10-14 Wed, 11-18 Wed, 11-03 Tue, 10-25 Sun, 2025-12-17 Wed,
  2027-01-01 Fri, 12-08 Tue, 12-09 Wed, 12-04 Fri, 12-07 Mon, 12-11
  Fri, 12-05 Sat, 12-01 Tue, 2027-01-19 Tue — **all match the text**.
- Arithmetic re-checked: 29 Nov → 23 Dec = **24 days**; 29 Nov →
  15–20 Jan = **47–52 days**; 14 Dec → 22 Dec = **8 days** (`距开奖 8
  天`); 176 + 174 = **350**; 2,870 − 98 = 2,772 (2025 total, matches
  sources); MODELO **99 words** counted from the model text in
  text.md. Numbers 400.000 / 125.000 / 50.000 / 20 / 2.870 / 98 /
  205 / 100.000 / 1.807 / 104 / 1786 / 232 / 896 / 18 / 350 / 176 /
  174 / 8.6% / 4.1% / 588,365 / +9.1% / −4,234 / 2.4M all present and
  consistent between articles, boxes, charts and answers.
- Golden sentences **8/8**, each appearing twice in text.md (article +
  P7), verbatim Spanish.
- TO-FILL: **19** in text.md, **19** in SVG, 19 in code + 3 file-header
  comments (22 total in `content*.py`). None filled.
- Simplified-Chinese check (s2t-style probe, not t2s): a Traditional-
  only character probe set (讓讀學會個們這邊還對關書寫過達運動點樂業單
  據數歷應廣廠兒幾龍龜麼頭髮國圖圓萬為烏鳥魚馬門問間開關時實寶貝貴買
  賣邊還長問聽說話語認識試體禮黨懷觀愛義聲報電話車連進遠運) run over
  text.md, all `content*.py`, all 8 SVGs and ABSTRACT.txt: **0 hits**.
  No Traditional leakage.

## 8. Fresh web fact checks (2026-12-08 sources, not builder/core citations)

- **La Navideña / Plaza de España, 21 Nov–7 Jan, ice rink** — confirmed
  (diario.madrid.es: "Desde el 21 de noviembre y hasta el 7 de enero…
  La Navideña… pista de hielo natural"; eldiariodemadrid.es,
  capital.es). Q14/Q24 correct.
- **Plaza Mayor market, 27 Nov–31 Dec, 104 casetas** — confirmed
  (eldecano.es, emesa-m30.es, elfolio.es, roxmadrid.com, all citing
  104 casetas, 27 Nov–31 Dec). Q16/Q21 correct.
- **Fira de Santa Llúcia since 1786, 27 Nov–23 Dec, oldest in Catalonia**
  — confirmed (official firadesantallucia.cat: 240th anniversary of the
  first documented date, 1786; 27 Nov–23 Dec).
- **El Gordo figures** — confirmed: 2,870M total (+98M vs 2025), 205
  series, 400,000 / 125,000 / 50,000 per décimo, 20 €, 100,000 numbers,
  1,807 prizes, all balls new, Tue 22 Dec 9:00 Teatro Real.
- **Goya nominations** — confirmed: Tue 15 Dec 11:00, Irene Escolar +
  Ricardo Gómez, YouTube, 232 films, 41st edition, gala Sat 6 Feb 2027
  Navarra Arena, Pamplona.
- **Forqué 32nd edition** — confirmed: Sat 19 Dec, Palacio Municipal
  IFEMA, presented by Gorka Otxoa + Rocío Muñoz; fiction-film nominees
  `El ser querido` / `La bola negra` / `Tres adioses` / `Yo no moriré
  de amor`; series `Celeste T2` / `El castillo` / `Ravalear` /
  `Se tiene que morir mucha gente`.
- **Benidorm Fest 2027** — confirmed: 18 songs, 896 received, artists
  presented 14 Oct, songs revealed 17 Dec, semis Tue 26 + Thu 28 Jan
  2027, final Sat 30 Jan, Palau d'Esports L'Illa; Eurovision
  participation still undecided.
- **Words of the year** — confirmed: Oxford `slopaganda` announced
  1 Dec 2026 (+1,300% usage); Cambridge `human` 18 Nov; Collins
  `mogging` 3 Nov; Dictionary.com `maxxing` 25 Oct; FundéuRAE 2025
  `arancel` announced 17 Dec 2025 (fundeu.es).
- **Stranger Things** — confirmed: vol. 1 26 Nov (4 eps), vol. 2 25 Dec
  (3 eps: "Shock Jock" / "Escape from Camazotz" / "The Bridge"), final
  episode Thu 31 Dec, also in US cinemas.
- **Investidura calendar** — confirmed: elections 29 Nov (PP 132,
  Vox 52); escrutinio general 4–7 Dec; proclamation of electos **8–16
  Dec** (JEC calendar — the edition's range is right; the "8–9 Dec"
  figure in one source is the no-appeals fast path); Cortes constitute
  Wed 23 Dec 10:00; investidura window 15–20 Jan (PP aim, per Senate
  president); absolute majority 176/350; second vote 48 h later,
  simple majority; 2-month dissolution rule.
- **Granada Capital 2031** — confirmed (lamoncloa.gob.es, 3 Dec 2026):
  announced Thu 3 Dec by Tanja Mlaker, Museo Arqueológico Nacional;
  beat Cáceres / Las Palmas de Gran Canaria / Oviedo; 9 applicant
  cities; shared with Victoria, Gozo; motto "Una llave para Europa";
  Plaza del Carmen celebrations.
- **OCU basket +8.6% / inflation 4.1%** — confirmed (17 fresh foods,
  highest since 2018; Nov CPI 4.1%).
- **Randstad 588,365 contracts +9.1%; paro −4,234 to 2,418,399**
  (≈2.4M) — confirmed (published 3 Dec 2026).

No article fact failed a fresh check.

## 9. Cards viewed — all 8 in full, plus targeted crops

`cards/p1–p8.png` (1950×2700) each viewed in full. No overflow,
overlap, truncation or footer intrusion on any page. Masthead, bands,
boxes, charts (350-seat bars 176/174, timeline bars 1/4/24/47–52 days),
TO-FILL boxes, exercises, P8 answers block with `— 第 N 版 —`
separators, swan-pen image and footers all render cleanly.

- P1 BREVES crop (`crop-p1-breves.png`): `bajo la lluvia.` sits
  **inside** the box, box bottom edge below it, clear gap to the QUIZ
  line — the build-1 spill is fixed (box 416→432, bottom 2306).
- P8 crops: Q14/Q45/Q135 notes render exactly as corrected (§6).
- P8 last answer line (Q74, SVG y 2538.04) sits well clear of the
  footer line (58.0 px), confirmed visually and by measurement (§4).

## 10. Observations (accepted, core-inherited — not issues)

O1–O8 from round 1 re-confirmed as core-inherited and unchanged in this
edition: P1 `LOS PREMIOS` mixed full/half-width parens; P3 byline wraps
`→ B1` onto a second line; P7 error-clinic last item wraps `20.»` onto
its own line; boxtitle 2 OBSERVE identical to core values; Q150 prints
as `150. ✓ 范文见本版 H 区（99 词）` (expected); P7 letter's full-width
parens are core Spanish target content; P2 `¿Y TÚ?` Chinese line drops
the page-7 clause (Spanish line carries the full text); Q23 `«caga»`
rendering is faithful to the Spanish.

Adjudicated template observation (coordinator-settled, **not a defect**,
does not block): the `.text.md` export header (week slug, "production
source manuscript", build source file names, `## Page P1` headings) is
the shared `export_text_fanout.py` template, byte-identical in every
sibling and in all 53 published W51 editions — a systemic template
observation, not a defect for this single edition.

## Verdict

**Verdict: FINAL — 0 issues.**
