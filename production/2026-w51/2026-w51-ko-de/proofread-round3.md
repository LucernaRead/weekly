# Independent proofread, round 3 — 2026-W51 ko-de (target=ko, native=de, VOL.8, 14–20 Dec 2026)

- **Proofreader:** independent (did not build or fix this edition)
- **Date:** 2026-12-08
- **Artifacts checked (build 4 + re-exported text.md):** print PDF `Lucerna-VOL8.pdf`, web PDF
  `Lucerna-VOL8.web.pdf`, `2026-w51-ko-de.text.md` (re-exported), `ABSTRACT.txt`, `svg/*.svg`,
  `cards/*.png` (all 8 pages visually inspected).
  Core: `core-ko` (round-3 FINAL). Reference same-native edition: `2026-w51-en-de` (exists, checked for
  German furniture consistency).
- **Method:** full text.md read end-to-end (all lines, all German strings); all 150 keys re-verified
  numerically against registries I dumped myself (edition + core) and against the printed P8;
  token-aware key-in-article check over all 150 keys (my own scripts, not the builder's 7);
  all printed weekdays re-checked with `date -d` (Asia/Seoul); model text counted by hand from the
  printed text; all gates re-run by me with the venv python; all 8 cards opened and read; freeze diff
  adjudicated item by item (removed-string audit + token-multiset diff of the two text.md exports);
  spill OBSERVE candidates adjudicated by distance; P8 baseline measured from print-PDF span origins;
  D2 spots re-measured from SVG node positions + card crops. Nothing taken on trust from the builder's
  self-pass, the KIT, round 2, or the fix agent's log — every number below is my own run.

## SHA verification (brief values — all match, re-verified at the end of this round)

| File | SHA-256 | Size | Result |
|---|---|---|---|
| `Lucerna-VOL8.pdf` (print, never enters repo) | `6679311df72374dc2ce4caf0ba8dcbdbc6e0f6cbca838be12490cbe91097723d` | 54,000,066 B | ✓ match |
| `Lucerna-VOL8.web.pdf` | `0bf621f968be37937fa51c81f9831dc989a1fd33a3913d8371c4d383cc02860c` | 2,260,918 B | ✓ match |
| `2026-w51-ko-de.text.md` | `4147513dfdb45dbbbed6dc4609a1bade0248a00c70c81d6cf69e49e31a84b133` | 55,093 B | ✓ match (NEW) |
| `ABSTRACT.txt` | `20f2ad6a78956bb18158dfa23cc2b431bde9fc34a4895698f6882cc810f1bb27` | 500 B | ✓ match |

## Round-2 defect 1 — fix verified independently

- `D　짝 맞추기` now appears **3×** in the new text.md, at lines **341 (P2), 467 (P3), 617 (P4)**,
  in P2/P3/P4 order matching the core (core lines 337/439/591).
- Old text.md recovered from `/tmp/ko-de-text-before.md` and authenticated by its SHA
  (`69c9f1db3d162e7f901b73d01f18cea45a02068638d313726e685a6e04caf08a`, 55,055 B — exactly the
  SHA round 2 recorded). My own diff old vs new:
  `340a341,342 > D　짝 맞추기 + blank` and `613a616,617 > blank + D　짝 맞추기` —
  **the ONLY change is the two added header lines**, each in the position P3's header occupies
  (immediately before its MATCH block). No other line changed.
- Section-header multiset (pattern `^[A-E]` + space, U+3000 normalised): core **25**, edition **25**,
  multisets identical (A 이해 ×4, B 말 넣기 ×4, C 숫자와 날짜 ×3, D 짝 맞추기 ×3, C 문장 바꾸기 ×1,
  D 문장 만들기 ×2, A 표 읽기 ×1, B 이해 ×1, C 말 넣기 ×1, D 맞다 틀리다 ×1, A 이번 주 연표 ×1,
  B 일반 문제 ×1, C 읽고 답하기 ×1, E 번역 ×1).
- Print/web/ABSTRACT SHAs unchanged (see table above) — nothing in the render changed.
- The fix agent's claim about the export stub (`Flow.match_set()` now records `head=`) is consistent
  with the observed diff; the two `head=` call sites are both this header, and no other export
  difference appears.

## Gates — all re-run by me

- `freeze.py baseline` (core self-reproduction): **8/8 byte-identical**; core integrity intact
  (shipped core SVGs unchanged by the run; p1 `4e7d08a03c43`, p8 `383464e8d621` match the core
  round-3 values).
- `freeze.py diff` core vs edition: **463 added Latin strings, 37 added CJK characters** — identical
  to round 2's numbers. Adjudicated by me: added CJK = 13× U+3000 (furniture separator) + P7 `열`/`중`
  (clinic re-quotes) + 22 chars of P8 Korean match left terms / past-tense note forms — all by design.
  Removed strings audited by me two ways: (1) all 40 removed Hangul-only fragments (len ≥ 3) are
  caption/tagline/kicker text translated to German by design — P1 battery caption (`리튬이온` etc.),
  P1 masthead tagline/kicker (`매주 한국어로 읽어요`, `한국어판`, `공격　독감　두번째`, `한국어를 배우는
  사람을 위한 주간 신문 — 진짜 한국을, 한국어로`), P2 flu-photo caption (`인플루엔자`, `전자현미경으로`),
  P3 Christmas caption (`여의도순복음교회`, `트리와`), P4 football caption (`미국의`, `축구팀`),
  P7 hockey caption (`빅토리아`, `몬트리올`, `캐나다`), P8 ski caption (`용평리조트의`, `슬로프`); zero
  long Hangul-majority removed strings; (2) token-multiset diff of core vs edition text.md: only-core
  tokens are exactly those captions + tagline + `사진`/`자료` → `Foto:`/`Archivfoto` + `면` separators
  → `SEITE` + Chinese furniture (`头条`, `数字看本周`, `即学即练`, `本期目录`, `快讯`, `闪电问答`,
  `答案见第8版`) → German. **No article text, stem, headline or key removed.**
- `p8.py extract`: noted set **150/150**. `p8.py compare` vs core: **CLEAN, missing=[], extra_count=0,
  keydiff=[137, 138, 139]** (informational — the designed E-section translation keys).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**. (Note: `--selftest`
  runs only the selftest; the real audit is the plain run — I ran both and report the plain run.)
- `boxtitle_check.py`: 109 titles, 1048 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `spill_sweep.py`: 56 boxes, 411 candidates, **0 SPILL, 411 OBSERVE**. OBSERVE adjudicated by distance:
  smallest ABOVE gap 12.0 px, all others larger — every candidate is a clear gap; none touches or
  crosses a box edge. **No real spill.**
- `pdftotext` print vs web: **byte-identical** (51,931 B raw and `-layout`; layout SHA
  `1ae27258662dde4dc921ac09dc975eb9e4a3c3c870ee5f6335c06c90ab351bbc` for both).
- Font minima (PyMuPDF, print PDF): p1–p4 11.625, p5–p6 12.75, p7 11.625, p8 9.975 pt —
  whole-doc minimum **9.975 pt**, above the 9.75 pt floor.
- P8 true last-line baseline (print-PDF span origins, not flow cursor, not bbox): **2514.9 SVG units
  (1886.19 pt)** — last content span `115. B — Oscar-Shortlist am 15. Dezember`; footer rule ~2580 units
  → **65.1 units clearance**; identical to the core's 2514.9. (The 1968.00 pt spans are the footer
  itself. Flow cursor 2351 matches the KIT as well.)
- Registry re-dumped by me (fresh `dump_reg.py` runs on the build-4 sources, my own scripts):
  **150 exercises**, by page 10/18/18/18/18/18/12/38, A2 50 / B1 73 / B2 27, model **151 chars**;
  byte-identical to round 2's dumps for both edition and core. Build-4 log: P8-keys ends 2351,
  P7 col3 1718.32, teaser 2460.32, **zero** FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
  P8 SVG sha256 `f12ff7ee…` matches the builder's build-4 claim — the registry still matches the
  shipped build.

## Three-way check (re-run by me)

- **(a) Registry keys vs core: 146/150.** Diffs only the four designed keys, each verified by design:
  - Q137 `12月6日是星期日。` → `Der 6. Dezember ist ein Sonntag.` — correct German; Dec 6, 2026 is
    a Sunday (`date -d`, Asia/Seoul). Note `Siehe Seite 1` points at the P1 lead. ✓
  - Q138 `流感疑似患者比例为48.2人。` → `Die Grippe-Verdachtsrate beträgt 48,2.` — correct; note
    `Siehe Seite 2`. ✓
  - Q139 `两部电影同一天上映。` → `Zwei Filme starten am selben Tag.` — correct; note `Siehe Seite 3`. ✓
  - Q150 `(开放题，范文如下)` → `(Offene Aufgabe, Modelltext unten)`; note translated; model text
    byte-identical to core (151 chars no-space, 194 with spaces — counted by hand from the printed
    text and confirmed by script). Prints on P8 as
    `150. ✓ Modelltext in Abschnitt H auf dieser Seite (151 Zeichen)`. ✓
  - Q140 key is Korean in both (`토요일에는 가족과 동지 행사에 가요.`, note `Siehe Nr. 130`): Q130 is
    the Saturday Dongji event, which matches the Q140 sentence; the `가족과` element comes from the
    Chinese stem (`我周六和家人一起去冬至活动。`, the sanctioned core-layer stem, the only Chinese in
    the edition print text). ✓
- **(b) Registry vs printed P8 keys: 150/150** (the single scripted diff is Q150, where the printed P8
  shows `✓` for the open task by design — see (a)). Registry = text.md Answers section (150/150, key +
  level + type + note all match, zero mismatches on my re-parse).
- **(c) Key-in-article (full, token-aware, all 150 keys — my own scripts, stems and Answers excluded):
  150/150 supported.** My first scripted pass flagged 21 items; every one adjudicated clean against
  the whole-issue article text:
  - P8 review keys Q113–128, Q146–147: facts live on P1–P6, all attested there (e.g. Q121 48.2명 P2,
    Q122 15곳 P1/P6, Q123 74점 P4, Q124 이동경 P4, Q125 12월 3일 P5, Q126 44팀 P5, Q127 825조 원 P6,
    Q128 23년 P6).
  - Past-tense / sentence keys Q59–60, Q79: `확정했어요`/`시작했어요`/`피처링했어요` are the required
    past-tense transformations of attested present forms (`확정해요`/`시작해요`/`피처링한`); every
    content word attested.
  - Q106 `스케이트장이 문을 연 후에 가요`: `-은 후에` is the P7-taught form; the rink opens Dec 18,
    so "go after it opens" is the correct reading. ✓
  - Q134 `우리는 …` / Q136 `학생은 …`: the pronouns are words supplied by the exercise stems
    themselves (word-order exercises); all other content attested.
  - Q135 `하은이는 일요일에 드라마를 봐요`: the passage says she watches `'두번째 시그널'`; it is a
    drama (`월화드라마`, P3 article) — factually correct generalisation. ✓
  - Match 16/16: all left terms in article text; all right-side facts supported by article text.
    (One left term, P8-F `컴백`, does not occur verbatim in the P5 article — it is a core-inherited
    vocab-list word (present in the core's P8-F list, core text.md line 1095), its gloss
    `새 노래가 나오는 일이에요` is factually supported, and the key mapping `컴백=c` is identical to
    the core. Not a defect — see Observations.)
  - Judgments Q97–100 verified by hand: Q97 `틀리다` (only 7 of 15 restarted) ✓; Q98 `맞다` ✓;
    Q99 `맞다` (law applies from Jan 2028) ✓; Q100 `틀리다` (23 < 30) ✓.
  - Particle fill-ins Q101/103 `면`, Q105/107 `기 전에`, Q109/111 `바람에`, Q70 `정국`: all attested
    in the P7 teaching text / P5 article. ✓

## Facts re-verified

- Weekdays (`date -d`, Asia/Seoul): Dec 2 Wed, Dec 3 Thu, Dec 4 Fri, Dec 6 Sun, Dec 7 Mon, Dec 8 Tue,
  Dec 9 Wed, Dec 11 Fri, Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat,
  Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Nov 28 Sat, Nov 29 Sun — **all match the printed
  weekday claims**.
- Arithmetic spot checks: 48.2 / 12.9 = 3.74 → printed "약 3.7배" ✓; 22 wins × 3 + 8 draws = 74 points ✓;
  7 + 8 = 15 facilities ✓; 708 × 2 = 1,416 vs 1,356 printed as "2배에 가까워요" (nearly double) ✓;
  Dec 11 – Jan 31 = 52 days ✓.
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
  explanation text anywhere in the edition: the only Han characters in the print text are the 13
  characters of the sanctioned Q140 stem; the only other CJK hits are in `svglib.py` code comments,
  `WEEKLY-KIT.md` documentation of the zh→de mapping, and the shared moth asset title — none
  reader-facing.

## D2 re-measurement (independent)

- P3 `서울광장, DDP, 보신각,`: SVG nodes on y=607.52 — `서울광장` x=88.0, `, DDP, ` x=184.6
  (trailing space in node text), `보신각` x=265.4, `,` x=337.9; spaces clearly visible on the P3 card. ✓
- P5 `'Afterglow', 김지웅의`: node `"'Afterglow', "` x=88.0 (trailing space), `김지웅의` x=227.7;
  space visible on the P5 card. ✓
- P5 `DAY6 스페셜`: nodes `. DAY6` x=317.6 and `스페셜` x=407.9 at y=1318.33; visible with correct
  spacing on the P5 card. ✓
- P8 key Q81 `DAY6 콘서트는 KSPO 돔에서 열려요.`: node `81. DAY6 ` x=989.0 (trailing space kept);
  full line renders with spaces on the P8 card. ✓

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

None. Round 2's single defect is fixed (verified above, diff-confirmed), and the full round-3
re-run found no further issue.

## Observations (not defects)

1. P8-F left term `컴백` does not occur verbatim in the P5 article — core-inherited vocab-list word;
   mapping and gloss are correct and identical to the core. No action.
2. MCQ key distribution A27 / B22 / C3 (n=52) is inherited unchanged from the core; a fan-out must
   not alter answer keys. Noted, not a defect.
3. TO-FILL T1 (relegation playoff result) is open at press time, placeholder verbatim from the core.
4. Print PDF is 54,000,066 B — it never enters the repo; observation only.

## Scratch / evidence files

- `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-de-r3-dec08/`
  — `textmd-diff-r3.txt`, `freeze-diff-r3.json` (+ `freeze-diff-r3.log`), `freeze-baseline-r3.log`,
  `freeze-base-r3/`, `freeze-audit-r3.log`, `freeze-audit-r3b.log`, `p8-extract-r3.json`,
  `p8-extract-r3.log`, `p8-compare-r3.json`, `p8-compare-r3.log`, `occlusion-r3.json`,
  `occlusion-r3.log`, `boxtitle-r3.log`, `spill-r3.json`, `spill-r3.log`, `print-r3.txt`,
  `web-r3.txt`, `print-layout-r3.txt`, `web-layout-r3.txt`, `p8baseline-r3.log`,
  `regdump-ed/registry.json`, `regdump-core/registry.json`, `dump_ed_reg.py`, `dump_core_reg.py`,
  `keycheck-r3.log`, `keycheck-r3b.log`, `keyinarticle-r3.log`, `keyinarticle-r3b.log`,
  `modelcount-r3.log`.

**Verdict: FINAL — 0 issues.**
