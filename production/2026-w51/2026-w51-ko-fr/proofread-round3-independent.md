# Proofread — Round 3 (Independent) — 2026-w51-ko-fr

- Edition: **2026-w51-ko-fr** (Korean target, French reader explanations, VOL.8, issue week 2026-12-14 Mon – 2026-12-20 Sun)
- Round: **round-3, independent** (new dispatch, sceptical view; round-2 report and FIX2-LOG used only as reference — every conclusion below was re-derived from the shipped files)
- Proofreader: independent subagent, 2026-12-08/09
- Core reference: `core-ko/` (read-only, never touched)
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-fr-r3-dec08/`

## SHA verification — all four match the task spec

| File | Size | SHA-256 | Match |
|---|---|---|---|
| text `2026-w51-ko-fr.text.md` | 42,988 B | `573d03a7272dc135822c70e0b6a96cda45bd5e3f06c7c84882095940c8b55b40` | ✓ |
| print `Lucerna-VOL8.pdf` | 53,666,203 B | `59b8aba0310e9e8037ee7e0bc00eaba4b899ae7a87fb7cc63e9bf0ee00170b64` | ✓ |
| web `Lucerna-VOL8.web.pdf` | 2,268,725 B | `f8b297ffcdb4336fedf7c25b22145dc49edd9f03c3dc3ae1e231f1979b9bd036` | ✓ |
| `ABSTRACT.txt` | 419 B | `0731ea01f6a78c30794217f58e828f74b7fe379b953841373b1dded9040ee63f` | ✓ |

## Round-2 fixes — all three independently re-verified as fixed

### Fix 1 — Flu-week dates (was R2 Issue 1)
- `content12.py:172` now reads `48주(11월 22~28일)`; `2026-w51-ko-fr.text.md:181` same; rendered P2 card shows `48주(11월 22~28일)` cleanly; print-PDF text (lines 133–135, line-wrapped by pdftotext) shows `48주(11월 … 22~28일)`.
- Old string `11월 23~29일`: 0 occurrences in the edition's build sources, text.md, SVGs and print-PDF text. It survives only in `core-ko/content12.py:172` (1 occurrence, verified still there — the core's business, untouched, per brief) and in the R2 report / FIX2-LOG documentation.
- Weekdays re-verified with `date -d` (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday — KDCA surveillance week 48 is Sunday–Saturday, so `11월 22~28일` is correct.

### Fix 2 — text.md title (was R2 Issue 2)
- `2026-w51-ko-fr.text.md:1` is now a single `# VOL.8 · Korean text · French explanations`. No doubled `#`.
- KIT lines 53 and 128 now record the bare title (no leading `# `).

### Fix 3 — P8 matching-key headwords (was R2 Issue 3)
- `content34.py:112` (keys 44–46) and `:232` (keys 61–64) now carry French headwords; registry notes confirm: 44 `« Deuxième signal » = épisodes 4 et 5, les 14 et 15 décembre d`, 45 `Les deux films = sortent le 16 décembre c`, 46 `Le solstice = le 22 décembre, la nuit la plus longue a`, 61 `Le FC Séoul = un titre après dix ans, 74 points b`, 62 `Lee Dong-gyeong = 13 buts, 13 passes, MVP d`, 63 `Kim Tae-gun = 3 ans, 2,5 milliards de wons avec KIA c`, 64 `Le barrage retour = le 12 décembre, stade de la Coupe du monde de Gwangju a`.
- Rendered P8 card shows all seven French headwords; no Chinese residue on P8.
- Wrap note: key 44's trailing letter `d` sits alone on a second line (P8 SVG y=1502.9). This is the inherited core format, not a defect: in core-ko's P8 the trailing letters of keys 43–46 are all single-letter nodes on their own lines (y=1458.2/1487.4/1516.7/1545.9). The edition wraps only key 44 because the French headwords changed the line lengths.

## Mechanical gates — all re-run independently

All runs used `/home/hatch/workspace/weekly-git/tools/venv/bin/python`; logs in my scratch dir.

| Gate | Result |
|---|---|
| `freeze.py baseline` (core re-render) | exit 0, **8/8 SVGs byte-identical**; core integrity: shipped core SVGs unchanged by the run |
| `freeze.py diff` (core-svg vs edition-svg) | exit 0; **added CJK = 0 on every page (TOTAL 0)**; added Latin strings 442 (French explanation layer, expected). Per-page: p1 +35/−32, p2 +64/−82, p3 +50/−57, p4 +41/−48, p5 +63/−75, p6 +42/−52, p7 +64/−109, p8 +199/−781 |
| `p8.py compare` (core vs edition P8, total 150) | exit 0, status **CLEAN**, 150/150 noted both, missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139] (expected French model translations — accepted per brief, not a defect) |
| `occlusion_audit.py` (edition svg dir) | Selftest OK (all 6 planted classes fired once; clean controls silent). **0 flags.** |
| `boxtitle_check.py` | exit 0, **0 DEFECT, 0 OBSERVE** (109 titles, 1065 body lines) |
| `spill_sweep.py` | exit 0, **0 SPILL, 410 OBSERVE** (proximity notes only) |
| `pdftotext -layout` print vs web | **Byte-identical, 110,563 bytes each** |
| Pages | print 8, web 8 (`pdfinfo`) |
| `check_core.py` re-run | exit 0 — gloss fails 0, P7 phrases 8/8 verbatim, orphan issues 0, dates all match |
| `check_gloss.py` re-run + own token-aware re-check | Shipped checker: 15 misses (same 15 as R2). My token-aware check (whitespace-insensitive, run-split tolerant, 73 headwords): **0 misses** — all 15 are run-split/instruction-line false positives (5× `빈칸에 알맞은 말을 넣으세요` instruction, `문장을 과거형으로 바꾸세요` / `말을 바른 순서로 놓아 문장을 만드세요` / `문장이 맞으면 맞다` instructions, compounds 방청 신청 / 선제 중단 / 피해 규모 / 전년 동월, P7 patterns -기 전에 / -은 후에 / -는 바람에) |
| P8 last-line baseline (PyMuPDF on print PDF, independent re-measurement) | Page 8 rect 1462.5 × 2025.0 pt; last content baseline y_pdf=1900.3 → **y_svg=2533.7** (Q111 note), ≤ bottom 2540 (6.3 clearance); footer at y_svg=2624.0; min font on P8 **9.975 pt** ≥ 9.75 pt floor |
| D2 boundary re-test (SVG geometry + card read) | **Clean at all 4 sites:** P3 y=607.5 `서울광장, DDP, 보신각,` — adjacent runs, contiguous x; P5 y=876.4 `'Afterglow', 김지웅의`; P5 y=1318.3 `DAY6 스페셜`; P8 y=1518.3 Q81 `DAY6 콘서트는`. No gap, no overlap, no clipped glyph |
| CJK inventory (SVG text nodes, all 8 pages) | Exactly **1** CJK character in rendered text: P7 clinic note `「中」` (deliberate keep). P1's `三色蛾` sits in `<title>Lucerna 三色蛾</title>` (SVG metadata, not visible text). No other Chinese residue anywhere |
| H model text | `MODELO` read from `content8.py` text (never imported): **151 characters excluding whitespace**, within the 150–200 instruction; P8 prints "(151 caractères)" |

## Full text read — 2026-w51-ko-fr.text.md (1,148 lines, all read)

- P1: masthead, LG cyberattack lead (Dec 6 Sun dawn, 7 of 15 resumed Dec 7 Mon afternoon), figures box (15 / 7 / 48.2 / 3.7 / 16), calendar Dec 14–20, contents, word of the week 재가동, quiz Q1–10. No issues.
- P2: flu article with fixed dates; hospitalisations 1,356; 110.4 ages 7–12; 65%+ aged 65+; free vaccination until 2027-04-30; tax preview ends Dec 18; December dates strip (18/19/20/22). Exercises Q11–28. No issues.
- P3: Seoul Winter Festival Dec 11 Fri – Jan 31, 52 days; rink Dec 18, 1,000 won; DDP Dec 17–31; K-dance Dec 19; sleep contest Dec 20 18:00, 300 participants; '두번째 시그널' Dec 7 Mon 10pm, 8 episodes, eps 4–5 Dec 14–15; two films Dec 16 Wed, 12+, ~150 min; Jeon Do-yeon Nov 25 Blue Dragon (3rd), Dec 1 NYFCC; Dongji Dec 22 Tue 05:50 KST, lunar 11/14. Exercises Q29–46. No issues.
- P4: FC Seoul 10-year title, 74 pts (22W 8D 8L), 7th title; Best 11 seven from Seoul; Lee Dong-gyeong MVP 13 goals 13 assists; Yago top scorer 17; Nov 28 vs Daejeon 4–1, 27,477; Kim Tae-gun 3-year 25억 won FA Dec 7; relegation playoff legs Dec 9 Wed 19:00 / Dec 12 Sat 14:00 Gwangju; TO-FILL placeholder line kept as designed. Exercises Q47–64. No issues.
- P5: 'Love Is Blind' Dec 3 Thu 18:00, Jungkook ~6h recording, YouTube #1 Dec 6; 'Afterglow' + 'NOISE IN BLUE' Dec 14; Chuu Dec 8; concerts Dec 18–20; SBS Gayo Daejeon Dec 24–25, 30th, 44 teams, audience lottery closed Dec 2 23:59; Hanyang cheating Nov 29, warrant Dec 2. Exercises Q65–82. No issues.
- P6: LG deep read; 2027 budget 825조 won (+4.1조), passed Dec 2; Nov exports $1,216억, monthly record; Nov CPI +2.7% YoY; 주가누르기 방지법 PBR <0.8, from Jan 1 2028, 1-year grace; drone appeal Dec 4, 23 years each (1st instance 30). Table 15/7/8 consistent. "猝期" absent everywhere (0 occurrences in .py / text.md / SVGs / print text). Exercises Q83–100. No issues.
- P7: grammar A2 -(으)면 / B1 -기 전에·-은 후에 / B2 -는 바람에; clinic 4 notes tight against their quotes (「15곳중에 7곳」→ spacing, 「독감를」→ 을, 「스케이트장이 열었어요」→ 열렸어요, 「금요일는」→ 은); 「中」 note deliberate keep; structure box; reader-letter example clearly labelled as example (no real letter yet, promise carried to VOL.9); 8 phrases of the week all verbatim from this issue with correct page refs (check_core 8/8); next-week box (SBS results, Christmas, Dongji Dec 22). Exercises Q101–112. No issues.
- P8: test A–H Q113–150 + full answer key. Q130 option A `AAA를 봐요` present (deliberate distractor, standing adjudication). Last line `150. ✓ Texte modèle dans la partie H de cette page (151 caractères)` present and unclipped. No issues.

## Answers — re-verified by hand against the article text

Registry: **150 keys, 1–150 all present, no gaps.** Re-verified mapping-by-mapping from source (`content*.py` match_set note order + registry notes), not just from text.md export order:
- P2 D: 25 b (48.2), 26 d (1,356), 27 a (18 Dec), 28 c (31 Dec) ✓
- P3 D: 43 b (rink 18 Dec), 44 d (signal 14–15 Dec), 45 c (films 16 Dec), 46 a (solstice 22 Dec) ✓
- P4 D: 61 b (title 74 pts), 62 d (13G 13A MVP), 63 c (KIA 3y 25억), 64 a (barrage 12 Dec Gwangju) ✓
- P5 D sentences: 79 정국이 'Love Is Blind'에 피처링했어요 / 80 새 노래가 12월 14일에 나와요 / 81 DAY6 콘서트는 KSPO 돔에서 열려요 / 82 SBS 가요대전은 12월 24일에 열려요 ✓
- P6 D: 97 틀리다 (only 7 of 15 resumed), 98 맞다, 99 맞다 (from Jan 2028), 100 틀리다 (appeal 23 < first instance 30) ✓
- P7: 101 면, 102 A, 103 면, 104 A, 105 기 전에, 106 A, 107 기 전에, 108 B, 109 바람에, 110 A, 111 바람에, 112 A ✓
- P8 A: 113 A (6), 114 A (14), 115 B (15), 116 A (16), 117 A (18), 118 A (18), 119 A (19), 120 A (20) ✓
- P8 C: 129 A, 130 B (운현궁 동지 행사), 131 A, 132 B ✓
- P8 E: 137 Le 6 décembre est un dimanche / 138 Le taux de cas suspects de grippe est de 48,2 / 139 Deux films sortent le même jour / 140 토요일에는 가족과 동지 행사에 가요 ✓
- P8 F: 141 b (재가동 = production reprend), 142 d (독감 = 48,2), 143 a (스케이트장 = ouvre le 18 décembre), 144 c (컴백 = une nouvelle chanson sort) ✓
- P1 Q1–6 (6/15/7/16/14/18), P2 A/B/C numbers, P3/P4/P5/P6 multiple-choice keys all cross-checked against their articles; no mismatches found.
- Weekdays re-verified with `date -d` (Asia/Seoul): Dec 6 Sun, Dec 7 Mon, Dec 11 Fri, Dec 3 Thu, Dec 8 Tue, Dec 2 Wed, Dec 4 Fri, Dec 9 Wed, Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Dec 31 Thu — all match the edition.
- ABSTRACT.txt (French, single line, no ASCII double quotes): content correct — LG cyberattack, 7/15 resumed, flu 48.2, Deuxième signal eps 4–5, two films Dec 16, FC Seoul title, concerts, 150 exercises A2–B2.

## Checked, not issues (standing adjudications confirmed)

- **P8 Q130 option A "AAA를 봐요"** — present in P8 SVG (split across two text nodes: `? A. AAA` + `를 봐요`) and in print text (`A. AAA를 봐요`). Deliberate distractor, not a defect.
- **P7 clinic note 「中」** — deliberate keep, the character is the subject of the note; ko-ja keeps the same character.
- **Core-ko flu-week dates** — core still carries `11월 23~29일`; that is a core-side retrospective-correction item for the parent to adjudicate, not this edition's defect. Not touched.
- **TO-FILL relegation playoff** — P4 keeps the core placeholder line; result not filled in. Correct per brief.
- **Trailing answer letter in P8 D-key notes** (e.g. "43. b – 스케이트장 = ouvre le 18 décembre b") — inherited verbatim from the core. Core's format, not an edition defect.
- **"Reformuler" vs registry type "Transformer"** (P4 C, Q57–60) — "Transformer" is the registry type name; "Reformuler" is the per-question instruction (`instr=`), same structure as the core. Not an inconsistency.
- **keydiff [137, 138, 139]** in p8 compare — expected French model translations, accepted per brief.

## Visual read — all 8 cards (1950×2700 PNGs, read in full)

- **P1:** Clean. Masthead, lead, "Les chiffres" box, calendar, contents, word of the week, battery photo + caption, quiz Q7–10. No overflow, no overlap, footer clear.
- **P2:** Clean. Fixed flu dates read `48주(11월 22~28일)`; box titles fit; D-matching notes a–d match the answer key; flu photo + caption fine.
- **P3:** Clean. Culture page, Dongji box, Christmas calendar, photo + caption; D2 site re-tested clean.
- **P4:** Clean. TO-FILL placeholder present as designed; fixtures strip Dec 5/6/9/12 clean; photo + caption fine.
- **P5:** Clean. "Jeunesse en chiffres" box fits; "다음 주 미리보기" French disclosure present; D2 sites re-tested clean.
- **P6:** Clean. Table renders cleanly, "L'économie" fits; "猝期" fix confirmed on the rendered page.
- **P7:** Clean. Clinic notes tight against their quotes; structure box, reader-letter disclosures (Korean + French), 8 phrases with page refs, next-week box. No overflow.
- **P8:** Clean. All seven French headwords in keys 44–46 and 61–64, each note intact and unclipped; keys end at 150 with clear space above the footer; Q130 "AAA를 봐요" present; last line unclipped.

## Issues

None. All three round-2 issues are fixed and re-verified; no new issue was found in this full independent round.

**Verdict: FINAL — 0 issues.**
