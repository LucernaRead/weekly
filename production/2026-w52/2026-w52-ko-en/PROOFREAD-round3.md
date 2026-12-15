# Independent proofread round 3 — 2026-w52-ko-en

**Verdict: FINAL** — a fresh full round with zero findings.

Date: 2026-12-14. Scope: SOP (`/home/hatch/workspace/weekly-direct/SOP.md`)
and proofreader brief read in full; WEEKLY-KIT.md, FIX-LOG.md and the
round-2 report read; `2026-w52-ko-en.text.md` read in full (1,135 lines,
P1–P8 line by line); all 8 cards viewed individually; core↔edition source
diff read line by line (content12/34/56/7/8, bslib4, svglib, render);
all 150 answers re-derived against stems/prose/chart; mechanical gates
re-run personally (outputs in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-ko-en-r3/`).
Read-only: no file changed except this report; no insert/commit/push.

## Round-2 finding F1 — verified fixed

- Q74 (P8 answer key): `지수 — Jisoo hosts a year-end music show for the
  first time.` — matches stem `연말 가요 축제 진행이 처음인 사람은 ___예요`
  and P5 prose `지수가 연말 가요 축제 진행을 맡는 것은 처음이에요`.
- Q112: `A — Jisoo hosts a year-end show for the first time.` — matches
  stem `지수에게 처음인 일은 무엇이에요?` and P7 prose.
- Both lines sit cleanly in their P8 columns on the card (no wrap, no
  overlap, `지수 — Jisoo` boundary spaced); both verified in the print
  PDF text layer.
- Order sense retained where correct: Q3 `The first Gayo Daejeon night
  is December 24.` (첫날), Q114 `First night: December 24.`
- Same-class sweep of the whole English layer (every `first` / 처음 / 첫
  occurrence, plus order/comparison/negation/deadline semantics in all
  gloss, instruction, And-you, quote-translation and answer-note strings,
  read against the Korean in the source diff): no other mistranslation.
  첫 시즌/첫해 options and notes correct (`Season 6 is the final season.`,
  `An Yu-jin hosts for the fifth year.`); 마지막 날 `last day of the
  break`, 가장/최다 `most`, -이래 `since`, 오래간만 `long time no see`,
  마감 `deadline` / `close December 23`, -까지 `to, until` / `open to
  10 p.m.` / `apply up to two days before` all match their Korean. The
  P7 error clinic and pattern note agree with their Korean corrections
  (은/을 after a final consonant; spaces in 사흘 연휴 and 이틀 동안;
  `~는 게 좋아요 means it is best to, for advice` = 권할 때 쓰는 틀).

## Four SHA (recomputed, match dispatch and KIT exactly)

Edition: text 40,404 B
`c93907dbe8cab98a316fa98f005cf173bc786be12026e102cb6e9a94d3406d58`;
print 585,368 B
`c18514d550b819ab30dcdf348638e85e01422656209d352c0c74138dd45966b2`;
web 1,175,204 B
`b93e5781f0334f4233e41cfac163376cc766bb7aed757910b76af225383b396f`;
ABSTRACT 389 B
`2848959ad46f0ec538e58960217579f95d71b367c0c78e8b0cfacb3e4fd78aef`.
Core: text 39,888 B
`cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef`;
print 725,160 B
`13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958`;
web 1,494,217 B
`ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6`;
ABSTRACT 320 B
`491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1`.

## Mechanical gates (re-run personally)

- `freeze.py diff`: added CJK = 11 chars, all on P7 (Korean quoted inside
  English notes: 사흘/연휴, 동안, ~는 게 좋아요 and the 은/을 clinic
  entries); added Latin strings 495. Source diff confirms the only
  changes vs core are explanation-layer strings (plus OUT/BASE paths,
  `_D5_READER = "latin"`, furniture, `Note — ` prefix); frozen Korean
  articles, headlines, stems, keys, captions and TO-FILL wording are
  byte-identical except the sanctioned Q137–139 English keys and the
  Q140 EN→KO stem.
- `p8.py extract`: noted set 150/150. `p8.py compare`: **CLEAN**,
  missing=[], extra=0, keydiff=[137, 138, 139].
- `occlusion_audit.py`: 0 flags (selftest fired), NEW vs core 0.
- `boxtitle_check.py`: 102 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 52 boxes, 0 SPILL (374 OBSERVE).
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0,
  dates verified. `check_gloss.py`: the same 3 hyphen-headword false
  positives as core (-부터/-까지/-이래; the forms occur attached in
  prose).
- PDFs: 8 pages each, 1462.5×2025 pt. pdftotext print = web
  byte-identical, 51,915 B each.
- Fonts (pdffonts, print and web): Newsreader + Noto Serif/Sans CJK
  **KR** + UnifrakturMaguntia only; no SC face, no wrong-glyph risk.
  Han ideographs 0 and U+FFFD 0 in text.md and in the PDF text layer;
  leakage scan 0 for 译注/VOL.8/2026-w51/ko-zh-cn/TODO/FIXME.
- CJK↔Latin boundaries spaced on cards and in the text layer
  (`'Christmas Tree'는`, `'Christmas Recipe'와`, `(DDP)의`,
  `지수 — Jisoo`); no ink overlap or negative gap seen on any card.

## Content checks with no findings

- **Answers 1–150** all re-derived from stems/prose/chart: matching sets
  25–28/43–46/61–64/141–144 pair correctly; Q76 = 6 (episode 7 on
  Dec 26); Q87 1,738−441 = 1,297; Q88 1,188/1,738 = 68.4%; Q97–100
  true/false correct (1,738 < 1,956; > 2×708; children 65.6% < 77.3%);
  past-tense rewrites 57–60 and word-order 79–82/133–136 correct;
  model writing 158 characters excluding spaces, inside the stated
  150–200. Numbering continuous 1–150; page groups (10/18/18/18/18/18/
  12/38) and level badges consistent.
- **Q137–140:** English keys accurate (`Christmas is on a Friday this
  year.` / `This is a year for eating red-bean porridge.` / `The Gayo
  Daejeon runs for two days for the first time.`); Q140 EN→KO stem
  `From Friday to Sunday is a three-day break.` with key
  `금요일부터 일요일까지 사흘 연휴예요.` — correct and uniquely
  determined.
- **TO-FILL:** exactly 7 markers; the 7 containing lines are
  byte-identical between core and edition text.md (P3 ×3, P4 ×2, P5 ×1,
  P6 ×1); no unconfirmed fact asserted in the English layer.
- **Dates/weekdays** verified with `date -d` (Asia/Seoul): Dec 21 Mon –
  Dec 27 Sun; Dongji Tue Dec 22; Eve Thu Dec 24; Christmas Fri Dec 25;
  KBS awards Sat Dec 26; playoff legs Wed Dec 9 / Sat Dec 12; flu
  release Fri Dec 11; rink Fri Dec 18; Dec 31 Thu; Jan 1 Fri. All match
  the printed calendar nodes.
- **Facts** consistent throughout the issue: Gayo Daejeon 30th, two
  nights Dec 24–25, 44 acts, Kintex, six MCs; Dongji Dec 22 05:50,
  lunar 11/14 중동지, 팥죽 year; markets/lanterns/rink dates and hours;
  Gwangju 1–1 then 2–1 a.e.t., agg 3–2, winner 3 min into extra time;
  flu week 49 (Nov 29–Dec 5) 1,738 at 223 sentinel hospitals, ILI 54.1,
  68.4% over-65, 86 death reports, chart 441/460/930/1,361/1,738
  labelled official KDCA data, not practice data. Winter festival
  Dec 11–Jan 31 = 52 days inclusive, correct.
- **ABSTRACT.txt:** English, single line, no ASCII double quotes, facts
  match this issue (Friday Christmas three-day break, Gayo Daejeon 30
  years/two nights/44 acts, Dongji, Gwangju stay up, flu 1,738 most in
  seven years, VOL.9, A2–B2, 150 exercises).
- **Cards P1–P8:** no overflow, overlap, truncation, wrong image,
  caption/image mismatch or footer intrusion; TO-FILL markers sit
  cleanly in flow; P8 last answer clear of the footer rule.

## Conclusion

**FINAL.** Zero findings in this fresh full independent round; the
edition is ready for insert.
