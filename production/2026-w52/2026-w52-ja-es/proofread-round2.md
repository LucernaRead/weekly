# proofread-round2 — 2026-w52-ja-es (independent)

NOT FINAL — 6 issues in the Spanish explanation layer (below). Japanese
target layer, keys, layout and all mechanical gates pass. One full
round was done: SOP + proofreader brief read; core-ja (FINAL round4)
and W51 ja-es KIT read; every Spanish string (furniture, band/box
titles, glosses, you-boxes, clinic/frame/letter, golden phrases, type
names, all 150 answer notes) read against the Japanese/core; 8 cards
viewed; gates re-run by the proofreader. Builder self-proofread
(round1) was not trusted; its «…» junction fix and Q88/Q126 fixes
were re-verified and hold (see Passes).

## Issues (fix in Spanish layer, then full re-proofread)

1. **P1 trend-box footnote — sources/dates/figures not fully rendered,
   and ungrammatical.** Printed: `Fuentes en cada artículo; no exacto.`
   Core explanation: 来源与日期见各篇文章，非精确统计 (sources **and
   dates** in each article; not exact statistics), under the Japanese
   出典：各発表の日付は記事の中にあります. The Spanish drops the
   dates and the statistics/figures sense, and `no exacto` (masc. sg.)
   dangles with no antecedent. Should be e.g. `Fuentes y fechas en
   cada artículo; cifras no exactas.`
2. **P4 gloss mistranslation: 優勝 = `campeonato`.** 優勝 is victory /
   the title (core gloss 冠军; text has 優勝者, 優勝賞金, 優勝校);
   `campeonato` is the championship event/tournament. A learner maps
   優勝者 to "championship person". Should be `título` / `victoria`.
3. **P3 gloss: 風物詩 = `escena de la estación`.** Ambiguous/wrong:
   reads as "scene of the (railway) station"; 風物詩 is a seasonal
   tradition/scene (core 季节的风物). The edition itself renders it
   correctly in the Q45 note (`escena típica de la estación`), so P3
   and P8 also disagree. Align P3 to the Q45 wording.
4. **P7 reader-letter note drops "not received".** Printed: `Carta de
   ejemplo de la redacción, no una carta real. La mejor redacción
   anterior: en el VOL.10. …` Core: 编辑部示例信，非真实来信；上期最佳
   作文未收到，VOL.10刊登 (best previous writing **not received**; will
   appear in VOL.10). As printed it implies a best writing exists and
   is merely scheduled. Restore the missing element, e.g. `La mejor
   redacción anterior no se recibió: irá en el VOL.10.`
5. **Q92 note grammar: `「嵐」 es unas 2.7 veces 「高」`.** Missing
   comparative complement (core: 「嵐」约为「高」的2.7倍). Should be
   e.g. `「嵐」 equivale a unas 2.7 veces los votos de 「高」` or
   `…es unas 2.7 veces más que 「高」`. (Arithmetic itself is right:
   45,473/17,076 = 2.663 ≈ 2.7; 45,473/218,570 = 20.8%.)
6. **Q147 note subject wrong: `Si llega tarde, no llega para Año
   Nuevo`.** Japanese 遅いと、元日に届きません with core note 寄晚了
   元旦到不了 = if **sent** late, it will not arrive by New Year.
   Printed Spanish says "if it arrives late, it does not arrive…"
   (tautological, wrong condition). Should be `Si se envía tarde, no
   llega para Año Nuevo.`

## Ambiguity (evidence both ways; coordinator to rule)

- **Q96 note まで scope:** `4,144 subidas conocidas hasta abril de
  2027` for 2027年は、4月までに4,144品目の値上げが分かっています.
  Read one way, `hasta abril` scopes the rises (scheduled through
  April 2027, already known — correct); read the other, it scopes
  `conocidas` (will be known by April — wrong, they are known now).
  `a más tardar` would be wrong here (not an action deadline);
  unambiguous wording would be e.g. `4,144 subidas ya anunciadas para
  enero–abril de 2027`. Not counted among the 6, but fix with them
  if the coordinator agrees the second reading is live.

## Adjudications requested (proofreader ruling given; not counted)

- **freeze single U+3000:** freeze diff --strict-cjk exits FAIL on
  exactly 1 added ideographic space (P5 gloss rewrap separator);
  added CJK = 0 on all other pages, no Japanese target text added.
  Ruling: accept — a separator, not target text; the FAIL is formal.
- **Gloss headword split across lines:** P3 投票→投/票 and 値上げ→
  値上/げ, P5 交換→交/換 (seen on cards; also 司会/presentadores
  and cuartos de/final split Spanish phrases). Pairing and reading
  order stay recoverable; template character-wrap behaviour.
  Ruling: accept as observation, not a blocker. Note fixing issue 3
  (longer 風物詩 gloss) will rewrap P3 — re-check that box after.
- **Numerals keep core format (45,473 / 20.8% / 21.0975), no Spanish
  decimal comma:** explanation layer throughout uses comma thousands
  + dot decimals, matching the frozen Japanese figures and printed
  keys verbatim (Q6/Q33/Q88 45,473; Q35/Q93 20.8%; Q54/Q55
  21.0975/42.195). Ruling: accept for this edition — converting only
  the Spanish layer (45.473 votos, 20,8 %) would make every note
  disagree in form with the key/stem the learner must match, and
  comma-thousands/dot-decimal is standard in much of Spanish America;
  units (votos, %) disambiguate. Caveat for the coordinator vs the
  ko-es numeral defect: Spanish-layer-only conversions (Q21 570,000
  luces, Q67/Q72 19,380 millones, Q71 13.28 millones, Q98 20,000)
  have no printed figure to match, so a house rule could require
  Spanish format (570.000 / 19.380 / 13,28) for those while keeping
  quoted figures verbatim — but mixing two formats inside one answer
  key is itself a consistency cost. Either rule is defensible;
  applying one silently per-edition is not. Conversions themselves
  are arithmetically correct (57万=570,000; 193.8億=19,380 millones;
  1,328万=13.28 millones).

## Observations (not counted)

- P2 you-box `¿En tu país la Navidad es festivo?` — `festivo` (masc.)
  against `la Navidad`; elliptical for día, common in speech, but
  `es fiesta / es día festivo` is cleaner.
- Junction spacing: P5 `¿Quién es tu 「推し」?` and P7 golden/clinic
  `es 「嵐」 .`, `forma 「て」 .`, `con 「ので」 .` carry a space
  before closing punctuation. No ink overlap anywhere; typographic
  only.
- P1 gloss `敗者復活 repesca de perdedores` and P5 `推し tu favorito`
  are understandable but loose (eliminados; gender-neutral 推し).
  Same-string audit otherwise clean: repeated Spanish strings
  (Postal de Año Nuevo: 85 yenes ×5, En diciembre suben 167
  artículos ×4, 「嵐」: 45,473 votos ×4, etc.) all map to the same
  Japanese meaning; no cross-meaning collision found. No residual
  Chinese explanation strings.

## Passes (verified independently)

- Four SHA recomputed = dispatch/KIT: text
  e7aca885b31482fceb2e7e260a3981ac3994dcc10746c5caa8aa20ae6688d90b
  38,726 B; print
  e4a90665337b382c614a60c5cb795a51e4eab006f7c602ffab577faa6ef392e9
  707,975 B; web
  14a1dc276f2e29a2b58cbb80ef2c249c4962c4d100fb413334b48ee56fcecf21
  1,350,273 B; ABSTRACT
  f7ca2fc4ce389639da072751dc890290de2871a666b9971281c3af3ec66b2827
  369 B. Core four SHA also recomputed = FINAL round4 values.
- Japanese frozen: text.md diff vs core touches only explanation
  lines; exercise stems/levels/keys identical to core except
  translation keys 137–140 (and type names); TO-FILL 5 verbatim
  (P1 M-1, P3 Kōhaku songs, P4 figure/ekiden/Emperor Cup); 150
  exercises (P1 10 / P2–P6 18 / P7 12 / P8 38; A2 48 / B1 75 /
  B2 27); MCQ A17/B17/C17, cloze A7/B6; model 152 chars.
- までに = `a más tardar` at every deadline site (Q19 note, P7
  clinic, P7 frame); no bare `antes de` anywhere. `hasta` only for
  duration/scope (Q24 lights, Q96 — see Ambiguity).
- First-time vs sequence: Q36 `7 debuts` (初めて 7組), Q4 `22.º
  título`, Q52 `95.ª edición`, Q31 A=42 with note `21 del equipo
  rojo + 21 del blanco; 2 especiales aparte` (Kōhaku 紅21+白21+2
  特別企画, key A correct).
- «…» + Japanese ink overlap fix holds: « remains only on Latin
  quotations («Touch», «Rikuryū» ×2, «Mi kanji de este año»); all
  Japanese quotations in the Spanish layer use 「…」 (22 strings
  per builder; spot-verified across P1/P3/P5/P7/P8 and on cards —
  no overlap, occlusion TEXTX 0).
- Q88 note `「嵐」: 45,473 votos` and Q126 note `Premio del M-1: 10
  millones de yenes` clean (no kanji-form residue, no glued
  `M-1Premio`).
- Glossed words all occur in their page text (P1–P7 gloss lists
  checked item by item); explanation layer fully Spanish.
- Dates/weekdays `date -d` Asia/Tokyo: Dec 14 Mon, 20 Sun, 21 Mon,
  22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 29 Tue,
  31 Thu; Jan 2 Sat, 3 Sun, 4 Mon, 10 Sun — all match print,
  incl. P8 chronicle Q113–120.
- Gates re-run: occlusion_audit (selftest OK) 0 flags, 0 new vs
  core; boxtitle_check 35 titles / 445 body lines, 0 DEFECT/OBSERVE/
  marginal; p8 compare CLEAN 150/150, keydiff=[137,138,139,140];
  freeze diff added CJK = 1×U+3000 only (adjudication above);
  scratch rebuild (copy outside edition dir) TOTAL 150, zero
  FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE / OPTION TOO
  WIDE / MATCH RIGHT WRAPS, 8/8 SVGs byte-identical to shipped;
  ja-core-checks golden PHRASE 1×8, kinsoku 0, TO-FILL 5, VOL.9
  present, VOL.8 0.
- PDFs: print and web both 8 pages, 1462.5×2025 pts; pdftotext
  print = web byte-identical, 53,276 B each (real text layer);
  pdffonts JP faces only (Noto Sans/Serif CJK JP) + Newsreader +
  UnifrakturMaguntia in both — no Simplified Chinese (SC) face;
  CJK↔Latin junctions show no negative gap on cards (spacing
  observation above only).
- 8 cards viewed full-size: no overflow, overlap, footer intrusion;
  images/credits match captions (microphone/Kelly Sikkema CC0,
  osechi/Ocdp CC0, Kiyomizu/HAGAT hOMSZE CC0, Tokyo Tower/Syced
  CC0); Spanish diacritics (á é í ó ú ñ ¡ ¿ ō) render correctly.
- ABSTRACT: one Spanish line, no ASCII double quotes, names M-1,
  「嵐」, solsticio, tarjetas de Año Nuevo, patinaje, Bondoro,
  precios, Kōhaku; A2–B2 and 150 ejercicios present; no facts
  beyond the issue.

Verdict stands NOT FINAL until issues 1–6 are fixed and a fresh full
independent round passes with zero issues (SOP §8).
