# Independent proofread round 2 — 2026-w51-ko-it

**Reader:** independent proofreader (round 2, fresh eyes; NOT the builder).
**Scope:** full read of `2026-w51-ko-it.text.md` (build 4, 1475 lines, 150 exercises),
all 8 cards (build-4 render), all mechanical gates re-run from scratch, own
three-way key verification (own SVG parser, own key-in-article checker —
neither builder script trusted or reused), own Italian-contamination scan,
dates/weekdays re-verified with `date -d`, solstice + Oscar dates checked
against external sources.
**Core:** `core-ko`, round-3 independent proofread FINAL (2026-12-07). Core not
modified. Korean layer verified byte-identical via freeze diff (below).

## 1. SHA re-verification (all four match the coordinator's build-4 SHAs)

| file | size | sha256 | match |
|---|---|---|---|
| `Lucerna-VOL8.pdf` (print) | 53,620,829 B | `8164b8af6190263966105f2fcd9234b01dbdebb5254c216c8f63dd8dfa20333a` | ✓ |
| `Lucerna-VOL8.web.pdf` | 2,263,370 B | `60504ddee70e27e96be90e3cbbad14ec344b33d3bcefbfca22de8d193d91ff86` | ✓ |
| `2026-w51-ko-it.text.md` | 55,163 B | `d1ec4760e95714661812b16f786286881dc0914011fbf8b31a0a287d5504756e` | ✓ |
| `ABSTRACT.txt` | 373 B | `e95c8093aaf95cec319b85a7fc17d15b8e4e08a5cf027cd8e49e6160b9628928` | ✓ |

## 2. Mechanical gates (all re-run by this proofreader)

- `freeze.py diff` core vs edition: **added Han 0 on all pages**; added CJK 25
  (p7 `중` ×1 — quoted in the P7 clinic Italian note; p8 ×24 Hangul fragments,
  all Korean words quoted inside Italian answer notes, e.g. `두번째 시그널` —
  adjudicated legitimate); added Latin strings 438 (Italian translation layer).
- `p8.py extract`: noted set **150/150**.
- `p8.py compare`: **CLEAN**, missing=[] extra_count=0 uncertain=[],
  keydiff=[137, 138, 139] (see §3.1).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent), **0 flags**.
- `boxtitle_check.py`: 109 titles, 1048 body lines, **0 DEFECT**, 0 OBSERVE,
  0 marginal.
- `spill_sweep.py`: 56 boxes, 410 candidates, **0 SPILL** (410 OBSERVE are
  informational near-miss listings).
- `pdftotext -layout` print vs web: **byte-identical**, 111,992 B.
- P8 answer min font (PyMuPDF, print PDF p8): **9.975pt** (same as core).

## 3. Focus areas (re-judged, not taken at face value)

### 3.1 p8 keydiff=[137,138,139] — legitimate translation keys ✓
My own SVG parse (below) reads the printed keys verbatim:
- Q137 printed `Il 6 dicembre è domenica.` = registry; core prints `12月6日是星期日。`
- Q138 printed `Il tasso di casi sospetti è 48,2.` = registry; core prints `流感疑似患者比例为48.2人。`
- Q139 printed `Due film escono lo stesso giorno.` = registry; core prints `两部电影同一天上映。`
All three are correct Italian translations of the core keys, each pointing at
the right page (nn. 1/2/3). No other printed-vs-core key differs.

### 3.2 Three-way (b) — re-verified with my own SVG parser ✓
I parsed the P8 SVG `<text>` nodes directly (4 answer columns x≈88/538/989/1440,
answers block below the `Risposte` header at y=1302, raw concatenation
including space-only nodes; key = text before ` — `, `✓` for Q150).
- 150/150 answer lines parsed, none missing.
- Registry vs printed: **149/150**; the single mismatch is Q150 (see §3.3).
- Edition-printed vs core-printed keys differ ONLY at 137/138/139 (§3.1).
- (a) registry vs core: 146/150 identical; diffs are exactly 137/138/139
  (translations) + Q150 (open-task label, Italian vs Chinese wording).
- Note on method: the builder's original (b) script was indeed vacuous (it
  read the extract JSON's top level instead of its `keys` dict, parsing 0/150
  while reporting 150/150). My parser does not use `p8.py` output at all and
  cross-checks the parsed keys against the print-PDF text (Q79/81/82 sentence
  keys, Q136 `12월 18일에` spacing, Q140, Q150 all confirmed in the PDF).

### 3.3 Q150 prints "✓" — genuine core printing behaviour, not an error ✓
Printed Q150 is `✓` in BOTH edition and core P8 SVGs (raw:
`✓ Il testo modello è nella sezione H di questa pagina (151 caratteri)` /
core `✓ 范文见本版 H 区（151字）`), and in both print PDFs. The registry
holds the open-task label (`(Domanda aperta, vedi il testo modello)` /
core `(开放题，范文如下)`); the renderer prints a checkmark for the open
writing question in both. Same printed form as core — not a defect.

### 3.4 Two fixed Italian glosses — both correct ✓
- P3 `합류 unirsi` (core Chinese 加入 = to join): renders in the P3 Nota box
  `개장 apertura · 합류 unirsi · 논쟁 dibattito · 관람가 limite d'età.` ✓
- P4 `배출하다 schierare` (context `베스트11에 7명을 배출했어요` = fielded 7
  players): renders in the P4 Nota box `배출하다 schierare · 통산 in totale ·
  확정 conferma.` ✓
- Own Latin-word scan (530 distinct Latin words in the text.md): every word
  accounted for — Italian, proper titles (`Love Is Blind`, `Second Signal`,
  `MIDNIGHT EXPRESS`, `The Present`, `Chance Thanksgiving`, `Prankstar`,
  `NOISE IN BLUE`, `Christmas Tree`), photo credits (`Public domain`,
  `Bain News Service`), export preamble / `MATCH:` labels / `## Page Pn`
  headings (same template as en-it), and deliberate Italian loanwords
  (`featuring`, `top 11`, `record`, `shortlist`, `over 65`, `stop preventivo`).
  **No English contamination remains in any Italian string.**

### 3.5 P8 true last-line baseline — re-measured, claim confirmed ✓
- SVG text nodes: last content baseline **2518.176** (Q113's line, col 3;
  other columns end 2514.92 / 2513.42 / 2486.1 wrap). Footer `<line>` element
  confirmed at **y=2580.0**. Gap **61.824 SVG units**.
- Print PDF (PyMuPDF span origins): max content span origin **1888.63 pt =
  2518.177 SVG units** (Q113 line); everything above 1935 pt is footer text
  only. Gap 46.4 pt. Never measured from flow cursor or bbox-bottom.

### 3.6 D2 eaten spaces — re-measured, 0 found ✓
- Known spots verified with correct spacing in the print-PDF text:
  `서울광장, DDP, 보신각,`, `'Afterglow', 김지웅의`, `DAY6 스페셜`,
  `DAY6 콘서트는`.
- Systematic check: all 176 CJK↔Latin boundary phrases from the source;
  the 19 not found verbatim are all pdftotext `-layout` column splits (both
  words present with spacing, e.g. `한국 SF` split across columns,
  `비FA` / `다년계약도` on adjacent lines).
- 51 raw Latin–Hangul adjacencies in the PDF text are all legitimate
  mixed-script proper nouns (`LG에너지솔루션`, `K리그`, `FC서울`, `tvN은`,
  `MVP는`, `KIA와`, `대구FC에` …) — no space belongs there.
- The 3 `.C` hits are `23.Completa` / `81.Costruisci` / `96.Completa` —
  pdftotext joining the exercise number and its type label in the layout
  extraction; the cards show a visible space (`A2 23. Completa`).

### 3.7 Key-in-article — own token-aware check ✓
Method: key content tokens must appear in the prose of the exercise's own
page (Traduci keys checked against the page named in the note, pp. 1/2/3);
`EXERCISE:`/`MATCH:` lines and the Answers section excluded; bare stems
(`면`, `기 전에`, `바람에`) and letter / true-false / open keys excluded;
numbers matched by regex on raw prose (thousands comma, Italian decimal
comma normalised).
- **54/58 keys found directly in own-page prose.**
- Remaining 4 are tokens supplied by the exercise stems themselves
  (Q133 `저는`, Q134 `우리는`, Q135 `드라마를`, Q136 `학생은` — all present
  in the fragment lists the learner is given).
- **Residual failures: 0. Real count: 58/58 accounted for.**

## 4. Full read (all 150 keys verified numerically)

- Every answer re-checked against its article: Q1–150 all correct
  (incl. 48.2 / 110.4 / 1,356 / 75% / 825조 → `825 bilioni di won` /
  1,216억 달러 → `121,6 mld di dollari` / 25억 원 → `2,5 mld di won` /
  27,477 / 74점 / 13골 13도움 / 44팀 / 30주년 / 52일 / 150분 / 300명 /
  1,000원; Q57–60 past forms; Q133–136 word order; Q137–140 translations;
  matching sets Q25–28 / 43–46 / 61–64 / 141–144 all cross-checked letter by
  letter against the option order).
- Q68 (`적발` 11월 29일, not the 12월 2일 warrant) and Q99 (law applies from
  Jan 2028) and Q106/Q108 (`-은 후에` / `-기 전에` usage) all correct.
- All weekday claims verified with `date -d` (TZ Asia/Seoul): Dec 6 Sun,
  Dec 7 Mon, Dec 8 Tue, Dec 11 Fri, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed,
  Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri,
  Nov 28 Sat, Nov 29 Sun, Dec 9 Wed, Dec 12 Sat — every weekday printed in
  the paper matches.
- Solstice: `12월 22일 화요일 오전 5시 50분` verified against USNO / Royal
  Observatory Greenwich (Dec 21, 20:50 UTC = Dec 22, 05:50 KST) ✓.
- Oscar shortlist: `현지시간 12월 15일`, 15 films — verified against the
  Academy calendar (shortlists Tue 15 Dec 2026, 15-title International
  Feature shortlist) ✓.
- P7 golden sentences 8/8 verbatim from this issue's articles, page refs
  correct (1/2/2/3/3/4/5/6면).
- P7 clinic (`중` spacing, `을`/`은` final-consonant, `열리다`), frame
  (`~아야/어야 해요`), letters (editor's example + `Lettera d'esempio della
  redazione, non vera.` + VOL.9 carry-over note) all correct Italian and
  faithful to the core; no invented reader letter.
- Model text 151 chars (excluding spaces), byte-identical to core.
- ABSTRACT.txt: Italian, single line, no ASCII double quotes, real topics
  (LG attack, flu 48.2, Second Signal 4–5, two films Dec 16, FC Seoul title,
  year-end concerts), VOL.8, A2–B2, 150 exercises ✓.
- 0 Han characters in the edition text.md and in the print-PDF text.
  Box-title Italian coverage matches the core's Chinese coverage exactly:
  titles with no Chinese subtitle in the core (`12월 새 노래 달력`,
  `K리그 달력`, `크리스마스 달력`, `이번 주 달력`) correctly have none in
  Italian either.
- `컴백` (P8 §F matching) is a core exercise word, inherited verbatim
  (present in core text.md); correct K-pop usage for the new-songs page.
- Shared-library Han chars in `svglib.py` (20) / `textmd.py` (11) are
  identical Chinese code comments present in core-ko and en-it too — not
  stale core copies. No other stale core material in the edition dir.

## 5. Cards — all 8 viewed

P1 battery cells · P2 flu-virus EM · P3 Christmas lights (Yeouido church) ·
P4 1900s US football team · P5 (no photo; concert/text page) · P6 table +
numbers boxes · P7 1893 Montreal hockey · P8 Yongpyong ski slope. No
overflow, overlap, truncation, orphan, wrong image, or footer intrusion on
any page. Footers `Pagina N di 8` on all pages. P7 shortened frame title
`이번 주의 틀　La struttura` fits inside its box. P8 answers end well above
the footer; Q150 `✓` renders. The P1 drop cap is the article's first
character (`1` of `12월`), by design.

## 6. Open item (inherited, NOT a defect)

- **TO-FILL #1 — relegation playoff result (Dec 9/12).** The core prints the
  placeholder `승강 플레이오프 결과는 인쇄 시점에 채워요` on P4; the result
  was not yet known at build time. Inherited verbatim from the round-3 FINAL
  core; coordinator decision on fill timing pending (already disclosed in
  KIT/FIX-LOG). Not counted as a defect of this edition.

## 7. Notes for the coordinator

- The builder's original `three_way_check.py` (b) check was vacuous as
  reported (parsed 0/150 keys while claiming 150/150); my independent
  re-verification with a from-scratch SVG parser gives the genuine result:
  149/150, sole mismatch Q150 `✓`, which is the core's own printing
  behaviour. The builder's `three_way_b_fix.py` result is consistent with
  mine, but I did not rely on it.
- News claims other than the calendar/astronomical ones verified above
  (weekdays, solstice, Oscar date) are inherited verbatim from the round-3
  FINAL core and were not re-litigated; freeze diff proves the Korean layer
  is byte-identical to that core.
- Scratch + scripts for this round:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-it-r2-dec08/`
  (`three_way_r2.py`, `p8_keys_r2.py`, `key_in_article_r2.py`,
  `p8_baseline_r2.py`, gate JSONs, print/web text).

**Verdict: FINAL — 0 issues.**
