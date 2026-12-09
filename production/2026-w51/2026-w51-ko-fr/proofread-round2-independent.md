# Proofread — Round 2 (Independent) — 2026-w51-ko-fr

- Edition: **2026-w51-ko-fr** (Korean target, French reader explanations, VOL.8, issue week 2026-12-14 Mon – 2026-12-20 Sun)
- Round: **round-2, independent** (builder self-read `proofread-round1-self.md` was used only as a reference; every conclusion below was re-derived)
- Proofreader: independent subagent, 2026-12-08
- Core reference: `core-ko/` (round-3 FINAL, read-only, never touched)
- Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-fr-r2-dec08/`

## SHA verification — all four match the task spec

| File | Size | SHA-256 | Match |
|---|---|---|---|
| print `Lucerna-VOL8.pdf` | 54,064,103 B | `ec105b3ef80f41b0ca939f8202dbbdd084c75385dfebb152e00f7f136dc198ad` | ✓ |
| web `Lucerna-VOL8.web.pdf` | 2,286,145 B | `97abf32538c2147ef28d214681f8bacba20c3aee463370e3cadd154c1ee9a4af` | ✓ |
| text `2026-w51-ko-fr.text.md` | 42,990 B | `399dfd86428e5ea8ea773abf1e3a5225010ce966d96ec8ece48b95af0a21ca5d` | ✓ |
| `ABSTRACT.txt` | 419 B | `0731ea01f6a78c30794217f58e828f74b7fe379b953841373b1dded9040ee63f` | ✓ |

The four SHAs were re-verified after the incident described in "Procedural note" below and still match.

## Issues

### Issue 1 — Flu-week dates wrong in P2 (fact error)

- **Location:** P2 article "독감이 빠르게 퍼지고 있어요" — `content12.py:172`, `2026-w51-ko-fr.text.md:181`, print PDF text (line 133–134), web PDF (text byte-identical to print).
- **As shipped:** "질병관리청 표본감시 기준 **48주(11월 23~29일)** 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요."
- **Correct:** KDCA surveillance week 48 of 2026 = **11월 22~28일** (Sunday–Saturday; KDCA weeks run Sunday–Saturday). Verified 2026-12-08 against KDCA's week-48 newsletter (published 2026-12-03: 48.2 ILI per 1,000 outpatients, 1,356 hospitalizations, week 48 = 11월 22~28일) and by `date -d` (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday; 2026-11-23 Monday, 2026-11-29 Sunday. (ISO week 48 starts 2026-11-23, which is why the wrong dates look plausible.)
- **Fix:** in-map in this edition only — change `48주(11월 23~29일)` → `48주(11월 22~28일)` in `content12.py:172`. Do **not** touch core-ko (core carries the same string; that is the core's business). Re-render + re-run gates after the fix.
- The flu numbers themselves are correct (48.2, 6 consecutive weeks up, threshold 12.9, ~3.7×, 1,356 hospitalizations, 110.4 ages 7–12, 65%+ aged 65+, A(H1N1)pdm09; free vaccination until 2027-04-30 for ages 6 months–14, pregnant women, 65+ — verified against KDCA 2026–2027 season guidance).

### Issue 2 — text.md title line has a doubled `#`

- **Location:** `2026-w51-ko-fr.text.md:1` — `# # VOL.8 · Korean text · French explanations`.
- **As shipped:** the title argument passed to `textmd.py` itself starts with `# `, so the emitted line is `# ` + `# VOL.8 …`. Rendered as Markdown the H1 shows a literal `#` before "VOL.8".
- **Evidence it is a defect, not a pattern:** every sibling edition has a single `#` — e.g. ko-es `# VOL.8 · Korean text · Spanish explanations`, ko-de/ko-it/ko-ru `# Lucerna · VOL.8 — 14–20 December 2026`, ko-en `# Lucerna Korean Weekly VOL.8 — …`. Only ko-fr doubles it.
- **Fix:** re-run `textmd.py` with title `VOL.8 · Korean text · French explanations` (drop the leading `# `). The text.md SHA will change; re-verify after the fix.

### Issue 3 — P8 matching-key headwords left in Chinese (7 strings, unreadable to a French reader)

- **Location:** P8 answer keys, `content34.py:112` (keys 44–46) and `content34.py:232` (keys 61–64); rendered on P8 at y_svg 1487.4 / 1516.7 / 1545.9 and 2030.5 / 2059.7 / 2088.9 / 2118.2, and in the print/web PDFs. (Not in text.md — the Answers appendix lists only the letters.)
- **As shipped:**
  - 44. d – **《第二个信号》** = épisodes 4 et 5, les 14 et 15 décembre d
  - 45. c – **两部电影** = sortent le 16 décembre c
  - 46. a – **冬至** = le 22 décembre, la nuit la plus longue a
  - 61. b – **FC首尔** = un titre après dix ans, 74 points b
  - 62. d – **李东炅** = 13 buts, 13 passes, MVP d
  - 63. c – **金泰君** = 3 ans, 2,5 milliards de wons avec KIA c
  - 64. a – **升降级附加赛次回合** = le 12 décembre, stade de la Coupe du monde de Gwangju a
- **Why this is a defect:** these are the headwords of the D (matching) answer keys. A French reader cannot read Chinese, so they cannot match the key back to the Korean exercise items (P3: '두번째 시그널', 영화 두 편, 동지; P4: FC서울, 이동경, 김태군, 승강 2차전). The KIT calls these "8 deliberate kept CJK items", but the sibling editions prove otherwise — ko-ja and ko-es both translate the same headwords into the reader's language (ko-ja: 「두번째 시그널」, 映画2本, 冬至, FCソウル, イ・ドンギョン, キム・テグン, 昇降プレーオフ第2戦; ko-es: «La segunda señal», Las dos películas, El solsticio, El FC Seúl, Lee Dong-gyeong, Kim Tae-gun, La vuelta de la promoción). The map translated the notes but missed the headwords.
- **Fix:** in-map in `content34.py:112` and `:232`, replace the Chinese headwords with French ones, reusing the edition's own wording where it exists:
  - 44: « Deuxième signal » (cf. P8 key 114: « Deuxième signal »)
  - 45: Les deux films
  - 46: Le solstice
  - 61: Le FC Séoul
  - 62: Lee Dong-gyeong (cf. P8 key 48)
  - 63: Kim Tae-gun (cf. P8 key 56)
  - 64: Le barrage retour (cf. P8 key 55: "Le barrage retour est le 12 décembre")
  - Re-render + re-run gates after the fix.
- Inventory note: a full SVG scan found exactly 8 CJK runs in the rendered edition — these 7 plus the P7 clinic note 「中」 (see "Checked, not issues"). No other Chinese residue anywhere in the edition.

## Checked, not issues (standing adjudications confirmed)

- **P8 Q130 option A "AAA를 봐요"** — present, NOT a defect (standing adjudication: deliberate distractor, AAA = Asia Artist Awards, W50 P5 topic; ko-ja / ko-zh-tw R2 accepted). Not listed as an issue.
- **Core-ko "猝期" typo** — edition `content56.py:144` now reads `통과 = adopter · 유예 = report, délai · 전년 동월 = même mois l'an dernier`; no "猝期" residue in this edition. Rendered P6 confirms it. Core-ko still has it; that is the core's business, untouched.
- **TO-FILL relegation playoff** — P4 standings box keeps the core Korean placeholder line ("승강 플레이오프 결과는 인쇄 시점에 채워요"), result not filled in. Correct per brief. (For the record: leg 1 Dec 9 Wed 19:00 at Mokdong, leg 2 Dec 12 Sat 14:00 at Gwangju World Cup Stadium, vs Gwangju FC — verified; the placeholder is still the right call.)
- **P7 clinic note 「中」** — "Laissez un espace : 「中」." is a faithful translation of the core's note ("「中」要留空格。"); ko-ja keeps the same character ("「中」はスペースを空ける。"). The character is the subject of the note, so keeping it is deliberate and consistent across editions. Not an issue.
- **Trailing answer letter in P8 D-key notes** (e.g. "43. b – 스케이트장 = ouvre le 18 décembre b") — inherited verbatim from the core ("43. b — 스케이트장=12月18日开放 b"). Core's format, not an edition defect.
- **"Reformuler" vs registry type "Transformer"** (P4 C, Q57–60) — "Transformer" is the registry type name; "Reformuler" is the per-question instruction (`instr=`), same structure as the core. Not an inconsistency.

## Mechanical gates — all re-run independently (2026-12-08)

All runs used `/home/hatch/workspace/weekly-git/tools/venv/bin/python`; logs in my scratch dir.

| Gate | Result |
|---|---|
| `freeze.py diff` (core-svg vs edition-svg) | exit 0. Added CJK = **0** on every page (TOTAL 0); added Latin strings 442 (French explanation layer, expected). Per-page: p1 +35/−32, p2 +63/−81, p3 +50/−57, p4 +41/−48, p5 +63/−75, p6 +42/−52, p7 +64/−109, p8 +199/−761. |
| `p8.py compare` (core vs edition P8, total 150) | exit 0, status **CLEAN**, 150/150 noted both, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138, 139] (expected French model translations). |
| `occlusion_audit.py` (real run on edition dir) | Selftest OK (all 6 planted classes fired once; clean controls silent). **0 flags.** |
| `boxtitle_check.py` | exit 0, **0 DEFECT, 0 OBSERVE** (109 titles, 1065 body lines). |
| `spill_sweep.py` | exit 0, **0 SPILL, 410 OBSERVE** (proximity notes only). |
| `pdftotext -layout` print vs web | **Byte-identical, 110,258 bytes each.** |
| P8 last-line baseline (PyMuPDF on print PDF, independent re-measurement) | Page 8 rect 1462.5 × 2025.0 pt; last content baseline y_pdf=1900.3 → **y_svg=2533.7** (Q111 note 2nd line), ≤ bottom 2540 (6.3 clearance); footer at y_svg=2624.0; min font on P8 9.975 pt ≥ 9.75 pt floor. Confirms builder's measurement. |
| `check_core.py` re-run | exit 0 — gloss fails 0, P7 phrases 8/8 verbatim, orphan issues 0, dates all match. |
| `check_gloss.py` re-run + own token-aware re-check (`r2_checks.py`, SVG text nodes joined per page, whitespace-insensitive) | Shipped checker: 15 misses (same 15 as KIT claims). My token-aware check: **65 headwords, 0 misses** — all 15 are run-split false positives (instruction lines ×5, compounds 방청 신청 / 선제 중단 / 피해 규모 / 전년 동월, P7 patterns -기 전에 / -은 후에 / -는 바람에). |
| D2 boundary re-test (own crops from shipped cards, 2×) | **Clean at all 4 sites:** P3 y=607.52 `서울광장, DDP, 보신각,`; P5 y=876.38 `'Afterglow', 김지웅의`; P5 y=1318.33 `DAY6 스페셜`; P8 y=1518.30 Q81 `DAY6 콘서트는`. No gap, no overlap, no clipped glyph. |
| Furniture / CJK inventory (SVG scan, all 8 pages) | Exactly 8 CJK runs in the rendered edition (see Issue 3 + clinic note). No dropped furniture label: P1 "톱 뉴스 À la une", box titles ("Les chiffres", "Calendrier de fin d'année", "Contre la grippe", "L'économie") all present and fitting; Chinese labels retained where the design keeps them, French gloss translated. |
| CJK residue in text.md | Only the deliberate 「中」 (line 919, clinic note). |

## Answers — re-verified by hand against the article text (2026-12-08)

All **150 keys checked, all correct**. Per-page counts: P1 10 (Q1–10), P2 18 (11–28), P3 18 (29–46), P4 18 (47–64), P5 18 (65–82), P6 18 (83–100), P7 12 (101–112), P8 38 (113–150). Matching exercises verified mapping-by-mapping (P2 D: 25 b, 26 d, 27 a, 28 c; P3 D: 43 b, 44 d, 45 c, 46 a; P4 D: 61 b, 62 d, 63 c, 64 a; P8 F: 141 b, 142 d, 143 a, 144 c). P7 grammar keys (101 면, 102 A, 103 면, 104 A, 105 기 전에, 106 A, 107 기 전에, 108 B, 109 바람에, 110 A, 111 바람에, 112 A) all correct. P8 E: Q137–139 French translations correct; Q140 Korean "토요일에는 가족과 동지 행사에 가요." correct translation of the French stem. H model text: **151 characters excluding whitespace** (verified by reading `MODELO` in `content8.py`; the build prints "model chars: 151"), within the 150–200 instruction. Answer-numbering check: keys 1–150 all present, no gaps; the apparent duplicate "2" was a regex artifact (matched "48,2" in Q138's French key "Le taux de cas suspects de grippe est de 48,2.").

## Fact verification (web sources + `date -d`, 2026-12-08)

All confirmed correct except Issue 1 (flu-week dates):

- **LG cyberattack:** detected early Dec 6 (~04:30, suspected ransomware), all plants pre-emptively shut; 7 of 15 resumed Dec 7 ~15:00 after safety checks, remaining 8 sequential; LG CNS cloud intrusion suspected. ✓
- **FC Seoul:** 10-year title, 74 pts (22W 8D 8L), 7th title, Kim Gi-dong manager award, Son Jung-beom Young Player, Lee Dong-kyung MVP, 13 goals 13 assists, 3관왕, Yago top scorer 17 goals, Best 11 seven from Seoul, awards ceremony Dec 7. Nov 28 vs Daejeon 4–1, 27,477 spectators, Son Jung-beom 2 goals. ✓
- **Jeon Do-yeon:** 47th Blue Dragon Best Actress Nov 25 (3rd time), NYFCC Best Actress announced Dec 1 local time (first Asian actress), "Possible Love" (Lee Chang-dong) Korea's submission for 99th Academy International Feature, shortlist of 15 announced local time Dec 15. ✓
- **Films:** Avengers: Doomsday + Dune: Part 3 both open in Korea Dec 16 (Wed), both 12+, ~150 min, two days ahead of North America (Dec 18); Korean SF '밤을 기다리는 사람들' (61 min) also Dec 16. ✓
- **Dongji 2026:** Dec 22 (Tue) 05:50 KST, lunar 11/14, 중동지 (KASI calendar data). ✓
- **Economy:** 2027 budget 825조 won (825조 260억원, +4.1조 vs government proposal 820.9조), passed Dec 2; Nov exports $1,216억, monthly record; Nov CPI +2.7% YoY; 주가누르기 방지법 (PBR <0.8, applies from inheritances/gifts after Jan 1, 2028, 1-year grace). ✓
- **Drone appeal:** Dec 4, Seoul High Court, Yoon Suk-yeol and Kim Yong-hyun each 23 years (1st instance 30 years), general treason (일반이적죄) upheld, motive of inducing North Korean military response to justify martial law. ✓
- **'두번째 시그널':** tvN Mon–Tue 10pm from Dec 7, 8 episodes, Kim Eun-hee, Kim Hye-soo / Lee Je-hoon return, Ahn Jae-hong + Cho Woo-jin join; tvN tested AI replacement of Cho Jin-woong but did not apply it. Episodes 4–5 on Dec 14–15. ✓
- **SBS Gayo Daejeon:** Dec 24–25, KINTEX, 30th edition, first two-night run, 44 teams, audience lottery Nov 19 – Dec 2 23:59. ✓
- **Seoul Winter Festival:** Dec 11 (Fri) – Jan 31, 2027, 52 days, theme '판타지아 서울', venues Gwanghwamun/Cheonggyecheon/Seoul Plaza/DDP/Bosingak/Ttukseom; Seoul Plaza rink opens Dec 18 (Fri), 1,000 won; DDP main media facade Dec 17–31; K-dance finals Dec 19 DDP Oullim Square; sleep contest Dec 20 18:00, 300 participants, DDP Art Hall 1. ✓
- **Hanyang cheating:** Nov 29 essay exam, 20s examinee caught with micro-camera/phone/storage, arrest warrant issued Dec 2 by Seoul Eastern District Court; confessed to Sungkyunkwan Nov 22 and Gachon pharmacy Nov 29 using generative AI; method via phone hidden in restroom. ✓
- **KIA:** Dec 7, Kim Tae-gun (37) 3-year 25억 won FA (quote "열정적인 타이거즈 팬들을 떠올리며 잔류를 최우선으로 생각했다" verbatim), Jeon Sang-hyun 4-year 56억 won non-FA multi-year. ✓
- **K League 2 playoff final Dec 5:** Seoul E-Land lost 0–2 to Daegu (Mokdong). ✓
- **Year-end tax preview:** NTS HomeTax Oct 28 – Dec 18, 2026; real settlement Jan 2027 simplified service; Dec 31 tax-year end. ✓
- **Music:** Code Kunst 6th album 'Prankstar', double title 'Love Is Blind' feat. Jungkook, released Dec 3 6pm, Jungkook recorded ~6 hours standing; Chuu 'Christmas Tree' Dec 8; Kim Ji-woong first EP 'NOISE IN BLUE' Dec 14; Jeonghan (SEVENTEEN) × Yamada Ryosuke 'Afterglow' Dec 14. ✓
- **Weekdays** re-verified with `date -d` (Asia/Seoul): Dec 6 Sun, Dec 7 Mon, Dec 11 Fri, Dec 3 Thu, Dec 8 Tue, Dec 2 Wed, Nov 29 Sun, Nov 28 Sat, Dec 9 Wed, Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Dec 31 Thu — all match the edition.
- **ABSTRACT.txt** (French, single line, no ASCII double quotes): content correct.

## Visual read — all 8 cards (1950×2700 PNGs, read in full)

- **P1:** Clean. Masthead, lead, "Les chiffres" box, contents, word of the week, battery photo + caption, quiz. No overflow, no overlap, footer clear.
- **P2:** Clean except Issue 1 (wrong flu-week dates visible in the article text). Box titles "La grippe en chiffres", "Calendrier de fin d'année", "Contre la grippe" all fit; exercises and dates strip clean; flu photo + caption fine.
- **P3:** Clean. Culture page, Dongji box, Christmas calendar, photo + caption; D2 site re-tested clean.
- **P4:** Clean. TO-FILL placeholder line present as designed; fixtures strip Dec 5/6/9/12 clean; photo + caption fine.
- **P5:** Clean. "Jeunesse en chiffres" box fits; "다음 주 미리보기" French disclosure present; D2 sites re-tested clean.
- **P6:** Clean. Table renders cleanly, "L'économie" fits; "猝期" fix confirmed on the rendered page.
- **P7:** Clean. Clinic notes tight against their quotes; structure box, reader-letter disclosures (Korean + French), 8 phrases with page refs, next-week box. No overflow.
- **P8:** Clean except Issue 3 (7 Chinese headwords in the D-key notes). Keys fill 3 columns ending at 150 with clear space above the footer; 1:1 bottom-strip crop confirms the last line "150. ✓ Texte modèle dans la partie H de cette page (151 caractères)" is unclipped. Q130 "AAA를 봐요" present per standing adjudication.

## Procedural note (disclosure)

While verifying the H model-text character count I imported `content8.py` directly; the module runs its build at import time and **overwrote the shipped `svg/p8-siheom.svg`** (hash changed to `cbe0a70d…`) and wrote two `.pyc` files into the edition's `__pycache__`. I caught this immediately and restored the exact shipped file: copied `p8-siheom.svg` back from the builder's scratch build copy (`scratch-fanout-ko-fr-dec08/build/svg/`, hash `36f48cc6…`, matching the KIT's claimed first-8-hex) and removed the two `.pyc` files I created. Verified after restoration: `svg/p8-siheom.svg` hash is `36f48cc661e44b527e92b16b3dbc77fc4b195852954cd60e32a313d0a3b69f86`, the other seven SVGs still match the KIT hashes, `p8.py compare` is CLEAN again, `freeze.py diff` is back to added CJK 0, and the four deliverable SHAs still match the task spec. No other edition file was touched. (Lesson recorded for myself: never import a content module directly — read the constant from the file text instead.)

## Fix list for the builder (summary)

1. `content12.py:172` — `48주(11월 23~29일)` → `48주(11월 22~28일)` (in-map only; do not touch core). Re-render, re-run gates.
2. `text.md` title — regenerate with title `VOL.8 · Korean text · French explanations` (no leading `# `). Re-verify text SHA.
3. `content34.py:112` and `:232` — replace the 7 Chinese P8 D-key headwords with the French ones listed in Issue 3. Re-render, re-run gates.

**Verdict: NOT FINAL — 3 issues.**
