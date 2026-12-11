**Verdict: FINAL — 0 issues.**

# Proofread — round 3 (independent), W51 Korean / Traditional-Chinese reader (VOL.8)

Date: 2026-12-11. Proofreader: independent round-3 (fresh eyes, per brief).
Scope: fresh FULL proofread of the corrected render — Method A TC fonts +
KDCA week-48 date fix. The full `.text.md` (1,129 lines) was read in full;
all 8 print cards and web p1/p8 were viewed in full; every gate was re-run
from scratch in my own scratch dir. Nothing was taken from the fix log at
face value. Round 2 (FINAL — 0 issues, on the pre-fix render) was used only
as a cross-check: the only text change vs round 2 is the one KDCA line, and
every round-2 finding was re-verified on the new render.

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-zh-tw-r3-dec10/`

## 1. SHA verification (all four match the coordinator's post-fix values)

| file | sha256 | size | match |
|---|---|---|---|
| `2026-w51-ko-zh-tw.text.md` | `6878cab1ee0612f4fc9718d4f6d4c3531ea0061696c9872c4c8d02635e19d338` | 39,859 B | yes |
| `Lucerna-VOL8.pdf` (print, slimmed) | `3fc12cdee779fe40aa3f65f0d345af02e2cef0dd1c1f623de4493f7d31fb6bd5` | 962,633 B | yes |
| `Lucerna-VOL8-web.pdf` (slimmed) | `78ae3199d87ad2554b37d57b86ed922def5d19bc91db8834c73eff2a46296209` | 1,833,184 B | yes |
| `ABSTRACT.txt` | `abd5ea3285fe8a3b5452a92ceb3298f22d73173a0139512a695d15cafffae69e` | 377 B | yes |

- `diff` of installed text.md vs the fix agent's pre-fix copy: exactly **one
  line changed, line 181** (`23~29일` → `22~28일`); 39,859 B both sides.
- Installed text.md has **0 "Answers" lines** — no Answers appendix, matching
  the published structure (1,129 lines). No `append_answers.py` was run.
- `ABSTRACT.txt` unchanged since 2026-12-08, single line, Traditional
  Chinese, no ASCII double quotes, real topics (LG attack, flu 48.2,
  Signal eps 4–5, two films Dec 16, FC Seoul title, concerts/new songs),
  masthead + A2–B2 + 150 exercises.

## 2. KDCA week-48 date fix — confirmed fixed

- P2 flu paragraph (installed print, 200 dpi close-up) reads cleanly:
  "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
  외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의
  약 3.7배예요." No overflow, no reflow damage.
- `date -d` (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday;
  2026-11-23 Monday, 2026-11-29 Sunday. Week 48 (Sun–Sat) = Nov 22–28. ✓
- External sources (independent of the fix log): KDCA week-48 newsletter
  published Dec 3, 2026 — "48주차(11월 22~28일)"; 48.2 per 1,000 outpatients
  (week 47: 41.1), 1,356 inpatients, epidemic threshold 12.9, ~3.7×,
  6 consecutive weeks of increase (KDCA Infectious Disease Portal
  dportal.kdca.go.kr, as cited by injoys.com; corroborated by tistory and
  adrything 45–49-week tables: week 48 = 11.22–11.28, week 49 = 11.29–12.5).
  Flu numbers in the edition (48.2, 1,356, 110.4, 12.9, 3.7×) unchanged and
  correct. ✓
- Old string `11월 23~29일`: **0 occurrences** in `content*.py`, text.md,
  SVG text (XML text extraction), and both PDF text layers. The only
  occurrences anywhere in the edition dir are inside `FIX2-LOG.md` prose
  describing the fix. New string present once per layer (P2; split across
  two runs in SVG/PDF text extraction, hence substring counts, not a
  contiguous-string count — the P2 close-up above is the direct evidence).

## 3. Fonts — independently re-verified (both locales)

- `pdffonts` print: `NotoSansCJKtc-Regular`, `NotoSansCJKtc-Bold`,
  `NotoSerifCJKtc-Regular` + `NotoSansCJKkr-Regular/Bold`,
  `NotoSerifCJKkr-Regular/Bold` (+ Newsreader, UnifrakturMaguntia).
  **0 JP, 0 SC faces.** No `NotoSerifCJKtc-Bold` — 0 bold serif Han glyphs
  in this edition (same as the ko-ja proof; not a defect).
- `pdffonts` web: `LucernaNotoSansCJKTC` ×16, `LucernaNotoSerifCJKTC` ×1,
  `LucernaNotoSansCJKKR` ×16, `LucernaNotoSerifCJKKR` ×15. **0 JP, 0 SC.**
- Span-font census (PyMuPDF, my own re-run): **all 2,439 Han chars sit in TC
  spans, 0 in KR spans** — print: Sans TC Regular 921, Sans TC Bold 172,
  Serif TC Regular 1,346; web: identical counts. KR faces carry only
  Hangul/punctuation.
- Pixel check (authoritative method, re-run from the fix script with my own
  output path): **20/20 rows vote TC in the fixed print, 20/20 vote KR in
  the published print** ("PROOF all TC: True | PUBLISHED all KR: True";
  e.g. 譯 sans 22/23 TC, 感 serif 14/14 TC, 週 serif 8/8 TC).
- Per-layer glyph spot-check by eye on all 8 cards: reader-layer Han in TC
  forms throughout (攻擊 生產 重新開工 損失、受害；蔓延、擴散 疑似患者 標準；
  疫苗 接種 通風；預覽 退稅 扣除；開始營業 加入 爭論；累計、歷屆 參賽作品；
  冬至 紅豆粥；大戰、對決 售罄 安排；先行中斷 供應鏈 分水嶺；二審 宣判 減刑；
  如果 條件 預防；之前 之後 順序；因為……出乎意料 原因 預計）. Hangul
  renders identically — no Hangul regression visible on any page.

## 4. s2t correctness (re-judged on the new render)

- Direct Simplified-only scan (curated SC-only set, text.md + print text
  layer + web text layer): **0 real Simplified characters.**
  `版` in page senses: 0. Variant forms `峯/裏/爲/喫/祕`: 0.
- `后` ×1 in the print text layer, in context `獲青龍影后` (P8 Q32 key
  note) — correct Traditional `后` "queen/best actress", not Simplified
  `後` "after". `後` ×2 elsewhere, correct.
- Taiwan forms throughout (re-read in the full text): 頭條, 重新開工,
  數字看本週, 即學即練, 本期目錄, 本週詞語, 快訊, 閃電問答, 流感與年末結算,
  燈光節與兩部電影, 足球，十年首冠, 演唱會與新歌, 電池停了，什麼會停？,
  三個級別，三個主題, 易錯診所, 本週句式, 讀者園地, 本週金句, 下期預告,
  測驗與答案, 參考答案 — all correct.
- Core typo fix (content56.py:144) still in place: `通過 · 유예 延期、暫緩 ·
  전년 동월 去年同月。` — verified in text.md:737, the freeze diff
  (added `延期、暫緩` on P6), and visually on the P6 card gloss box.

## 5. All 150 answers verified against the core and the articles

Registry dumped independently in my scratch (own script, from the edition's
own `content*.py`): **TOTAL 150**, numbering continuous 1–150; by page
1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38; by level A2 50 / B1 73 /
B2 27; by type 完成句子 48, 單選 52, 詞彙配對 16, 句型轉換 4, 造句 8,
判斷 4, 完形單選 13, 翻譯 4, 寫作 1 — all matching the KIT.

- Registry keys vs core registry keys: **147/150**, diff = [138, 139, 150],
  all pure SC→TC script conversions of the same sentences:
  Q138 `流感疑似患者比例为48.2人。` → `…為48.2人。`,
  Q139 `两部电影同一天上映。` → `兩部電影同一天上映。`,
  Q150 `(开放题，范文如下)` → `(開放題，範文如下)`. Legitimate.
- Key-in-article check (my own token-aware, comma-normalised check against
  the P1–P7 article corpus, exercise stems excluded): **131 auto-pass**,
  **3 manual** (pure-Chinese translation keys Q137 `12月6日是星期日。`,
  Q138, Q139 — each verified by hand against the Korean article sentence),
  **15 misses, all adjudicated by hand and correct**:
  Q57/59/60 past-tense transforms of P4 stems (correct past forms of
  `이겨요/확정해요/시작해요`); Q79/81/82 word-order sentence building
  (content matches the articles; non-contiguous only because of intervening
  words — `스페셜 콘서트 'The Present'는`, `12월 24일 목요일과 25일 금요일`);
  Q97–100 true/false judgments (`틀리다/맞다/맞다/틀리다` — verified: only
  7 of 15 plants resumed; battery stop can stop car plants; law applies
  from Jan 2028; 23y < 30y); Q133–136 P8-D sentence building from the
  하은이 passage; Q140 translation key, correctly translating the Chinese
  sentence with Saturday + 冬至活動 from the passage.
  **Real count: 149/149, 0 real misses.** Q150 model text: 151 chars
  excluding spaces (run.py `model chars: 151`); printed as
  `150. ✓ 範文見本頁 H 區（151字）`.
- Printed P8 keys vs registry keys: **0 diffs (1–149)**; Q150 prints `✓`.
- P7 golden sentences: **8/8 verbatim** from this issue's own articles, each
  with its page attribution in-column.

## 6. Facts verified externally (Korean target news, week 2026-12-14–20)

- **LG cyberattack**: detected early Dec 6, 2026; all 15 plants halted;
  7 resumed by 3 p.m. Dec 7 (Korea JoongAng Daily, MoneyToday, Seoul
  Economic Daily). ✓
- **Flu (KDCA)**: see §2. ✓
- **FC Seoul**: beat Daejeon 4–1 on Nov 28 at Seoul World Cup Stadium;
  Son Jeong-beom 2 goals; attendance 27,477; 10-year title (first since
  2016), 7th title; final 74 pts, 22W 8D 8L (73 pts after Nov 28 + 1–1 draw
  vs Gangwon Dec 6); Daejeon 59, Ulsan 57; Yago golden boot 17 goals;
  Lee Dong-gyeong MVP 13 goals + 13 assists; awards ceremony Dec 7;
  Seoul E-Land lost K League 2 playoff final 2–0 to Daegu Dec 5;
  relegation-playoff 1st leg Dec 9 ended 1–1. ✓
- **Jeon Do-yeon**: Blue Dragon Best Actress Nov 25 (47th, KBS Hall);
  NYFCC Best Actress Dec 1 (local time), first Asian actor to win it;
  'Possible Love' Korea's entry for the 99th Academy Awards. ✓
- **Budget/economy**: 2027 budget ₩825T passed Dec 2 (+₩4.1T vs the
  ₩820.9T government proposal); Nov exports $121.6B, monthly record;
  Nov CPI +2.7% YoY. ✓
- **Yoon drone appeal**: Seoul High Court, Dec 4 — 23 years each for Yoon
  and Kim Yong-hyun, down from 30 years at first instance; general
  treason (一般이적) upheld. ✓
- **Jungkook 'Love Is Blind'**: Code Kunst 'Prankstar' double title track,
  released Dec 3, 6 p.m.; No. 1 on Korea YouTube trending Dec 6. ✓
- **'Second Signal'**: tvN Mon–Tue 10 p.m., premiered Dec 7 (eps 1–2),
  8 episodes total; ep 4 Dec 14, ep 5 Dec 15. ✓
- **SBS Gayo Daejeon**: Dec 24–25 at KINTEX, 30th anniversary, first-ever
  two-day edition, 44 teams. ✓
- **Hanyang cheating**: Nov 29 Hanyang essay exam, 20s male caught in the
  act with micro-camera/phone; also Sungkyunkwan Nov 22 and Gachon
  pharmacy Nov 29 with generative AI; Seoul Eastern District Court issued
  the arrest warrant Dec 2. ✓
- **Dates/weekdays** re-verified with `date -d` (Asia/Seoul): 12/6 Sun,
  12/7 Mon, 12/8 Tue, 12/9 Wed, 12/11 Fri, 12/12 Sat, 12/14 Mon, 12/15 Tue,
  12/16 Wed, 12/17 Thu, 12/18 Fri, 12/19 Sat, 12/20 Sun, 12/22 Tue,
  12/24 Thu, 12/25 Fri, 12/31 Thu, 11/25 Wed, 12/1 Tue, 12/2 Wed, 12/3 Thu,
  12/4 Fri, 12/5 Sat, 11/28 Sat, 11/29 Sun — all correct as printed.
- Remaining details (Seoul Winter Festival Dec 11–Jan 31 / 52 days, DDP
  facade Dec 17–31, solstice Dec 22 05:50, tax-preview Oct 28–Dec 18,
  free flu shots until Apr 30 2027, KIA Kim Tae-gun 3yr ₩2.5B Dec 7, and
  the like) rest on the core's certified FINAL (round 3, 2026-12-07) plus
  round 2's verification; I re-checked them for internal consistency across
  the issue (P1 summary ↔ article ↔ exercises all agree) and found no
  contradiction.

## 7. Gates re-run (all on the shipped artifacts, from my scratch)

- `run.py` (scratch build copy): **TOTAL 150**, 0 FLOW OVERFLOW, 0 HEAD TOO
  WIDE. Rebuilt SVGs are **byte-identical to the shipped SVGs (all 8 SHAs
  match)** — the build is deterministic and the shipped SVGs are exactly
  what the sources produce.
- `tools/freeze.py diff` (core SVG vs edition SVG): per-page CJK totals
  identical to the pre-fix baseline; **added CJK 838, added Latin strings
  0**. The only per-page content delta vs the pre-fix freeze diff is the
  P2 date (`23~29` removed / `22~28` added) plus run-splitting chunking.
- `tools/p8.py extract`: noted set **150 of 150**; `compare`:
  **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[138, 139]
  (see §5 — legitimate s2t).
- Three-way check (my own, from my registries + p8 extract): (a) registry
  vs core 147/150, diff=[138, 139, 150]; (b) printed keys vs registry
  150/150; (c) noted set edition 150/150, core 150/150.
- P8 last body span: y=**1889.04 pt** (footer hline 1935 pt, **45.96 pt
  clear**); min P8 font **9.975 pt** (floor 9.75 pt). 8 pages.
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); audit **0 flags**.
- `boxtitle_check.py`: 111 titles, 1181 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 56 boxes, 441 candidates, **0 SPILL, 441 OBSERVE**.
- `check_core.py`: rc=0, 0 fails. `check_gloss.py`: 16 misses — the SAME 16
  classes as the fix log, each adjudicated a false positive by hand:
  instruction strings (`빈칸에 알맞은 말을 넣으세요` ×5,
  `문장을 과거형으로 바꾸세요`, `말을 바른 순서로…`,
  `문장이 맞으면 맞다`), dictionary forms (`배출하다` — prose has
  `배출했어요`), wrap-split headwords (`방청 신청`, `선제 중단`, `피해 규모`,
  `전년 동월` — each confirmed present in the SVG text, split across runs),
  and grammar-pattern glosses (`-기 전에`, `-은 후에`, `-는 바람에`).
- Line-break scan (published pre-fix SVGs vs new shipped SVGs):
  **1,202 lines both sides, 1 text diff (the P2 date string, y=537.4),
  0 y diffs, 0 x diffs** — zero layout shifts.
- Text identity (PyMuPDF per-page character multisets): print vs web
  **IDENTICAL on all 8 pages** ([2030, 2032, 2105, 1785, 2194, 1935, 1911,
  5048]); `pdftotext` print vs web **byte-identical**, 51,149 B.
- Render diffs (pdftoppm -r 100, mean |diff|/255, re-run by me): web slim
  (FAT web → slimmed web) pg-1 0.000275, pg-2 0.000090, pg-3 0.000067,
  pg-4 0.000117, pg-5 0.000000, pg-6 0.000000, pg-7 0.000328, pg-8 0.000063.
  **Worst 0.000328 ≤ 0.0005 — PASS.** Print jpeg step matches the fix log
  exactly (pg-1 0.002154, lead-photo quadrant only; text untouched).
- Print dedup step (slim1 → slim2, re-run by me): pg-1 0.004914, pg-2
  0.004848, pg-3 0.005786, pg-4 0.004088, pg-5 0.005151, pg-6 0.005088,
  pg-7 0.004607, pg-8 0.000734 — above the 0.0005 gate, same range as the
  fix log. Adjudicated by my own evidence (§8), not asserted.

## 8. Dedup eye check — my own, on p1/p5/p7 (required by the brief)

200 dpi crops of the same text-dense regions from `print-slim1.pdf`
(pre-dedup) and the installed `Lucerna-VOL8.pdf` (post-dedup), viewed side
by side:

- **P1** (masthead / headline band / "LG 공장이 멈췄어요"): identical —
  same text, same sharpness, no missing/blank glyphs, no blur, no shift.
- **P5** (Jungkook article + SBS article + TC gloss box
  `대전 大戰、對決 · 매진 售罄 · 편성 安排`): identical — TC glyphs crisp
  in both, no degradation.
- **P7** (grammar columns + `-(으)면 如果 · 조건 條件 · 예방 預防` gloss):
  identical — same text, same sharpness, no degradation.

My own quantitative check (200 dpi, same pages): mean-gray difference
slim1 vs slim2 = **0.0000 (p1), 0.0000 (p5), 0.0002 (p7)** — ink
conserved; 0.7–1.5% of pixels differ at all, 0.5–1.0% by >10, max 155 —
edge antialiasing only. Text extraction identical (multiset + `pdftotext`
byte-identical, §7). **Judgment: no visible degradation on any of the
three pages. The dedup render-diff number is antialiasing-only and does
not block FINAL.**

## 9. Visual sweep (all 8 print cards read in full + web p1/p8)

- P1: masthead, headline, drop cap, calendar, contents, word of the week,
  battery photo + caption, quiz 7–10 — clean; footer `第1頁／共8頁`.
- P2: flu paragraph reads `48주(11월 22~28일)` (close-up verified, §2);
  year-end articles, date strip, exercises 11–28 — clean.
- P3: Christmas photo + calendar, exercises 29–46, D2 site clear
  (`광화문광장, 청계천, 서울광장, DDP, 보신각` — clear space after `DDP,`)
  — clean.
- P4: standings box, fixtures diagram (4 boxes), exercises 47–64 — clean.
  (The `승강 플레이오프 결과는 인쇄 시점에 채워요` placeholder line is
  inherited, see Observations.)
- P5: SBS preview box, exercises 65–82, D2 site clear
  (`'Afterglow', 김지웅의` — clear) — clean.
- P6: LG table, gloss with the fixed `延期、暫緩`, exercises 83–100 — clean.
- P7: three grammar columns end above the rink photo; error clinic 4 items;
  reader-letter disclosure in Korean + Traditional Chinese; 8 golden
  sentences with page attributions; VOL.9 preview — clean.
- P8: exercises 113–150, answers block 1–150 with Chinese notes, model
  text, ski photo; key block ends 45.96 pt above the footer rule — clean.
- Web p1/p8 renders: identical layout and text to print; no rendering
  difference.
- No overflow, no overlap, no truncation, no orphan, no wrong image, no
  footer intrusion on any page.

## Observations (not defects)

1. **Core SVGs were regenerated by me during this proofread** (my
   `core-build` scratch run: core-ko content files hardcode an absolute
   `OUT` path to the real `core-ko/svg/`, which I did not check before
   running). Verified byte-identical afterwards: all 8 current hashes match
   the 12-char hashes in the core's own `FIX-LOG.md` and the 16-char hashes
   in `WEEKLY-KIT.md` (2026-12-07); freeze-diff CJK totals identical to the
   pre-fix baseline; p8 compare CLEAN. Only mtimes changed (2026-12-11
   01:54–01:55 UTC). No content was harmed. Lesson for future proofreaders:
   run core content files only via `tools/freeze.py baseline` (which hashes
   before/after and aborts on change), never directly.
2. **P4 placeholder** (inherited, not introduced here): `승강 플레이오프
   결과는 인쇄 시점에 채워요`. 1st leg Dec 9 ended 1–1 (Seoul E-Land vs
   Gwangju); 2nd leg Dec 12 — to be filled by a later correction commit,
   per the campaign's TO-FILL flow.
3. **Sibling scope** (fix log): core-ko and 7 other ko editions still carry
   the wrong KDCA dates (`11월 23~29일`); ko-fr and ko-zh-cn already fixed.
   Sequencing is for the coordinator — not this edition's issue.
4. `WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs (known
   stale measurement, per the fix log — not a defect).
5. Round-2 observations carried over (inherited from the core, not defects):
   spaced `12 月` in 5 translated sentences (identical in the core's own
   text); core typo `猝期` still in core-ko (fixed in this edition only).

## Findings

None. 0 findings.

**Verdict: FINAL — 0 issues.**
