# Independent proofread, round 2 — 2026-W51 ko-de (target=ko, native=de, VOL.8, 14–20 Dec 2026)

- **Proofreader:** independent (did not build or fix this edition)
- **Date:** 2026-12-08
- **Artifacts checked (build 4):** print PDF `Lucerna-VOL8.pdf`, web PDF `Lucerna-VOL8.web.pdf`,
  `2026-w51-ko-de.text.md`, `ABSTRACT.txt`, `svg/*.svg`, `cards/*.png` (all 8 pages visually inspected).
  Core: `core-ko` (round-3 FINAL). Reference same-native edition: `2026-w51-en-de` (exists, checked for
  German furniture consistency).
- **Method:** full text.md read end-to-end (all 548+ lines, all German strings); all 150 keys re-verified
  numerically against registries I dumped myself (edition + core) and against the printed P8;
  token-aware key-in-article check over all 150 keys (not the builder's 7); all printed weekdays
  re-checked with `date -d` (Asia/Seoul); model text counted by hand; all gates re-run by me with the
  venv python (twice — before and after my own registry re-dump, identical results); all 8 cards opened
  and read; freeze diff adjudicated item by item (removed-string audit + token-multiset diff of the
  two text.md exports); spill OBSERVE candidates adjudicated by distance; P8 baseline measured from
  print-PDF span origins; D2 spots re-measured from SVG node positions + card crops. Nothing taken on
  trust from the builder's self-pass or KIT.

## SHA verification (brief values — all match)

| File | SHA-256 | Size | Result |
|---|---|---|---|
| `Lucerna-VOL8.pdf` (print, never enters repo) | `6679311df72374dc2ce4caf0ba8dcbdbc6e0f6cbca838be12490cbe91097723d` | 54,000,066 B | ✓ match |
| `Lucerna-VOL8.web.pdf` | `0bf621f968be37937fa51c81f9831dc989a1fd33a3913d8371c4d383cc02860c` | 2,260,918 B | ✓ match |
| `2026-w51-ko-de.text.md` | `69c9f1db3d162e7f901b73d01f18cea45a02068638d313726e685a6e04caf08a` | 55,055 B | ✓ match |
| `ABSTRACT.txt` | `20f2ad6a78956bb18158dfa23cc2b431bde9fc34a4895698f6882cc810f1bb27` | 500 B | ✓ match |

Re-verified again at the end of this round (after my registry re-dumps): all four SHAs unchanged.

## Gates — all re-run by me

- `freeze.py baseline` (core self-reproduction): **8/8 byte-identical**; core integrity intact
  (shipped core SVGs unchanged; core SVG SHAs match the core round-3 values, e.g. p1 `4e7d08a03c43`,
  p8 `383464e8d621`).
- `freeze.py diff` core vs edition: **463 added Latin strings, 37 added CJK characters** — exactly the
  KIT's numbers. Adjudicated: added CJK = 13× U+3000 (furniture separator) + P7 `열`/`중` (clinic
  re-quotes) + 22 chars of P8 Korean match left terms / past-tense note forms — all by design.
  Removed strings audited two ways: (1) all 30 removed Hangul-only fragments (len ≥ 3) not present in
  the edition SVG are caption/tagline/kicker text translated to German by design (P1 battery caption,
  P2 flu-photo caption, P3 Christmas caption, P4 football caption, P7 hockey caption, P8 ski caption,
  masthead tagline, kicker fragments); (2) token-multiset diff of core vs edition text.md: only-core
  tokens are exactly those captions + tagline + `사진`/`자료` → `Foto:`/`Archivfoto` + `면` separators
  → `SEITE` + title-line `두번째 시그널` → German kicker. **No article text, stem, headline or key
  removed.**
- `p8.py extract`: noted set **150/150**. `p8.py compare` vs core: **CLEAN, missing=[], extra_count=0,
  keydiff=[137, 138, 139]** (informational — the designed E-section translation keys).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: 109 titles, 1048 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (the six
  build-3 title overflows are fixed; all six short titles confirmed on the cards).
- `spill_sweep.py`: 56 boxes, 411 candidates, **0 SPILL, 411 OBSERVE**. OBSERVE adjudicated by distance:
  ABOVE gaps 12.0–59.7 px, BELOW gaps 26.0–56.0 px, SIDE gaps 18.0–59.3 px — every candidate is a clear
  gap; none touches or crosses a box edge. **No real spill.**
- `pdftotext` print vs web: **byte-identical** (51,931 B raw and `-layout`).
- Font minima (PyMuPDF, print PDF): p1–p4 11.625, p5–p6 12.75, p7 11.625, p8 9.975 pt —
  whole-doc minimum **9.975 pt**, above the 9.75 pt floor.
- P8 true last-line baseline (print-PDF span origins, not flow cursor, not bbox): **2514.9 SVG units
  (1886.19 pt)**, footer rule ~2580 units → **65.1 units clearance**; identical to the core's 2514.9.
  (Flow cursor 2351 matches the KIT as well.)
- Registry re-dumped by me (fresh `dump_reg.py` run on the build-4 sources): **150 exercises**,
  by page 10/18/18/18/18/18/12/38, A2 50 / B1 73 / B2 27, model **151 chars**; run.py flow ends
  reproduce the KIT build-4 values exactly (P8-keys 2351, P7 col3 1718.32, teaser 2460.32, zero
  FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE). P8 SVG sha256 `f12ff7ee…` matches the
  builder's build-4 claim — the registry still matches the shipped build.
- Core registry re-dumped by me the same way: 150, same page/level distribution, model 151 chars.

## Three-way check (re-run by me)

- **(a) Registry keys vs core: 146/150.** Diffs only the four designed keys, each verified by design:
  - Q137 `12月6日是星期日。` → `Der 6. Dezember ist ein Sonntag.` — correct German; Dec 6, 2026 is
    a Sunday (`date -d`, Asia/Seoul). Note `Siehe Seite 1` points at the P1 lead. ✓
  - Q138 `流感疑似患者比例为48.2人。` → `Die Grippe-Verdachtsrate beträgt 48,2.` — correct; note
    `Siehe Seite 2`. ✓
  - Q139 `两部电影同一天上映。` → `Zwei Filme starten am selben Tag.` — correct; note `Siehe Seite 3`. ✓
  - Q150 `(开放题，范文如下)` → `(Offene Aufgabe, Modelltext unten)`; note translated; model text
    byte-identical to core (151 chars, counted by hand from the printed text: 151 without spaces,
    194 with spaces). Prints on P8 as `150. ✓ Modelltext in Abschnitt H auf dieser Seite (151 Zeichen)`. ✓
  - Q140 key is Korean in both (`토요일에는 가족과 동지 행사에 가요.`, note `Siehe Nr. 130`): Q130 is
    the Saturday Dongji event, which matches the Q140 sentence; the `가족과` element comes from the
    Chinese stem (`我周六和家人一起去冬至活动。`, the sanctioned core-layer stem, the only Chinese in
    the edition print text). ✓
- **(b) Registry vs printed P8 keys: 150/150.** Registry = text.md Answers section (150/150, key +
  level + type + note all match) = printed P8 keys (verified from `pdftotext -layout`: Q15, Q137–140,
  Q150 all present with exactly the registry keys; the 4 apparent gaps in my first layout parse were
  column-split artifacts of my parser, resolved by direct grep).
- **(c) Key-in-article (full, token-aware, all 150 keys — not the builder's 7): 150/150 supported.**
  - Numeric fill-ins / Lückentext numbers: all present verbatim in the article text of their page
    (incl. `1,356`, `110.4`, `48.2`, `12.9`, `708`, `1000` as `1,000원`).
  - MCQ 52/52: 47 correct options verbatim in article text; 4 token-level OK (compressed options:
    Q69 `12월 24~25일`, Q85 `순차 재가동 준비 중`, Q106 `스케이트장이 문을 연 후에 가요`,
    Q112 `독감이 퍼지는 바람에 마스크를 써요` — all factually correct paraphrases); Q30 key B
    `월·화` verified manually (Mon/Tue 22:00 in the P3 article).
  - Match 16/16: all left terms in article text; all right-side facts supported by article text.
    (One left term, P8-F `컴백`, does not occur verbatim in the P5 article — it is a core-inherited
    vocab-list word for the new-songs theme, its gloss `새 노래가 나오는 일이에요` is factually
    supported, and the key mapping `컴백=c` is identical to the core. Not a defect — see Observations.)
  - Sentence keys Q57–60 (past tense), Q79–82, Q133–136 (word order): exact strings are grammatical
    transformations of article sentences, not verbatim article lines — every content word is attested
    in the article (e.g. Q57 `서울이 대전을 이겼어요` ← `FC서울이 … 대전하나시티즌을 4대 1로 이겼어요`;
    Q81 `DAY6 콘서트는 KSPO 돔에서 열려요` ← `DAY6 스페셜 콘서트 'The Present'는 KSPO 돔에서…`;
    Q136 `학생은 12월 18일에 스케이트장을 타요` ← Friday Dec 18 + rink opening, consistent with the
    P8-C passage). All correct.
  - Judgments Q97–100 verified by hand: Q97 `틀리다` (only 7 of 15 restarted) ✓; Q98 `맞다` ✓;
    Q99 `맞다` (law applies from Jan 2028) ✓; Q100 `틀리다` (23 < 30) ✓.
  - Particle fill-ins Q101/103 `면`, Q105/107 `기 전에`, Q109/111 `바람에`, Q70 `정국`: all attested
    in the P7 teaching text / P5 article. ✓

## Facts re-verified

- Weekdays (`date -d`, Asia/Seoul): Dec 2 Wed, Dec 3 Thu, Dec 4 Fri, Dec 6 Sun, Dec 7 Mon, Dec 8 Tue,
  Dec 9 Wed, Dec 11 Fri, Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat,
  Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Nov 28 Sat, Nov 29 Sun — **all match the printed
  weekday claims**.
- P7 quotes (8): German translations checked against the Korean originals and the articles — all
  correct, page refs (S. 1–6) all correct. `Die Eisbahn am Seoul Plaza öffnet Freitag, 18. Dezember.`
  is correct (Dec 18, 2026 is a Friday).
- P7 clinic / frame / letter lines: all correct German, all one line as built; letter disclosure is
  honest (editor's example, no real letter, promise rolled to VOL.9).
- ABSTRACT (500 B, German, single line, no ASCII double quotes): every fact in it is in the issue
  (LG attack, 7 of 15 plants, flu rate 48.2, Signal episodes 4–5, Avengers: Doomsday + Dune Part 3
  same day, FC Seoul champions after ten years, rink, 150 exercises A2–B2, German explanations,
  answers on page 8). ✓
- TO-FILL T1 (relegation playoff result): placeholder line present verbatim on P4
  (`승강 플레이오프 결과는 인쇄 시점에 채워요`); no playoff result stated anywhere as fact. ✓
- German furniture matches the published `en-de` reference (`Antworten auf Seite 8`,
  `Die Aufgaben sind nach Nummern geordnet`, `Seite {n} von 8`, masthead badge). No stale Chinese
  explanation text anywhere in the edition sources: the only Chinese in the print text is the
  sanctioned Q140 stem; the only other CJK hits are in `svglib.py` code comments, `WEEKLY-KIT.md`
  documentation of the zh→de mapping, and the shared moth asset title — none reader-facing.

## D2 re-measurement (independent)

- P3 `서울광장, DDP, 보신각,`: SVG nodes `', DDP, '` at x=184.6 and `보신각` at x=265.4 (same values
  the core round-3 verified); space clearly visible on the P3 card. ✓
- P5 `'Afterglow', 김지웅의`: node `"'Afterglow', "` at x=88.0, `김지웅의` at x=227.7; space visible
  on the P5 card. ✓
- P5 `DAY6 스페셜`: visible with correct spacing on the P5 card. ✓
- P8 key Q81 `DAY6 콘서트는 KSPO 돔에서 열려요.`: node `81. DAY6 ` at x=989.0 (trailing space kept);
  visible on the P8 card. ✓

## Layout (visual inspection of all 8 cards — opened and read)

- **P1:** clean. Masthead VOL.8, kicker and badge fit, numbers box (`Wochenzahlen`), calendar, contents
  (`In dieser Ausgabe`), word of the week, battery photo + German caption, quiz Q7–10. No
  overflow/overlap.
- **P2:** clean. Flu photo + caption, `Schutz vor Grippe` box, date strip Dec 18/19/20/22, exercises
  11–28, `D 짝 맞추기` present on the printed page. No overflow/overlap.
- **P3:** clean. `Kultur-Dezember` box fits, Christmas photo + caption, exercises 29–46, `D 짝 맞추기`
  present. No overflow/overlap.
- **P4:** clean. Standings box, fixtures diagram Dec 5/6/9/12, placeholder line, `D 짝 맞추기` present.
  No overflow/overlap.
- **P5:** clean. `Jugend in Zahlen` box fits, exercises 65–82, SBS Gayo preview box. No
  overflow/overlap.
- **P6:** clean. Table renders, `Wirtschaft` box fits, exercises 83–100. No overflow/overlap.
- **P7:** clean. A2/B1/B2 columns end above the rink photo, clinic 4 items, frame, letter + disclosure,
  8 quotes with German translations, VOL.9 preview. Teaser ends 2460.32, footer rule ~2580. No
  overflow/overlap, attributions in-column and tight to the quotes.
- **P8:** clean. Exercises 113–150, all 150 answers printed and readable, model text, ski photo +
  caption. Keys end above the footer rule (true last baseline 2514.9 units).

## Defects

### 1. text.md drops the `D　짝 맞추기` section header on P2 and P4 (shipped file)

- **Location:** `2026-w51-ko-de.text.md` — the MATCH blocks on P2 (before `MATCH: 의사환자 분율`,
  after the C-section exercises ending Q24) and on P4 (before `MATCH: FC서울`, after the C-section
  exercises ending Q60) have no `D　짝 맞추기` header line. P3 does have it (line 465).
- **Evidence:** the printed PDF has `D 짝 맞추기` three times (print text lines 558, 809, 1144) and
  all three SVGs contain it (`p2-saenghwal.svg`, `p3-munhwa.svg`, `p4-seupocheu.svg`); the core
  text.md has it three times (lines 337, 439, 591). Section-header comparison core vs edition text.md:
  28 headers in core, 26 in the edition — exactly these two are missing.
- **Root cause (verified in the export script):** `scratch-fanout-ko-de-dec08/export_text_fanout.py`,
  stub `Flow.match_set()` records only the MATCH lines and swallows the `head=` kwarg (`**k`).
  `content12.py:298` (P2) and `content34.py:233` (P4) pass the header as
  `head="D　짝 맞추기"` inside `match_set(...)`, so it is dropped; P3 (`content34.py:104`) emits it
  via a separate `e.head("D　짝 맞추기", 25)` call, which the stub records. Only two `head=` usages
  exist in the edition sources, both this header.
- **Why it matters:** `text.md` is a shipped repo artifact (site body text, SHA pinned in the brief).
  The published `en-de` sibling includes the equivalent header (`D　THE WORDS`) in its text.md, so
  the header belongs there. On the site, the P2/P4 matching exercises appear with no section label.
  The print PDF is correct — the defect is confined to text.md.
- **Fix:** make the export stub's `match_set` record `head` when present (emit it before the MATCH
  lines, in the same position P3's header occupies), re-run the export, re-verify the new text.md
  SHA (print/web/ABSTRACT SHAs are unaffected — nothing in the render changes).

## Observations (not defects)

1. P8-F left term `컴백` does not occur verbatim in the P5 article — core-inherited vocab-list word;
   mapping and gloss are correct and identical to the core. No action.
2. MCQ key distribution A27 / B22 / C3 (n=52) is inherited unchanged from the core; a fan-out must
   not alter answer keys. Noted, not a defect.
3. TO-FILL T1 (relegation playoff result) is open at press time, placeholder verbatim from the core.
4. Print PDF is 54,000,066 B — it never enters the repo; observation only.

## Scratch / evidence files

- `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-de-r2-dec08/`
  — `freeze-diff.json` (+ `freeze-diff-postdump.json`), `freeze-baseline-r2.log`, `freeze-base-r2/`,
  `p8-extract.log`, `p8-compare.log`, `occlusion.log`, `boxtitle.log`, `spill.log`,
  `2026-w51-ko-de.json` (spill), `print.txt`, `web.txt`, `print-layout.txt`, `web-layout.txt`,
  `textmd-diff.txt`, `regdump-ed/registry.json`, `regdump-core/registry.json`,
  `dump_core_reg.py`, `core-print-layout.txt`.

**Verdict: NOT FINAL — 1 issue.**
