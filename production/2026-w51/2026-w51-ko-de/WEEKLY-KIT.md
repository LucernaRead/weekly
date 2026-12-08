# WEEKLY KIT — The Lucerna Korean Weekly, VOL.8 (2026-W51, 14–20 Dec 2026)

Fan-out edition (target=ko, reader=de). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-08 by the W51 fanout-ko-de-dec08 builder. No commit, no push
in this task. Korean body text, numbers, facts and answer keys are frozen
from the core — only the explanation layer was written in German (glosses,
notes, furniture, answer notes, section instructions, captions). TO-FILL
items are kept verbatim.

## Spec

- Masthead: VOL.8, week of December 14 to December 20, 2026. Frontmatter
  vol = 8 (production/volumes.json, VOL.8 already allocated for 2026-W51).
- Structure (SOP §4): P1 lead + hot list + contents + briefs; P2 life;
  P3 culture; P4 sports; P5 youth; P6 deep-read + charts; P7 language
  column (3 levels) + error clinic + sentence pattern + reader corner +
  quote of the week (from this issue's own articles) + next-issue preview;
  P8 assessment + writing + all answers.
- Exercises: 150 total; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38;
  by level A2 50 / B1 73 / B2 27; by type (German labels): Satz
  vervollständigen 48, Mehrfachauswahl 52, Wörter zuordnen 16,
  Umschreiben 4, Sätze bilden 8, Richtig oder falsch 4, Lückentext 13,
  Übersetzen 4, Schreiben 1. Unified registry numbering 1–150;
  P8 answers registry-generated. MCQ key distribution (n=52): A27 / B22 /
  C3 (unchanged from core — see Notes).
- P8 model text: 151 characters ("12월 18일 금요일, 나의 하루").
- P8 answers minimum font: 9.975pt (13.3 SVG units; 275 spans in the
  keys area on P8; whole-doc minimum also 9.975pt).
- P8 true last-line baseline: 2514.9 SVG units (1886.19pt), measured
  from the print PDF span origins (not the flow cursor 2351, not a bbox
  bottom) — identical to the core's 2514.9 units. Footer rule ~2580,
  footer text 2624 units.
- Reader language: German (de). Explanations fully in German; abstract
  = practice framing, in German. Pairing badge visible on masthead
  ("KOREANISCHER TEXT — DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR
  DEUTSCHSPRACHIGE LESER").

## Contents

Same as the core (target content byte-identical — see "Target identity"
below). P1 LG Energy Solution cyberattack (confirmed Dec 6, 15 plants,
7 restarted Dec 7), flu suspected-patient rate 48.2 per 1,000, Zweites
Signal episodes 4–5, two films Dec 16, ice rink Dec 18, Oscar shortlist
Dec 15; P2 flu spreading (1,356 hospitalized, ages 7–12 highest at
110.4), year-end tax preview ends Dec 18, free flu shots until Apr 30,
2027; P3 Seoul Winter Festival Dec 11 – Jan 31 (52 days), ice rink opens
Dec 18, DDP, two films Dec 16, Zweites Signal, Jeon Do-yeon Blue Dragon
for "Mögliche Liebe", Dongji Dec 22; P4 FC Seoul first title in ten
years (74 points), MVP Lee Dong-gyeong (13 goals, 13 assists), KIA Kim
Tae-gun stays 3 years for 2.5 billion won, relegation playoff (TO-FILL);
P5 Jungkook "Love Is Blind" Dec 3, new songs Dec 14 ("Afterglow",
"NOISE IN BLUE"), year-end concerts Dec 18–20 (DAY6 "The Present",
Jaurim, Wave to Earth), SBS Gayo Daejeon Dec 24–25 (30th, 44 acts),
Hanyang cheating case, 2027 horoscopes; P6 deep read — what stops when
the battery stops, stock-price law (PBR 0.8), 2027 budget 825 trillion
won, November exports $121.6bn, drone-case appeal 23 years (first
instance 30); P7 grammar -(으)면 / -기 전에 / -은 후에 / -는 바람에,
error clinic, sentence pattern, reader letters (none received — example
continues, promise rolled to VOL.9), 8 quotes from this issue, NEXT WEEK
VOL.9 preview; P8 assessment 113–150 + writing + all answers.

## TO-FILL (1, open at press time, carried over verbatim from the core)

- T1 Relegation playoff result (1st leg Dec 9, 2nd leg Dec 12, Gwangju
  World Cup Stadium). Placeholder line on P4, in Korean, unchanged:
  "승강 플레이오프 결과는 인쇄 시점에 채워요".

## Target identity (fan-out proof)

- Registry vs core registry: 150/150 match on (page, level, key) except
  the four keys translated into the reader language by design (Q137–139
  E-section translation keys + Q150 open-question key, W50 ko-de
  precedent); keydiff=[137, 138, 139, 150] (export_text_fanout.py
  cross-check and three-way check (a)).
- P8 printed keys (p8.py extract on the rendered SVG): noted set
  150/150 (= core 150/150). p8.py compare vs core: CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138, 139] (informational — the translated
  E-section keys).
- Three-way check: (a) registry keys vs core 146/150, diffs only the
  four designed keys; (b) registry vs printed keys 150/150 (Q150 prints
  as "✓ <note>" by design); (c) key-in-article (first word) 7 checked,
  missing=[].
- freeze.py diff core vs edition: 463 added Latin strings, all German
  explanation-layer text (glosses, notes, captions, furniture, P8 key
  notes); removed strings are the Chinese originals of the same layer
  plus Korean words inside translated captions / furniture / gloss
  prefixes ("譯注｜…") / clinic lines / P8 notes and the page separators
  "— 제N면 —" → "— SEITE n —" (verified item by item — see scratch
  freeze-adjudication.txt). No article text, stem, headline or key
  removed. Added CJK characters: 37, all adjudicated — U+3000
  (ideographic space used as the furniture separator); P7 clinic quotes
  열 / 중 (the same Korean words, re-quoted: "»열리다« statt »열다«",
  "»중« braucht ein Leerzeichen."); P8 Korean match left terms
  ('두번째 시그널', 영화 두 편, 동지, 김태군, 이동경, 승강 2차전) and
  past-tense note forms (이기다 → 이겼어요, etc.) — the Korean printed
  terms, by design, not new target-language text.
- Source diff edition vs core (content*.py, bslib4.py, svglib.py, run.py,
  render.py): 666 changed lines, only types / notes / instructions /
  glosses / furniture / captions / paths changed; keys, stems, bodies,
  article text untouched. svglib.py change is only the _D5_READER line
  ("cjk" → "latin"); render.py change is only the BASE path.
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs re-hashed unchanged).

## Translation scope (German explanation layer)

- Exercise instructions, glosses (HINWEIS), key notes, captions (+
  credits: "사진:" → "Foto:", "자료 사진" → "Archivfoto"), P8 key
  notes, section instructions, masthead kicker and tagline, footer
  ("Seite {n} von 8"), "— SEITE {n} —" separators, type names:
  完成句子 → Satz vervollständigen, 单选 → Mehrfachauswahl,
  词汇配对 → Wörter zuordnen, 完形单选 → Lückentext, 造句 → Sätze
  bilden, 句型转换 → Umschreiben, 判断 → Richtig oder falsch,
  翻译 → Übersetzen, 写作 → Schreiben.
- Match-note left terms converted from the Chinese printed terms to the
  Korean printed left terms (e.g. 《第二个信号》= → '두번째 시그널'=,
  FC首尔= → FC서울=, 冬至= → 동지=, 两部电影= → 영화 두 편=).
- P7 quote translations, P7 clinic / frame / letter disclosures, P8
  answers header, E-section keys Q137–139 (W50 ko-de precedent), Q150
  key note ("Siehe Nr. 130").
- Kept in Korean (target layer, byte-identical): articles, headlines,
  exercise stems, P7 teaching paragraphs, example letter, model text,
  bylines, date line, P4 placeholder, Q140 key (already Korean) and
  Q140 body (Chinese sentence — core layer, stays).
- German quotes »…« used for quoted Korean words in glosses and clinic
  lines; verified visually on the cards (D2 spots P3 "DDP, 보신각", P5
  "'Afterglow', 김지웅의", P5 "DAY6 스페셜", P8 key Q81 "DAY6 콘서트는").

## Build / repro commands

Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py. NEVER edit the Python build sources with muse.write/edit —
they silently strip bracketed text and flatten indentation; use exec
Python replacements instead. Translation map: scratch map.json
(256 entries) + apply_map.py (verifies all counts in order, aborts
without writing on mismatch). Text export: scratch export_text_fanout.py.

```
cd production/2026-w51/2026-w51-ko-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
# render (memory + lock gated: free -m available >= 500 MB; claim the
# lock first — see scratch render_driver.sh; 5s tight polling, 360 attempts)
sh <scratch>/render_driver.sh
# web PDF — NOTE: first arg is the SVG DIRECTORY, not the print PDF
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Lucerna-VOL8.web.pdf
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-ko \
  --core-svg ../production/2026-w51/core-ko/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-ko/svg \
  --edition-svg svg/ --json <scratch>/freeze-diff.json
./venv/bin/python p8.py extract --p8 svg/p8-siheom.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w51/core-ko/svg/p8-siheom.svg \
  --edition-p8 svg/p8-siheom.svg --total 150
./venv/bin/python occlusion_audit.py svg/
./venv/bin/python boxtitle_check.py . --json-dir <scratch>
./venv/bin/python spill_sweep.py . --json-dir <scratch>
pdftotext Lucerna-VOL8.pdf print.txt
pdftotext Lucerna-VOL8.web.pdf web.txt   # must be byte-identical
```

## Measurements (final build 4, 2026-12-08 20:46 UTC — title shortenings; see FIX-LOG.md)

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
  TOTAL 150; MODEL 151 chars. Flow ends: P1-headline 1761/1828;
  P1-weekend 2094/2290; P1-quiz 2491/2540; P2-feature col 2 y=1000/1540;
  P2-ex 2342/2580; P3-feature 1111/1560; P3-ex 2234/2580; P4-feature
  957/1180; P4-ex 2053/2580; P5-feature 1144/1560; P5-ex 2225/2580;
  P6-feature 1016/1180; P6-ex 2282/2580; P7-a2 1086/1560; P7-b1
  1145/1560; P7-b2 1145/1560 (35px clearance above photo at 1180, same
  as core); P7 col3 1718.32 (identical to core), teaser ends 2460.32
  (footer rule ~2580); P8-ex 531/1252; P8-keys 2351/2540 (flow cursor;
  true last-line baseline 2514.9 units, identical to core).
- Print PDF: 54,000,066 bytes,
  sha256 6679311df72374dc2ce4caf0ba8dcbdbc6e0f6cbca838be12490cbe91097723d
  (large mostly base64 images — normal for this pipeline; only the web
  PDF goes to the repo).
- Web PDF: 2,260,918 bytes (< 7 MB),
  sha256 0bf621f968be37937fa51c81f9831dc989a1fd33a3913d8371c4d383cc02860c
- pdftotext print vs web: byte-identical, 51,931 bytes (raw),
  51,931 bytes (-layout).
- text.md: 55,055 bytes; registry keydiff vs core [137, 138, 139, 150].
  sha256 69c9f1db3d162e7f901b73d01f18cea45a02068638d313726e685a6e04caf08a
- ABSTRACT.txt: 500 bytes (German).
  sha256 20f2ad6a78956bb18158dfa23cc2b431bde9fc34a4895698f6882cc810f1bb27
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact.
- freeze.py diff core vs edition: see "Target identity" above.
- p8.py extract: noted set 150/150 (= core 150); compare vs core: CLEAN,
  missing=[], extra_count=0, keydiff=[137, 138, 139].
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 109 titles, 1048 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 56 boxes, 411 candidates, 0 SPILL, 411 OBSERVE.
- Font minima (PyMuPDF, print PDF): p1 11.625, p2 11.625, p3 11.625,
  p4 11.625, p5 12.75, p6 12.75, p7 11.625, p8 9.975 pt — whole-doc
  minimum 9.975pt, above the 9.75pt floor.
- Three-way check: (a) registry keys vs core 146/150 (diffs only the
  four designed keys); (b) registry vs printed keys 150/150; (c)
  key-in-article 7 checked, missing=[].
- D2 re-verification: P3 "DDP, 보신각", P5 "'Afterglow', 김지웅의",
  P5 "DAY6 스페셜", P8 key Q81 "DAY6 콘서트는" — all four crop-verified
  on the rendered cards: clean CJK↔Latin boundaries, correct spacing,
  no overlap. (Note: the "DAY6 스페셜" spot is on P5, not P6 — the
  concerts article is the P5 feature; P6 is the LG battery deep read.)
- All 8 cards visually checked (open and look): masthead/kicker fit,
  German notes/glosses/captions, no overflow/overlap/truncation/orphan/
  wrong image/footer intrusion, P7 attributions in-column and tight to
  the quotes, P8 keys end above the footer rule, P1 "Wochenzahlen" and
  "In dieser Ausgabe" boxes intact, P8 ski photo caption on two lines.

## Proofread record

- Round 1 (builder self-pass, 2026-12-08): full self-proofread on the
  rendered product — see proofread-round1-self.md. Conclusion: CLEAN.
  Defects found and fixed during the build: (1) P8-keys overflow in
  build 1 (ended y=2569, 29px past the bottom) — 14 German notes
  shortened to one line each; (2) P7 teaser crossed the footer in build
  1 (col3 ended 1860.84, teaser ended 2602.84) — clinic/frame/letter
  lines shortened; (3) 6 German box titles overflowed their boxes in
  build 3 (up to +87.2px) — titles shortened (see FIX-LOG.md). No
  defects remain open. NOT FINAL — independent proofreading still to
  come.
- Core: round-3 FINAL, 0 issues (independent proofread 2026-12-07,
  proofread-round3.md in core-ko). Core layer byte-identical in this
  edition (see "Target identity").

## Notes / incidents

- Map-regeneration incident (2026-12-08, build 2): after build 1,
  gen_map.py was re-run to add the P7/P8 shortenings, but it simulated
  counts against the edition dir (already translated) instead of the
  core, so the regenerated map.json carried expected count 0 for all
  256 pairs and the second apply was a complete no-op — build 2 came
  out byte-identical to build 1 (P8-keys still 2569, P7 unchanged).
  Fixed by pointing gen_map.py's simulation at core-ko, regenerating
  (256 pairs, zero-count []), recreating the edition dir from a fresh
  core copy (build-1 sources preserved at
  scratch/backup-build1-ko-de-dec08), and re-applying. Build 3 then
  showed the fixes landing (P7 col3 1718.32, P8-keys 2351). Lesson:
  a map regenerated after translation must simulate against the
  pristine core, never the edition dir; a rebuild whose flow numbers
  are unchanged from the previous build is a red flag, not a pass.
- Render lock: heavy contention on 2026-12-08 evening (many fan-out
  builders rendering at once). 120s polling missed the lock 3 times;
  switched to 5s tight polling per the 2026-11-17 lesson — claimed
  after 312 attempts in the second run. One earlier driver run died
  in a runtime restart while polling (no lock held, no render done);
  restarted cleanly. Lock discipline kept throughout: never touched
  another holder's lock; one orphaned lock (holder pid dead, its render
  complete) was left alone and the next agent claimed it.
- MCQ key distribution (n=52): A27 / B22 / C3 — skewed toward A/B,
  inherited unchanged from the core (keys byte-identical except the
  four designed E-section keys). Not changed: a fan-out must not alter
  answer keys.
- W50 promises (ko): ice rink opens Dec 18 (P1/P3/P5), two films Dec 16
  (P1/P3), SBS Gayo Daejeon Dec 24–25 preview only (P5 box + teaser —
  no result, it has not happened yet), Christmas (P3 tree photo + P5),
  reader letters / best P8 writing (P7 Leserecke disclosure — none
  received, example continues, promise rolled to VOL.9). All covered.

## Files

- content12.py, content34.py, content56.py, content7.py, content8.py,
  bslib4.py, svglib.py, run.py, render.py, dump_reg.py (build sources)
- Lucerna-VOL8.pdf (print PDF, 54,000,066 bytes — reproducible
  intermediate, NOT for the repo)
- Lucerna-VOL8.web.pdf (web PDF, 2,260,918 bytes — the repo file)
- 2026-w51-ko-de.text.md (55,055 bytes)
- ABSTRACT.txt (500 bytes, German)
- WEEKLY-KIT.md (this file)
- FIX-LOG.md
- proofread-round1-self.md
- svg/ (8 page SVGs, reproducible intermediate), cards/ (8 PNG cards,
  reproducible intermediate)
