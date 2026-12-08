# Independent proofread round 1 — W51 zh-tw-en (VOL.8)

- Date: 2026-12-07. Proofreader: independent subagent (did NOT build this
  edition, did NOT do the builder's self-proofread).
- Method: verified both PDFs by SHA before starting; extracted both PDFs
  with PyMuPDF and read all 8 pages' visible text end-to-end; viewed all 8
  rendered cards (`cards/*.png`) visually; verified ALL 150 printed keys
  against their stems and the article text; re-ran every gate myself
  (run.py, checks.py, freeze baseline + diff, p8 extract + compare,
  occlusion audit, boxtitle, spill sweep); re-checked headline facts
  against FRESH web sources (not the builder's notes, not the trend pool);
  re-checked weekdays with `date -d`.
- Scope: build-4 SVGs + rendered print/web PDFs. No edition source was
  edited. No commit, no push, no render lock touched.

## PDFs verified (SHA-256, before starting)

- Print `Lucerna-VOL8-zh-tw-en.pdf`: 12,082,075 B, SHA-256
  `aa0bd0f236cdfadd982c53f1dd981ed578dece622f8d22440c21331b313aa1ab`,
  8 pages, 1462.5×2025 pt — matches the task brief exactly.
- Web `Lucerna-VOL8-zh-tw-en-web.pdf`: 2,191,145 B, SHA-256
  `eca3aec24037b03aace887a952c54ffe9e28a363543e39052e5617dc64f3a697`,
  8 pages, 1462.5×2025 pt — matches the task brief exactly.
- `.text.md` SHA-256
  `7452fff99a31a5479762e73301cac377c25e0b874c6dd628cf3cd47b87cabfd6`
  (54,809 B) — matches the builder's claim.
- Print vs web text: byte-identical (PyMuPDF extraction, 30,930 chars
  each). Font minima, both PDFs: [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75] pt — identical to the core; 0 spans below the
  9.75 pt floor.

## Gates re-run by me (all green)

- `run.py`: RC=0, TOTAL 150, zero warnings. By level A2 44 / B1 74 /
  B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子
  54 / 配對 16 / 完形單選 12 / 寫作 1 — identical to the core.
- `checks.py`: PASS — 8 P7 quotes exactly 2×, SIMP_ONLY_HITS [],
  chart dots P4 [188.0, 483.88, 1075.62, 1371.5], P6 [188.0, 385.25,
  582.5, 977.0, 1371.5].
- `freeze.py baseline` (correct invocation, `--core-svg` = this
  edition's own svg dir): **8/8 SVGs byte-identical**, produced hashes
  identical to the builder's build-4 hashes
  (p1 `868e1afe3fa7d0cc`, p2 `1c910397a8c9cb66`, p3 `8cc666831876cb7f`,
  p4 `951b3dcfdd5fa899`, p5 `be1b118e4bcfa958`, p6 `282aa50d26dff9aa`,
  p7 `f39528ea6dfe5a04`, p8 `33db951792f9e9d9`). NOTE: my first
  invocation mistakenly pointed `--core-svg` at the CORE svg dir and
  reported 0/8 — that was my invocation error, not an edition defect:
  it compared the edition build against the core's shipped SVGs. The
  correct run is 8/8; the shipped core SVGs were verified unchanged by
  the run.
- `freeze.py diff --strict-cjk` vs core: rc=1, ADJUDICATED PASS — the
  only added CJK is 英/語, 18 chars total (P1 badge 4 + one per page
  footer 2×8 = P1 4 / P2–P8 2 each). Added Latin strings 379 = the
  English explanation layer (expected for a fan-out). I adjudicated
  this independently of the tool: every added CJK string in a naive
  multiset diff is either a substring of a core string (a re-wrapped
  fragment of an inline Chinese term — film titles, P7 vocab words,
  quotes, names) or the badge/footer allowance; the only CJK
  character present in the edition and absent from the core is 英
  (in 「英語講解」).
- `p8.py extract`: 150/150, edition and core. `p8.py compare` vs
  core: **CLEAN** — missing [] extra_count 0 uncertain [] keydiff [].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent), **0 flags**; core 0 flags; NEW vs core 0.
  The audit covers fine-line-through-text classes (LINEX/TEXTX
  included in the selftest).
- `boxtitle_check.py`: 49 titles, 782 body lines, **0 DEFECT,
  0 OBSERVE**.
- `spill_sweep.py`: 42 boxes, **0 SPILL, 155 OBSERVE** — same
  non-spill proximity class as the core's 152 (English grey paras /
  captions sitting in the 18px gaps between boxes; no text crosses
  any box boundary).

## Target identity — target content byte-identical to the FINAL core

- Freeze diff (above) + p8 compare CLEAN + my own substring
  adjudication: no target-content string was added, removed or
  changed; the only additions are the English explanation layer and
  the 「英語講解」 badge/footer allowance. All 150 printed keys match
  the core exactly (keydiff []).
- Ex. 71 key unchanged: `71. 周杰倫 — 周杰倫 (Jay Chou) tops the
  local chart.` (see Observation 1 for the known ambiguity, carried
  from core round 3 — not a defect).

## Explanation layer fully English

- Read end-to-end: 18 Notes boxes, all grey prompts, P7 columns,
  P8 key notes, band heads, box titles, keys header
  ("Answer keys — in page order, with a short note for every item /
  All notes in English ✓ = the writing model"), footers, 講解 badge
  「繁體中文正文　英語講解」 on P1 + footer
  「繁體中文週報 VOL.8　繁體中文正文　英語講解」 on all 8 pages.
- No leftover Chinese furniture; the only Chinese in the explanation
  layer is intentional inline terms (film titles 《沙丘》/《復聯5》,
  names 周杰倫/張杰/劉德華, P7 vocab words, team/place names
  洋基工程/綠川/柳川/工展會, the quote 「變得超窮的啦！」) — the
  W50 pattern, all present in the core.

## Facts re-checked against FRESH sources (not the builder's notes)

- Geminids: Taipei Astronomical Museum via travel.taipei — peak
  Dec 14 ~22:00, ZHR up to 150, moon sets ~21:00 ("21時許"), radiant
  culminates ~02:00 Dec 15, parent asteroid 3200 Phaethon, annual
  top-3 shower, fireballs, naked eye. Moonset 21:33 as printed:
  weather.com Taipei Dec 14 moonset 21:32 — 1-minute rounding
  difference, and the article says "大約" (around). Correct.
- Dune 3 / Avengers: Wikipedia + ManagerToday + PTT — Dune 3 Taiwan
  Dec 15 (Tue), Avengers: Doomsday Taiwan Dec 16 (Wed), both US
  Dec 18; IMAX screens to Dune; Avengers first in the series not in
  IMAX, Disney-certified "INFINITY VISION"; Villeneuve disappointed
  (TIME/EW: considered moving the date). Correct. (One CATCHPLAY page
  says Dune Dec 16 — outvoted by Wikipedia, ManagerToday, Mobile01,
  PTT; Dec 15 stands.)
- Taipei Marathon: official regulations via multiple sources — Sun
  Dec 20, 06:30, City Hall Plaza, full 9,000 / half 19,000,
  ~28,000 total, Gold Label, Dec 19 breakfast run. Correct.
- Andy Lau: Wikipedia + Trip.com — "About Life" Hong Kong Coliseum
  Dec 18 (Fri) – Jan 10, 20 shows (blocks 12/18–21, 23–26, 28–31,
  Jan 2–5, 7–10), regular shows 20:15. Correct.
- Monet to Matisse: Fubon Art Museum, Dec 12, 2026 – Apr 13, 2027,
  57 works / 53 artists, presale NT$400 / full NT$500, Water Lilies
  ~2 m. Correct.
- Lucky bag: Hi-Life 2027 羊年福袋 — NT$249, 100,000 bags, top prize
  1 TSMC share (2 winners, ~NT$2.31m at 2,315/share), 10 shares
  (300 winners); serial registration Dec 9 – Feb 17, 2027, draw
  Feb 19, 2027. On-sale Dec 1: the trend-pool source states it, and
  a Dec 3 unboxing reports an actual purchase — the Dec 9 date in
  press applies to the 發財卡 and to registration start, which the
  edition correctly distinguishes ("序號登錄12月9日"). Correct.
- Warm winter: Kaohsiung Times / 吳德榮 — no first continental cold
  air mass as of Dec 7; 30-year average first arrival Dec 8
  (1996–2025); early-Dec highs 31–32°C (up to 33°C south); cold air
  mass = Taipei minimum ≤14°C; cooling signal ~Dec 14. Correct.
- 50嵐: 中時新聞網 Dec 4 — north-region stores from Dec 30, most
  items +NT$5; pure tea medium NT$35, pearl black tea medium NT$40,
  boba milk tea medium NT$50. Correct. 春水堂/茶湯會 November
  adjustments corroborated (Nov 1 wave per marketersgo).
- Weekdays re-checked with `date -d` (Asia/Taipei): Dec 14 Mon,
  Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat,
  Dec 20 Sun; Dec 21 Mon, Dec 24 Thu — all correct as printed,
  including the P1 本週大事 weekday tags and the P7 next-week box
  (冬至 Dec 21, 平安夜 8-year biggest full moon Dec 24 — the
  travel.taipei piece confirms "自2018年以來的最大滿月").
- Arithmetic re-verified: ex. 23 (32−17=15), 24 (40+5=45),
  42 (500−400=100), 77 (249+249=498), 78 (10×5=50). Day-gap
  convention (difference, not inclusive) consistent: ex. 41
  (12/15→16 = 1), 60 (12/16→20 = 4), 86/126 (12/14→20 = 6).
- Model essay ex. 150: counted from the source string in
  `content8.py` = **140 chars**, inside the 120–180 band; the printed
  "(140 characters)" is exact.

## All 150 printed keys (read against stems + article text)

- ALL 150 CORRECT. Numbering continuous 1–150, no gaps, no
  duplicates. Spot-verified in full from the rendered print PDF
  (keys 1–150 in page order, including the T/F section 113–118,
  match sets 25–28 / 43–46 / 61–64 / 79–82, and the reading
  comprehension 139–149 against the P8 passage). MCQ balance over
  the 79 letter-keyed items was verified by core round 3 (A 27 /
  B 27 / C 25) and the keys match the core exactly (keydiff []).

## TO-FILL ×1 (P2 weather box)

- Box headed 「本週天氣 Weather （待補）」 prints only verified
  facts (no cold air mass yet as of Dec 7; cooling signal ~Dec 14)
  plus "12月14日到20日逐日氣溫，待中央氣象署一週預報公布後補上"
  and "Daily temperatures Dec 14-20: TO-FILL after the CWA weekly
  forecast." Verbatim, boxed, unfilled. Grep of the full rendered
  text: every °C mention is an early-December high (31–32°C), the
  14°C threshold, or the P2 practice arithmetic — **no Dec 14–20
  temperature is stated anywhere**.

## F-MAIL (readers' corner, P7)

- Editor's example letter + deferral disclosure carried over:
  「編輯範例」 letter (stays in Chinese, as in W50) + "An editor's
  example letter, not a real one. The promise rolls to VOL.9." +
  the Chinese disclosure (no real letter received by deadline; still
  collecting; your letter next issue). No reader letter invented.

## Red line / reader-facing rules

- No international politics anywhere (grep for Ukraine/Russia/
  Israel/Gaza/war/Trump/Putin/election etc.: only "warm winter"
  false positives). Target-country domestic politics is not present
  either; nothing to adjudicate.
- No internal labels/codes/week numbers/"cover"/language-country
  kickers in reader-facing text (grep for cover, W51, 2026-w51,
  zh-tw, week 51: zero hits). Title (P1 headline
  「今晚流星雨，抬頭就能看」) is free of the masthead name.
  ABSTRACT.txt is English (reader-native), single line, practice
  framing, no news framing. 8 pages (multiple of 4).
- P7 quotes: all 8 verbatim from this issue's articles (checks.py
  2× each); glosses translated, quotes untouched.

## Visual 8-card check (all cards viewed)

- P1: clean — headline, meteor file, this-week box, word of the
  week, quick quiz all fit; footer intact.
- P2: clean — **the Fix-3 defect is gone**: headline reads
  "12月還穿短袖，冬天去哪了" with nothing after it; the last
  column-1 paragraph ends complete ("…都已經漲過了。") at the
  column foot; both shortened Notes boxes fit inside their boxes;
  the 2-line 「你呢？」 para and the weather box （待補） are
  intact; 「填一填」 still starts in column 3.
- P3: clean — glosses fit, chart caption clear of the
  「本週賽程」 box; col-2-top "出。" is the tail of "演出。" from
  the 劉德華 article (reads in order; see Observation 2).
- P4: clean — timeline dots/caption clear, HBL paragraph flows
  col 2→3 with the one-line continuation "到27日也在新竹。"
  (standard flow break, as in core round 3).
- P5: clean — lucky-bag article, Wrapped, blueberry, anime, 工展會
  all fit; the mid-phrase column split ("福袋一袋" / "袋249元")
  reads in order (see Observation 3).
- P6: clean — timeline, deep-read quiz, by-the-numbers box all fit;
  col-2-top "達到冷氣團標準。…" is a mid-sentence continuation
  in reading order (see Observation 2).
- P7: clean — three language columns, error clinic, sentence frame,
  readers' corner, quotes, next-week box all fit; no footer
  intrusion.
- P8: clean — test flow, writing strip with photo, and the full
  150-key list fit; key list ends at y=2544 (bottom 2560), 16px
  margin, inside the page.

## Observations (not defects, no fix)

1. Ex. 71 fill-in 「年度回顧本地榜單，___稱霸。」 keys 周杰倫；
   the article also names MrBeast as topping a local chart
   ("周杰倫和MrBeast分別稱霸本地榜單"). The keyed answer is the
   first-named, Taiwan-local artist and the natural reading; a
   learner answering MrBeast would have a defensible case. Carried
   from core round 3, observation 6 — noted, not counted.
2. Column-top mid-sentence continuations (P3 "出。" completing
   "演出。", P6 "達到冷氣團標準。…") read in order and are
   standard multi-column flow breaks, as in the core.
3. P5 lucky-bag article splits mid-phrase across columns 1→2
   ("福袋一袋" / "袋249元") — standard flow break, readable
   (core round 3, observation 2).
4. English key gloss "Taipei's low below 14°C" vs the Chinese stem
   "台北最低溫14度以下" — in Chinese 以下 is inclusive (≤14°C,
   the CWA definition); the gloss is a 1-degree-boundary
   simplification in the explanation layer only. Immaterial for a
   learner key; the Chinese stem is correct.
5. Spill OBSERVE 155 vs the core's 152 — same non-spill proximity
   class, no text crossing any box boundary.
6. P8 key list ends at y=2544 (16px margin, tighter than the core's
   2272). It fits; any future note change must re-check this.
7. Moonset printed as "around 21:33" vs weather.com 21:32 — a
   1-minute ephemeris rounding difference; "大約" covers it.

## Gate outputs

- `hidden_files/w51/scratch-proof-zh-tw-en-dec07/`: run.log,
  checks.log, freeze-baseline-correct.log/json (8/8),
  freeze-diff.log/json (adjudicated), p8-extract.log,
  p8-extract-core.log, p8-compare.log/json (CLEAN),
  occlusion.log/json, occlusion-selftest.log,
  boxtitle.log, spill.log, gates.log, PDF text extractions,
  gates-driver.sh. (The first, mis-invoked freeze-baseline run is
  also logged there as freeze-baseline.log — see the note above.)

**Verdict: FINAL — 0 issues.**
