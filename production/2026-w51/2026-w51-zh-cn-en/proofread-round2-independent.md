# Proofread — Round 2 (independent): W51 zh-cn-en (target=zh-cn, reader=en), VOL.8

- **Edition:** `2026-w51-zh-cn-en` (2026-W51, 14–20 Dec 2026, VOL.8)
- **Proofreader:** independent (did not build or fix this edition). Round 2, 2026-12-08.
- **Checked on:** the shipped artifacts — print PDF, web PDF, 8 SVGs, 8 rendered cards
  (each opened and looked at), `.text.md`, ABSTRACT.txt, KIT, FIX-LOG, build sources.
  Builder self-pass (`proofread-round1-self.md`, CLEAN) was **not** taken on faith:
  every gate below was re-run by this proofreader; every fact below was re-checked
  against fresh sources opened this round.
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-en-r2-dec08/`
  (freeze-diff.json, freeze-base/, d2-scan.py + d2-scan.log + d2v2-*.json,
  print.txt / web.txt / print-layout.txt / web-layout.txt).

## 1. SHA verification (task values — all four match, no stop needed)

| File | Bytes | SHA-256 (measured) | Task value |
|---|---|---|---|
| `La-Lucerna-VOL8-zh-cn-en.pdf` (print) | 17,729,833 | `ab011c87c5ebab07334c843ab02be2321a16d7642ff358c46ad57512d2116231` | match |
| `La-Lucerna-VOL8-zh-cn-en-web.pdf` (web) | 1,309,293 | `e6557be990f804ad2f78d480c38f4ba2384692e97b923a0d7ca6efa689d03e89` | match |
| `2026-w51-zh-cn-en.text.md` | 47,261 | `24b3b3f259d72b60700d0a7fd53d4f1b48f638186550e0c2d6e6e058a5fd1ef8` | match |
| `ABSTRACT.txt` | 439 | `87d3e16aa4f1665b22676c76fbb46004d0f0965267afcf1150d12d7336cff8dd` | match |

Core cross-check (task values): core print `Lucerna-VOL8.pdf` 21,614,646 B,
SHA `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90` — match;
core web `Lucerna-VOL8-web.pdf` 2,698,510 B,
SHA `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273` — match.
Core round-3 FINAL, 0 issues (see `core-zh-cn/proofread-round3.md`).

## 2. Full read — all 1,417 lines of `.text.md`, P1–P8 in order

- **Chinese body:** headlines, articles, boxes, stems, keys, model text all read.
  No spelling/typo, truncation, duplicated word, or broken sentence found.
  Simplified Chinese throughout; no Traditional-only character in the issue.
- **English explanation layer:** masthead tagline/kicker/badge, footer
  (`SIMPLIFIED CHINESE WEEKLY VOL.8`, `Page N of 8`), band subs, notes boxes,
  word-box glosses, checklist glosses, chart note, P7 column sentences,
  exercise instructions, key notes, `Answers on page 8`, type names — all
  English, all grammatically clean, all consistent with the Chinese they gloss.
  No leftover Chinese furniture (`checks.py` PASS; old-furniture strings 0×).
- **Golden sentences:** all 8 occur exactly 2× (article + P7 list), page refs
  correct: 预售破亿 (p.1), 去之前，先看公告 (p.2), 三餐四季 (p.3),
  先看出发，再看过弯 (p.4), 先考这一轮 (p.5), 曲线第一次拐了头 (p.6),
  词元登顶 (p.7), 先看数字，再看说法 (p.6).
- **TO-FILL ×3:** all present and boxed — P3 Star Awards results (Dec 20 eve),
  P4 PMGC/PGC champions (finals end Dec 13), P5 post-exam reactions (Dec 20).
  Chinese notice + English line each; nothing stated as fact; no invented values.
  (P4 English line omits "Do not invent." — see Observation O2.)
- **ABSTRACT.txt:** single line, English, 439 B, no ASCII double quotes; real
  topics (Avengers 5 presales, Harbin Ice and Snow World, UNESCO Chinese cuisine,
  Star Awards, luge/CBA, 3.47m postgraduate applicants, 2026 buzzwords led by
  Token) + A2–B2 + 150 exercises. ✓
- **No internal labels:** no `TODO` / `2026-w51` / `W51` in any visible SVG text
  (the only `W51` byte-hits are random substrings inside base64 image data,
  same as in the core). No `cover` misuse: sole `\bcover\b` is the legitimate
  verb in key note 19 ("Presales cover entry from Dec 24.").

## 3. All 150 answers re-verified by hand (stem vs article/chart, key-by-key)

- **Numbering:** 1–150 continuous, no gap/dup; by page 10/18/18/18/18/18/12/38;
  by level A2 60 / B1 64 / B2 26; by type Sentence completion 69 /
  Multiple choice 49 / Vocabulary matching 20 / Cloze choice 11 / Writing 1.
- **Arithmetic re-derived:** 474−343=131 ✓, 474−347=127 ✓, 347−343=4 ✓,
  4/343≈1.2% ✓, 347−335=12 ✓, 41+3+2=46 ✓, 474−438=36 / 438−388=50 /
  388−343=45 (three falls sum 131) ✓.
- **Matching sets re-derived letter-by-letter:** P2 D (25=b, 26=a, 27=c, 28=d),
  P3 D (43=b, 44=c, 45=a, 46=d), P4 D (61=b, 62=d, 63=a, 64=c),
  P5 D (79=b, 80=d, 81=c, 82=a), P6 D (97=c, 98=d, 99=b, 100=a) — all ✓.
- **True/false (113–120), big quiz (121–130), complete (131–140),
  read & answer (141–146), in conversation (147–149):** each key checked
  against its stem + article passage; all ✓. Spot highlights: Q58=6 (six Dec 14
  CBA games, table + article agree), Q59=4 (Beijing Dec 14/16/18/20),
  Q115=B (Jan 5 is the festival ceremony, not the park opening),
  Q119=B (347万 is more than 2026, not less).
- **Model answer Q150:** 132 characters counted from the text file
  (9+36+22+27+25+8 + punctuation), inside the 120–180 range; verbatim in the
  print PDF ✓. Q150 key is the open-task `✓` representation, correct.
- **Cross-page references:** contents box (2 冰雪/AI, 3 中餐/星光, 4 雪橇/CBA,
  5 考研, 6 考研人数, 7 词语, 8 测验) matches the actual pages; "Answers on
  page 8" ×5 (P2–P6) correct; P8 "by page" key headings correct.
  (P1 band sub "see pages 2, 3 and 5" — see Observation O1.)

## 4. Facts & dates re-checked against fresh sources (this round, 2026-12-08)

- **Weekdays (`date -d`, Asia/Shanghai):** Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu,
  18 Fri, 19 Sat, 20 Sun, Dec 1 Tue, Dec 2 Wed, Dec 4 Fri, Dec 5 Sat,
  Dec 6 Sun, Dec 7 Mon, Dec 12 Sat, Dec 13 Sun, Dec 31 Thu, Jan 5 2027 Tue,
  Nov 27 Fri, Nov 13 Fri, Nov 6 Fri, Nov 19 Thu, Dec 22 Tue — every weekday
  printed in the issue matches.
- **2026十大流行语 (咬文嚼字, released Dec 1):** fresh search confirms the list
  in exact order — 1 词元, 2 手搓, 3 ××友好型, 4 新大众××, 5 夯爆了,
  6 不烧心, 7 中国购物开箱, 8 大结果, 9 一人公司, 10 中式DNA觉醒; five
  AI-related (词元、手搓、××友好型、新大众××、一人公司); 画地为牢 did not
  make the list and its omission drew public discussion. Keys 101–112 all ✓,
  incl. Q109=C (five), Q111=A (debate, not unanimous), Q112=中式DNA觉醒.
- **中餐申遗 (Xinhua/Sina, Dec 1):** 21st session of the UNESCO ICH committee,
  Xiamen, Dec 1; 46 projects total, world #1; 82 sub-items. Keys 29/30/34/35/
  36/39 (=21) ✓. 41/3/2 split sums to 46 ✓.
- **复联5 (Sina/灯塔专业版）:** presales from Dec 4 ("提前12天"), past ¥100M
  by Dec 5 21:06; mainland release Dec 16 (Wed), two days ahead of North America.
  Keys 1–10 ✓. Endgame ¥44.06亿 is cumulative incl. the Sept 2026 re-release
  (¥42.5亿 + ¥1.57亿 re-release) — matches the contemporary Sina phrasing.
- **考研 (Ministry of Education, Nov 13):** 347万 applicants, +4万 vs 2026,
  +1.2%; series 474/438/388/343/347; exam Dec 19–20; Guangdong 19.05万.
  Keys 65–78, 83–96 ✓. Chart bars on P6 are proportional to the numbers.
- **CBA fixtures:** Dec 14 six games, Dec 16 Liaoning–Beijing, Dec 18
  Tianjin–Beijing + Jiangsu–Liaoning, Dec 19 Guangdong–Beijing BG,
  Dec 20 Beijing–Liaoning — already verified against scoremania/Sportradar by
  core round 3; this edition's table + article + keys are byte-identical to the
  core (freeze diff), so no re-verification gap arises from the fan-out.
- **Harbin / Star Awards / luge / esports:** same — core-verified facts,
  inherited byte-identical (freeze diff §6); no fan-out change touches them.

## 5. Visual check — all 8 cards opened and looked at

- **P1:** clean. Word of the week is 2 lines ("「预售」 yùshòu — tickets on
  advance sale. / Buy before the film opens — that is 预售。"), no rule
  crossing — fix F1 verified visually on the card, not just in the log.
  Masthead, badge pairing, kicker, quiz row, photo + caption, footer all clean.
- **P2:** clean. Notes box, word cards, "Remember the sentence", exercises
  A–D, "And you?" + English translation, footer clean.
- **P3:** clean. TO-FILL box (with "Do not invent."), culture dates,
  "And you?" + English, exercises clean.
- **P4:** clean. Fixtures table: all 6 Dec 14 games on one line; TO-FILL box;
  match-words box; exercises clean. The luge photo's right-edge crop ("van…")
  is in the source photo itself, unchanged from the core.
- **P5:** clean. Word boxes + checklist glosses, exam dates, TO-FILL box
  (with "Do not invent."), exercises clean.
- **P6:** clean. Chart bars proportional; English chart note; key points,
  three questions, "And you?" clean.
- **P7:** clean. Three columns, error clinic (English notes inside the column,
  tight to their quotes), sentence frame, readers' corner (example letter +
  deferral disclosure + English editor's note), golden phrases with page refs,
  VOL.9 teaser, footer clean. The two spill_sweep OBSERVE items for the
  sentence-frame box ('而是', '… — not X, but Y.') sit inside the box on the
  card — the quote above the frame line, as designed; not a spill.
- **P8:** clean. Sections A–F, model answer, all 150 keys readable, entry 150
  clear above the footer rule, footer clean.

## 6. Gates — all re-run by this proofreader (tools venv python)

| Gate | Result |
|---|---|
| SHA check (4 files) | **Pass** — all match task values (§1) |
| Freeze baseline (core self-reproduction) | **8/8** SVGs byte-identical; core integrity intact (shipped core SVGs unchanged) |
| Freeze diff core vs edition (`--strict-cjk`) | **Pass** — added CJK 0 on every page; 48 added Latin strings, all adjudicated (§7); removed strings are the Chinese explanation layer + re-wrap fragments |
| p8.py extract | **150/150** noted set |
| p8.py compare vs core | **CLEAN**, missing=[], extra_count=0, keydiff=[] |
| Occlusion audit | selftest OK (all 6 planted classes fired), **0 flags**; NEW vs core 0 |
| boxtitle_check.py | 56 titles, 569 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| spill_sweep.py | 36 boxes, 95 candidates, **0 SPILL**, 95 OBSERVE (eyeballed on cards, §5) |
| pdftotext print vs web | **byte-identical** (43,965 B plain; 95,250 B `-layout`) |
| checks.py | **PASS** (phrases 2×8, badge 1, footer ×8, TO-FILL 6, no forbidden strings) |
| pdf_edge_scan.py | 8 pages, **0 TOUCH, 0 NEAR** |
| P8 last baseline (measured, not flow cursor) | SVG text y=**2537.12** ("DNA.", last line of Q112 key); PDF span origin **1902.84 pt** (= 2537.12 × 0.75); Q150 key line y=2490.96; footer rule y=2596; clearance **58.88 px = 44.16 pt**; P8 min font **9.975 pt** (≥ 9.75 floor) |
| D2 junction re-scan (own run) | print **814** / web **814** / core-print **892** small-gap Latin–CJK adjacencies; **0 SPACE** verdicts; NOSPACE 369 (identical count in edition and core); edition-new UNMATCHED **0**; D2 fix present in edition `svglib.py` |
| Core inheritance | freeze diff proves the core layer is byte-identical to FINAL core except the 41-entry English explanation layer + D2 fix + F1 shortening; no article/stem/headline/key added or removed |

## 7. Freeze-diff adjudication (48 added Latin strings, read in full)

- P1 (14): masthead/kicker/badge/footer furniture + "Wednesday, Dec 16 —
  opens in mainland China, two days ahead of the world." + word-of-week gloss
  "Buy before the film opens — that is " + re-wrap fragment "预售。" (F1).
- P2–P4 (2 each): footer strings only.
- P5 (10): checklist glosses + word-box glosses + re-wrap fragment "先考这一轮".
- P6 (4): English chart note (2 fragments) + footer strings.
- P7 (12): B1/B2 column English sentences + re-wrap fragments
  (「手搓」/不烧心/手搓？/词元/词元登顶).
- P8 (2): footer strings only (P8 key notes are byte-identical to the core —
  the core already carried them in English).
- Per-page CJK multiset accounting is 0 added on every page. No new fact,
  no new number, no new exercise content was introduced by the fan-out.

## 8. Observations (not issues — inherited core wording or non-blocking)

- **O1 — P1 band sub "Avengers, exams & ice — see pages 2, 3 and 5".**
  Inherited verbatim from core FINAL (same line in core + all zh-cn fan-outs).
  The three pages are real content pages (ice p.2, culture p.3, exams p.5),
  but the mapping to the three named topics is loose — Avengers is the P1
  headline itself, not on p.3. Ambiguous teaser wording, not a false factual
  claim; the contents box gives the exact page mapping. No fix is possible
  inside the fan-out (freeze requires core-identical text). Not counted.
- **O2 — P4 TO-FILL English line omits "Do not invent."** P3/P5 English lines
  carry it; P4 reads "TO-FILL: PMGC/PGC champions, to be filled before press
  time." only. The Chinese 不得预写 is present in all three boxes, so the
  instruction is unambiguous. Same wording inconsistency core round 3 recorded
  as an observation. Not counted.
- **O3 — Three keys test facts not stated in the issue's own articles.**
  Q39 (21st session), Q111 (画地为牢落选）, Q112 (tenth buzzword 中式DNA觉醒）.
  All three facts were verified TRUE against fresh external sources this round
  (§4). Inherited from core FINAL; the fan-out cannot add the facts to the
  articles without breaking freeze. Recorded for the coordinator; not counted
  as a defect of this edition.
- **O4 — P8 key 55 note: "Guangdong host Beijing BG on Dec 19."**
  "Beijing BG" is CBA shorthand for 北控 (Beijing Royal Fighters / Beikong);
  understandable, not wrong. Not counted.
- **O5 — P4 article: "电竞总决赛也在这个周末打" (finals Dec 11–13).**
  Dec 11–13 is the weekend before the issue week; at press time (Dec 7) it was
  the coming weekend. The dates are explicit and correct everywhere else
  (article, fixtures note, sports-dates box, TO-FILL). Loose wording inherited
  from the core. Not counted.

## 9. Issues

None.

**Verdict: FINAL — 0 issues.**
