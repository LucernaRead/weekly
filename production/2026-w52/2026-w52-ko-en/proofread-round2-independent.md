# Independent proofread round 2 — 2026-w52-ko-en

**Verdict: NOT FINAL** — 1 defect class (2 locations). Everything else in
this full round was clean; details below.

Date: 2026-12-14. Scope: SOP + proofreader brief read in full; all 8 cards
viewed individually; `2026-w52-ko-en.text.md` read in full (1,135 lines);
all 150 answers re-checked against stems/prose/chart; core↔edition source
diff read line by line (content12/34/56/7/8, bslib4, svglib, render);
mechanical gates re-run personally (outputs in
`hidden_files/w52/scratch-proof-ko-en-r2/`). Read-only: no file changed
except this report; no insert/commit/push.

## Finding

### F1. Answer notes 74 and 112 mistranslate 처음 as "first" (order, not first time)

- **Location:** P8 answer key, Q74 and Q112 (source:
  `content56.py:102`, `content7.py` Q112 note).
- **Printed:** Q74 `지수 — Jisoo hosts a year-end music show first.`;
  Q112 `A — Jisoo hosts a year-end show first.`
- **Korean being explained:** Q74 stem `연말 가요 축제 진행이 처음인 사람은
  ___예요` and P5 prose `지수가 연말 가요 축제 진행을 맡는 것은
  처음이에요`; Q112 stem `지수에게 처음인 일은 무엇이에요?` and P7 prose
  `지수가 연말 진행을 맡는 것은 처음이에요`. Both say hosting is a
  **first time** for Jisoo.
- **Why wrong:** English "hosts a show first" means she hosts **before
  the others** (sequence among the six hosts), not that it is her first
  time. As printed, the English note contradicts the Korean stem/prose —
  the exact failure class flagged in the dispatch (English notes must not
  mistranslate the Korean example).
- **Suggested fix:** Q74 → `Jisoo hosts a year-end music show for the
  first time.`; Q112 → `Jisoo hosts a year-end show for the first time.`
  (Check P8 column fit after the change; notes wrap in that column, e.g.
  Q133–135, so length should be absorbable, but re-render and re-run
  occlusion/boxtitle before the next round.)

No other findings. In particular the P7 error clinic was checked entry by
entry against its Korean corrections and is correct: 금요일은 (은 after a
final consonant), 사흘 연휴 (space), 이틀 동안 (space before 동안),
독감을 (을 after a final consonant), and the pattern note
`~는 게 좋아요 means it is best to, for advice` matches
권할 때 쓰는 틀. All 8 P7 quote translations match their Korean quotes
and page references; check_core confirms the quotes verbatim 8/8.

## Four SHA (recomputed, match dispatch and KIT exactly)

Edition: text 40,404 B
`c93907dbe8cab98a316fa98f005cf173bc786be12026e102cb6e9a94d3406d58`;
print 585,360 B
`583e242d2852b7c4df960e73039df630494cf3eb916e4be5cf78645631935b78`;
web 1,175,184 B
`7cc8a722578345ac04bdfea590cd9bc29dce6d743728135304eb01772948b2bb`;
ABSTRACT 389 B
`2848959ad46f0ec538e58960217579f95d71b367c0c78e8b0cfacb3e4fd78aef`.
Core: text 39,888 B `cd5d8747…f1ef`; print 725,160 B `13fff154…958`;
web 1,494,217 B `ac66fdc6…8e6`; ABSTRACT 320 B `491789d0…dd1` — all as
dispatched.

## Mechanical gates (re-run personally)

- `freeze.py diff`: added CJK = 11 chars, all P7; added Latin strings
  495. Every added Hangul string adjudicated: gloss headwords re-split by
  the `Note — ` prefix (연휴/개장/고향/동지/마켓/예약/극장가/세대/시상식/
  축제/대진/안전/임시/잔류/겨울방학/계획/몰아보기/시즌송/진행자/
  고위험군/정의/표본감시), the P6 chart attribution re-split
  (질병관리청 공식 수치, frozen Korean), 틀리다 quoted inside the English
  true/false instruction, P7 quoted Korean in English notes (은/을/사흘/
  연휴/동안/~는 게 좋아요), P8 -에 and -부터 -까지 quoted in answer
  notes. Removed Hangul strings are exactly the Korean glosslines/
  instructions replaced by English plus the same headword re-splits — no
  article, headline, stem or key text lost. Source diff confirms only
  explanation-layer lines changed.
- `p8.py extract`: noted set 150/150. `p8.py compare`: **CLEAN**,
  missing=[], extra=0, keydiff=[137, 138, 139] (the sanctioned English
  translation keys; Q140 key Korean, see below).
- `occlusion_audit.py`: 0 flags (selftest fired), NEW vs core 0.
- `boxtitle_check.py`: 102 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 52 boxes, 0 SPILL (374 OBSERVE).
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  `check_gloss.py`: 3 hyphen-headword misses (-부터/-까지/-이래), same
  false positives as core; the forms occur attached in prose.
- pdftotext print = web byte-identical (51,889 B each as extracted here),
  both PDFs 8 pages, 1462.5×2025 pt.
- Fonts (pdffonts, print and web): Newsreader + Noto Serif/Sans CJK **KR**
  + UnifrakturMaguntia only; no SC face. Han ideographs 0 and U+FFFD 0 in
  text.md; leakage scan 0 for 译注/VOL.8/2026-w51/ko-zh-cn/TODO/FIXME.
  D2 Latin–Korean boundaries spaced on cards (`'Christmas Tree'는`,
  `'Christmas Recipe'와`, `(DDP)의`).

## Content checks with no findings

- **Answers 1–150** all re-derived from stems/prose/chart: match sets
  25–28/43–46/61–64/141–144 pair correctly; Q76 = 6 (episode 7 on
  Dec 26); Q87 1,738−441 = 1,297; Q88 1,188/1,738 = 68.4%; Q97–100
  true/false correct (1,738 < 1,956; > 2×708); past-tense rewrites
  57–60, word order 79–82/133–136 correct; model writing 158
  characters excluding spaces, inside the stated 150–200. Numbering
  continuous 1–150, page groups and level badges consistent.
- **Q137–140:** Q137–139 KO→EN keys are accurate English
  (`Christmas is on a Friday this year.` / `This is a year for eating
  red-bean porridge.` / `The Gayo Daejeon runs for two days for the
  first time.`). Q140 EN→KO stem `From Friday to Sunday is a three-day
  break.` with key `금요일부터 일요일까지 사흘 연휴예요.` — correct and
  uniquely determined (사흘 included; matches P1 sub-headline and P7
  sentence). W51 precedent noted in KIT.
- **TO-FILL:** exactly 7 markers; the 7 containing lines are
  byte-identical between core and edition text.md (P3 ×3, P4 ×2, P5 ×1,
  P6 ×1); no unconfirmed fact asserted in the English layer. Known
  recorded item unchanged: Hangang Christmas market printed 13:00–21:00
  (Seoul city page body) vs poster 14:00 — not worsened, for the fill
  round.
- **Dates/weekdays** verified with `date -d` (Asia/Seoul): Dec 21 Mon –
  Dec 27 Sun; Dongji Tue Dec 22; Eve Thu Dec 24; Christmas Fri Dec 25;
  KBS awards Sat Dec 26; playoff legs Wed Dec 9 / Sat Dec 12; flu
  release Fri Dec 11; rink Fri Dec 18; Dec 31 Thu; Jan 1 Fri. All match
  the printed calendar nodes.
- **Facts spot-checked** against trend-ko and the issue itself: Gayo
  Daejeon 30th, two nights Dec 24–25, 44 acts, Kintex, six MCs; Dongji
  Dec 22 05:50, lunar 11/14 중동지, 팥죽 year; markets/lanterns/rink
  dates and hours; Gwangju 1–1 then 2–1 a.e.t., agg 3–2, winner 3 min
  into extra time; flu week 49 (Nov 29–Dec 5) 1,738 at 223 sentinel
  hospitals, ILI 54.1, 68.4% over-65, 86 death reports, chart
  441/460/930/1,361/1,738 labelled official KDCA data, not practice
  data. Winter festival Dec 11–Jan 31 = 52 days inclusive, correct.
- **ABSTRACT.txt:** English, single line, no ASCII double quotes, facts
  match this issue (Friday Christmas three-day break, Gayo Daejeon 30
  years/two nights/44 acts, Dongji, Gwangju stay up, flu 1,738 most in
  seven years, VOL.9, A2–B2, 150 exercises).
- **Promises (W51 ko):** Christmas, Dongji and the Gayo Daejeon preview
  are covered; reader-letter disclosure present in Korean + English,
  promise carried to VOL.10 as printed.
- **Cards P1–P8:** no overflow, overlap, truncation, wrong image,
  caption/image mismatch or footer intrusion; TO-FILL markers sit
  cleanly in flow; P8 last answer clear of the footer rule.

## Conclusion

**NOT FINAL.** Fix F1 (two answer notes), rebuild/re-render, re-run the
gates, and give the edition a fresh full independent round; a zero-finding
round is still required before FINAL.
