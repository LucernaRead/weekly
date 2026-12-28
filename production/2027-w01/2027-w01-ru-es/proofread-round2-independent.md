FINAL — 2027-w01-ru-es (VOL.11) independent proofread round 2: whole round, zero issues.

## Scope
- SOP (`weekly-direct/SOP.md`) and proofreader brief read in full; WEEKLY-KIT,
  builder round-1 self-check, SYNC-LOG, `trend-ru.md`, W53 promise entry for ru.
- Full read of all visible text in `2027-w01-ru-es.text.md` (922 lines):
  Russian core layer + Spanish explanation layer, all 150 exercises and all
  150 printed answers with Spanish notes, ABSTRACT.txt.
- All 8 cards viewed in full (p1–p8): no overflow, overlap, footer intrusion;
  photos match Spanish captions/credits (P1 St Basil's, P2 Bolotnaya rink
  pavilion, both Retired electrician CC0; P7/P8 Morozko, Ivan Bilibin 1932,
  public domain, Wikimedia Commons).
- No files modified except this report; no publish, no git. Rebuild ran only
  in scratch copy `hidden_files/w01/scratch-proof-ru-es/build/`.

## Verification
- Four SHA re-computed, all match assignment and KIT: text
  `7f908a9c3e8f56c7c460280c4199363b4488cbfdfc46b2bbf84d27ce9c044031` (67,601 B);
  print `52e4bf1a781dc15425c6c9ec3fd58565ad7cb5ea4ee5b8f3994d2fd381e5471b`
  (568,898 B, 8 pp); web
  `593656cdfdaa4e27f103d064db501c5128fbd2ef17f1f43da2086375cfc16125`
  (594,554 B, 8 pp); ABSTRACT
  `7ee32342b14df32eb3907c5382ab8128eeb1d31f45a8e6652b9623dd25dfd00e` (587 B,
  Spanish, one line, no ASCII double quotes, «150 ejercicios hechos a partir
  de los temas de esta semana»). Core text SHA
  `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e` re-verified.
- Spanish layer: native, accents correct (Vólogda, Bolótnaya, Vasílievski,
  koliadki, página); no residual Russian explanation (`Пояснение` 0 hits),
  no internal-semantics strings; gloss headwords all occur in the body;
  qualifiers preserved (`a partir de los seis años` Q30, `desde 350 rublos`
  Q49/Q53, `hasta las 03:00` Q52, `hasta el 10 de enero` Q146,
  `todavía no es un hecho` for запланировано, federal-figures line P6,
  reader-letter disclosure P7). Badge `TEXTO EN RUSO　EXPLICACIONES EN
  ESPAÑOL` and footer `Página N de 8` / `SEMANARIO RUSO VOL.11` on all pages.
- Answers 1–150 re-checked against stems, body, tables and chart: numbering
  continuous, by page 10/18/18/18/18/18/12/38, levels A2 41 / B1 84 / B2 25;
  matching letters verified on the cards (25–28 c/b/d/a, 39–42 b/a/d/c,
  57–60 b/c/d/a, 75–78 b/d/a/c, 141–144 b/a/d/c); model text 81 words;
  golden phrases 8 verbatim from this issue with Spanish gloss + Página N.
- Facts/dates vs trend file and calendar (`date -d`, Europe/Moscow):
  2027-01-04 Mon … 01-07 Thu (Рождество), 01-09 Sat (Vologda closing),
  01-10 Sun, 01-11 Mon, 01-14 Thu — all weekday mentions agree, incl. P8
  reading/model (Wed 6 Jan). Arithmetic: 28,935 − 27,093 = 1,842 (+6.8%);
  January 15 workdays + 16 days off = 31; chart values match body.
  W53 promises fulfilled: Рождество 7 Jan, Vologda closing 9 Jan, holidays
  to 10 Jan, return 11 Jan, Старый Новый год 14 Jan preview, skating and
  games/«Алиса» reader solicitations carried with editorial-example disclosure.
- TO-FILL ×6, verbatim as KIT list (P2 transport, P3 box office, P4 scores
  ×3 places + weather/ice), none filled, none extra.

## Mechanical gates (re-run independently)
- Scratch rebuild `run.py`: rc 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE;
  8/8 rebuilt SVGs byte-identical to edition SVGs.
- `check_core.py`: golden 8, BAD 0, gloss fails 0, orphan [], collisions 0.
- `occlusion_audit.py svg`: selftest OK, **0 flags**.
- `boxtitle_check.py`: 76 titles, 794 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- `spill_sweep.py`: 34 boxes, **0 SPILL** (170 candidates/OBSERVE on re-run).
- `p8.py compare` vs core: **CLEAN**, missing=[] extra_count=0 uncertain=[]
  keydiff=[] (150/150 both).
- `freeze.py diff` core-vs-edition: added CJK only U+3000 ×47; added Latin
  465 strings = Spanish explanation layer.
- `pdftotext`: print = web byte-identical (61,892 B each, cmp clean);
  TO-FILL ×6 in extracted text; fonts all embedded.

## Verdict
FINAL. Zero issues in this whole independent round.
