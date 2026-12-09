# Independent proofread round 2 — 2026-w51-ko-es (2026-12-08)

**Status: independent round 2, full SOP §8 round, fresh eyes. Korean core layer
already FINAL (core round 3, 0 issues); this round checks the Spanish
explanation layer, the layout it produces, and all mechanical gates re-run
from scratch.**

## 1. SHA verification (coordinator's build-2 values, re-measured)

| File | sha256 | Match |
|---|---|---|
| `Lucerna-VOL8-ko-es.pdf` (53,612,751 B) | `4e7f5a8a733c99eeeeaa34c3c14ca001a2a4640abef27a7b2ce0192769debda9` | YES |
| `Lucerna-VOL8-ko-es.web.pdf` (2,269,366 B) | `1816c5a9b534226325c7aa6330777be167ad7958291108c38ea9b44034a51502` | YES |
| `2026-w51-ko-es.text.md` (40,650 B) | `bb7073590fd22f03ac17bfc9fee9d92dee3ec8348320ab3475a89baed76a29d9` | YES |
| `ABSTRACT.txt` (390 B) | `816b83df49b7cff682baa1cee0a8a27305145605a28b65115ffbf0d25ab2f4a4` | YES |

Edition SVG sha256 re-measured after my runs: p1 `a4d3b497…`, p2 `068ad6f0…`,
p3 `13363923…`, p4 `e090f2e3…`, p5 `b367dcfa…`, p6 `b848b7e6…`, p7 `241ec273…`,
p8 `d965defa…` — all 8 byte-identical to the KIT's build-2 hashes. (Note: my
registry dump re-ran the edition content files and regenerated the SVGs
deterministically; hashes unchanged, PDFs never re-rendered.)

Reference edition `2026-w51-en-es/` exists and was consulted for the masthead
tagline pattern. No stale core copies in this edition dir.

## 2. Gates re-run (all my own runs, fresh scripts where noted)

- **freeze diff** (core-ko svg vs edition svg): added CJK total **1** (`중`,
  P7 only); added Latin strings 435 (Spanish layer); per-page CJK adds 0/0/0/
  0/0/0/1/0. Han chars (U+4E00–U+9FFF) in edition SVG text: **0**.
- **p8 extract**: 150/150 noted. **p8 compare**: CLEAN, missing=[], extra=0,
  keydiff=[137, 138, 139] (see §3.1).
- **occlusion audit**: selftest OK (all 6 planted classes fired, clean controls
  silent); **0 flags** on the edition, 0 on the core, 0 NEW vs core. NOTE: the
  builder's KIT command used `--selftest`, which runs ONLY the selftest and
  never audits the SVGs — their "0 flags" claim was vacuous. My run (no
  `--selftest`) is the real audit; result is genuinely 0 flags.
- **boxtitle**: 109 titles, 1061 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
  The 4 F1 fixes re-verified in place: P1 `En cifras`, P2 `Prevenir la gripe`,
  P5 `Juventud en cifras`, P6 `Economía` — all fit, no overhang on the cards.
- **spill sweep**: 56 boxes, 413 candidates, **0 SPILL** (all OBSERVE). Kinds:
  ABOVE 161 (worst −12.0 px, i.e. inside), SIDE 117, BELOW 135 — all OBSERVE
  verdicts, no candidate at/over any box edge. The 2 round-1 spills (P2 date
  strip, 8.76 px) are fixed: `18 dic.: fin de la vista previa` /
  `19 dic.: acto del Dongji` sit inside their boxes on the card.
- **text layer**: `pdftotext` print vs web **byte-identical, 53,296 B each**;
  print PDF has 8 pages.
- **check_core**: gloss 0 fails; P7 phrases **8/8 verbatim**; orphan 0; dates
  verified (see §4).
- **check_gloss**: 15 fails — all adjudicated, 0 real (see §3.6).
- **three-way** (own registry dump + clean fresh-process core dump):
  registry vs core **146/150** match (diffs only 137/138/139 + 150, all
  expected); printed P8 keys vs registry **150 parsed, 0 missing,
  0 mismatches**; notes differ 150/150 (all Spanish, expected); F5 compounds
  **24 checked, 0 split**.
- **P8 true last-line baseline** (re-measured, PDF span origins + SVG nodes,
  never flow cursor): last key span origin **y=1897.76 pt = 2530.35 px**
  (Q38 `22 — Solsticio de invierno, 22 de diciembre`), footer at y=2624 px.
  Gap **93.65 px** — clears the footer. Flow cursor end 2516 is NOT the last
  baseline; 2530.35 is. P8 min font **9.975 pt** (same as core).
  Correction to round 1: the round-1 report attributes 2530.35 to Q150; Q150's
  line is at y=2499.88 px. The number 2530.35 is right, the attribution was
  wrong. Not an edition defect.
- **D2 junctions** (own fresh script, same measurement principle):
  **1022 checked, 0 eaten spaces** (min gap −0.09 px, threshold −1.0);
  core control 1016, 0 eaten. P3 `보신각` x=265.4, P5 `김지웅의` x=227.7,
  shifts **+0.00** vs core.

## 3. Focus areas (re-judged, not taken at face value)

### 3.1 p8 keydiff=[137, 138, 139] — DESIGNED, verified from the core
Core keys are the Chinese translations; edition keys are the Spanish
translations of the same Korean stems (P8 §E):
- Q137: KO `12월 6일은 일요일이에요.` → ES `El 6 de diciembre es domingo.`
  (core ZH `12月6日是星期日。`) ✓
- Q138: KO `독감 의사환자 분율은 48.2명이에요.` → ES `La tasa de gripe es
  de 48.2.` (core ZH `流感疑似患者比例为48.2人。`) ✓
- Q139: KO `영화 두 편이 같은 날 개봉해요.` → ES `Las dos películas se
  estrenan el mismo día.` (core ZH `两部电影同一天上映。`) ✓
- Q140 key stays Korean in both (`토요일에는 가족과 동지 행사에 가요.`),
  Q150 is the translated open-exercise marker. All by design.

### 3.2 P8 baseline — confirmed (§2): true last baseline 2530.35/2540,
footer at 2624, gap 93.65 px. Clears the footer.

### 3.3 Freeze diff added CJK — only P7 +1 `중`, quotation correct
The only added CJK char is `중` in the P7 clinic note
`«중» se escribe separado.` — it quotes the Korean particle the clinic
corrects (`「15곳중에 7곳」 → 띄어 써요: '15곳 중에 7곳'`). Correct: `중`
in `15곳 중에 7곳` is a separate word. Core has no such note (core clinic
note is Korean-only). 0 Han chars in the edition.

### 3.4 P8 "por cada 1,000" denominators — 7 places, all correct
Exactly 7 lines: keys 121, 9, 11, 16, 25b, 146 use `48.2 por cada 1,000`;
key 21 uses `12.9 por cada 1,000`. Core notes say `每千人48.2人` /
`每千人12.9人` — same values, same per-1,000 denominator. Values unchanged
vs core. All other `1,000` occurrences on P8 are Korean core text
(`1,000명당`, `1,000억 원`, `1,000 wones`) — untouched.

### 3.5 D2 — confirmed (§2): 1022 junctions, 0 eaten spaces.

### 3.6 check_gloss 15 fails — all node-splitting artifacts, 0 real
Classes: instruction lines ×8 (`빈칸에 알맞은 말을 넣으세요` ×5,
`문장을 과거형으로 바꾸세요`, `말을 바른 순서로 놓아 문장을 만드세요`,
`문장이 맞으면 맞다`), wrap-split headwords ×7 (`방청 신청`, `선제 중단`,
`피해 규모`, `전년 동월`, `-기 전에`, `-은 후에`, `-는 바람에`). Each of
the 15 is present in its page's prose once whitespace is stripped across
text nodes. Full independent sweep of all 73 gloss headwords (same
whitespace-stripped test): **0 misses**. The `배출하다` item passes here
because the Spanish `Nota — ` gloss lines are no longer excluded from the
prose pool — a check artifact, not a content difference (noted in KIT).

### 3.7 Digit-value audit (core text.md vs edition text.md)
`difflib` over the two texts: 30 differing hunks contain digits; in 11 the
digit set differs — all are month-number → month-word translations
(`12月18日` → `18 de diciembre`, `12月19日` → `19 dic.`, `8版` →
`página 8`, etc.), no value changed. All other digit hunks have identical
digit sets. Spot arithmetic: 48.2/12.9 = 3.74 → `약 3.7배` ✓;
1,356/708 = 1.92 → `2배에 가까워요` ✓; 22승 8무 8패 = 74점 ✓;
25억 = 2,500 million → `2.500 millones` ✓; 1,216억 달러 = $12.16bn →
`121.600 millones` ✓; 825조 원 = 825 trillion → `825 billones de wones`
(ES `billón` = 10¹²) ✓; Dec 11 → Jan 31 inclusive = 52 days ✓;
`10点` (10 PM) → `22:00` ✓; model text 151 chars excl. spaces (194 incl.),
within the 150–200 prompt range either way ✓.

### 3.8 Dates / weekdays (all `date -d` verified)
2026-12-06 Sun, 12-07 Mon, 12-11 Fri, 12-14 Mon, 12-15 Tue, 12-16 Wed,
12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-22 Tue, 12-24 Thu, 12-25 Fri,
12-02 Wed, 12-03 Thu, 12-04 Fri, 12-05 Sat, 12-09 Wed, 12-12 Sat, 11-28 Sat,
11-29 Sun, 11-22 Sun, 11-25 Wed, 12-01 Tue, 12-08 Tue — every weekday claimed
in the edition matches the calendar. 2027-04-30 is a Thursday (no weekday
claimed).

## 4. Full read-through (all 555 text.md items + 8 cards)

- **Spanish layer read in full**: masthead `Un número cada semana`
  (= `매주`, cf. en-es sibling `Una vez por semana`) ✓; all box titles,
  gloss lines (`Nota — …`), instructions, P7 clinic/structure/letters notes,
  P8 key notes, footer, date strip, quiz instruction — spelling, agreement
  and facts checked against the Korean text. No Spanish error found.
- **All 150 keys verified**: p8 extract 150/150, printed-vs-registry
  0 mismatches, registry-vs-core only the 4 expected diffs.
- **Token-aware key-in-article check** (own definition: corpus = P1–P7
  article text from text.md, truncated per page at `Ejercicios` — P7 whole
  page, its exercises are inline; P8 stems + Answers excluded; per key at
  least one content token — Hangul run ≥2 chars after particle strip, or
  digit run — must occur in the corpus; Spanish keys 137–139 checked via
  their Korean stems): **129/150 direct hits; 3 FAILs + 18 NO-TOKEN
  adjudicated by hand, 0 ungrounded**:
  - FAIL Q90 (`121.600`): Spanish rendering of `1,216억 달러` — value in P6
    article ✓ (number-format artifact).
  - FAIL Q98 (`맞다`): judged statement `배터리 공급이 멈추면 자동차
    공장도 멈출 수 있어요` is verbatim in the P6 article ✓.
  - FAIL Q150 (`151`): model text verified 151 chars (excl. spaces); topic
    words (`스케이트장`, `독감`) in the articles ✓.
  - NO-TOKEN 18 (Q32, 48, 51, 88, 101, 102, 103, 104, 106, 108, 110, 112,
    124, 129, 130, 131, 132, 145): letter-only MC keys / single-morpheme
    grammar keys whose notes carry no Hangul/digit token. Each resolved to
    its stem's correct-option content and verified in the corpus, e.g. Q32
    `가능한 사랑` (P3), Q48/Q124 `이동경` (P4), Q51 `광주월드컵경기장` (P4),
    Q88 `전기차` (P6), Q101/Q103 `-(으)면` (P7 col. A2), Q102/Q108/Q110/Q112
    verbatim P7 column sentences, Q130 `운현궁 동지 행사` (P2/P3), Q131
    `두번째 시그널` (P1/P3), Q145 `스케이트장` (P3). Q129–Q132 are grounded
    in the P8 §C reading passage itself (their legitimate source text;
    `방학` occurs only there) — not in P1–P7 articles, by check design.
  - **Final key-in-article count: 150/150 grounded, 0 ungrounded.**
- **8 cards目检**: P1–P8 all viewed. No overflow, overlap, truncation, orphan
  line, wrong image, or footer intrusion. Photo captions match their images
  (battery cells, 1976 flu EM, Yongsan Christmas tree, 20th-c. US soccer
  team, 1893 Montreal hockey, Yongpyong ski slope). P7 attribution lines sit
  inside their boxes, tight to the quoted items. P4 TO-FILL placeholder
  (`승강 플레이오프 결과는 인쇄 시점에 채워요`) is inherited from the core
  and states no result — correct as a placeholder.
- **ABSTRACT.txt**: Spanish, single line, no ASCII quotes; facts match the
  issue (LG cyberattack + reopening, flu, year-end settlement, Seoul Plaza
  rink, two films same day, FC Seoul, year-end concerts, new songs);
  VOL.8, A2–B2, 150 exercises ✓.

## 5. Observations (NOT defects — inherited core layer, already FINAL)

1. Q130 option A `AAA를 봐요` is a junk distractor, inherited verbatim from
   the FINAL core. Core layer, not changeable at fan-out; noted only.
2. P6 Q87 option C wraps mid-option (`PBR 0.8배 / 미만 상장기업`) — layout
   is byte-identical in the FINAL core (same line, same y in both PDFs).
   Inherited, not a fan-out defect.
3. Round-1 report misattributes the last P8 baseline to Q150 (§2).
   Reporting slip only; edition unaffected.

## 6. Verdict

**Verdict: FINAL — 0 issues.**
