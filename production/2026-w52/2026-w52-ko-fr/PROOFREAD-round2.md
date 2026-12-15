# Independent proofread round 2 — 2026-w52-ko-fr (ko target, fr reader, VOL.9)

Verdict: **NOT FINAL** — 5 findings below (all in the French explanation
layer; Korean core, keys, layout and mechanical gates are clean).

Scope done personally: SOP + proofreader brief read in full; text.md
1,135 lines read P1–P8 line by line; all 150 stems/options and all 150
P8 keys+French notes checked against prose/chart/core notes; core vs
edition line diff (1,135 = 1,135 lines, 107 differ, all explanation
layer); 8 cards viewed individually; dates verified with `date -d`
(Dec 21 Mon … Dec 27 Sun, Dec 9 Wed, Dec 12 Sat, Dec 11 Fri,
Dec 18 Fri, Dec 31 Thu, Jan 1 Fri); arithmetic rechecked
(1,738−441=1,297; 1,188/1,738=68.4 %; 1,738>2×708; Dec 11–Jan 31=52
days; episodes 16–22=7; model 158 chars no-space, in 150–200);
match sets 25–28/43–46/61–64/141–144 verified.

## Findings

1. **연휴 mistranslated as « jours fériés » (collapses 연휴/공휴일).**
   P1 gloss (text.md:39) « 연휴 jours fériés qui se suivent · 공휴일
   jour férié officiel »; P1 word box (137), P2 date box « 27 décembre,
   dernier jour férié » (287, a Sunday), P7 quote « Les jours fériés
   vont du vendredi au dimanche » (1011), P8 Q140 stem « trois jours
   fériés de suite » (1091), notes 23/106/117/141/149, ABSTRACT
   « trois jours fériés ». Only Fri Dec 25 is the 법정 공휴일; Sat/Sun
   are weekend days, and the paper's own definition (P1) is
   쉬는 날이 이어지는 기간, core gloss 休息日连成的期间. As printed a
   French reader learns 연휴 ≈ jours fériés officiels. Fix: « jours de
   congé qui se suivent » / « trois jours de congé de suite » /
   « dernier jour du long week-end », ABSTRACT likewise.

2. **P8 note 112 drops the scope of « première fois ».**
   Printed: « 112. A — Jisoo présente pour la 1re fois ». Stem Q112
   asks what is new for Jisoo (A. 연말 가요 축제 진행); P5: 지수가 연말
   가요 축제 진행을 맡는 것은 처음이에요, and P1 says all six hosts have
   hosted music shows before. Unqualified, the note contradicts P1/P5.
   Core note: 智秀首次主持年末庆典. Note 74 on the same page is correctly
   qualified (« présente un gala de fin d'année pour la 1re fois »).
   Fix 112 to match 74. Same class, notes 69/128: « An Yu-jin présente
   pour la 5e année » drops 가요대전 (stem Q69/Q128, core
   第五年主持歌谣大战) — fix: « présente le Gayo Daejeon pour la 5e
   année ».

3. **P8 notes 51/56/64: closing time « jusqu'à 1 h » without « du
   matin ».** Korean is 새벽 1시 (P2/P4, stems Q51/Q56); core notes say
   凌晨1点. Bare « 1 h » on Dec 24 reads as 13:00 to a French reader.
   Fix: « jusqu'à 1 h du matin » (×3). Related scope drop, notes
   48/62: « 3e min de la prolongation » for 연장 전반 3분 — add
   « de la première mi-temps de la prolongation ».

4. **P4 gloss 풍경 = « scène » (text.md:517).** Context: 얼음 위의
   크리스마스도 한국의 겨울 풍경이에요 (winter scenery); core gloss 风景.
   « scène » is the gloss correctly used for 무대 on P1/P5 — same-string
   mapping carried over. Fix: « 풍경 paysage ».

5. **P8 notes 90/96 leave the flu rate unnamed.** 90: « 7–12 ans :
   125,9, le plus élevé »; 96: « Taux en hausse 7 semaines de suite ».
   Both numbers are 의사환자 분율 (core notes name 疑似患者比例 both
   times; notes 89/95/127 correctly say « Cas suspects : 54,1 pour
   1 000 »). Fix: « Cas suspects 7–12 ans : 125,9 pour 1 000, le plus
   élevé » / « Cas suspects en hausse 7 semaines de suite ».

No other findings: French glosses otherwise faithful (처음으로 pour la
1re fois correct, deadline semantics note 15/28 correct, 44 groupes,
cas suspects, reported/expected TO-FILL wording preserved, P7 quote
translations faithful, no Chinese residue).

## Mechanical gates (rerun personally)

- freeze.py diff: added CJK 38 (P7 10, P8 28), all Korean quoted inside
  French notes/gloss headwords (사흘 연휴, 동안, 은/을, ~는 게 좋아요,
  아이데일, 천천히 강렬하게, 기프트) — adjudicated legitimate; added
  Latin 469, all French layer. Line diff confirms frozen Korean:
  every differing line keeps its Hangul sequence except furniture/
  caption-credit lines and the three P7 clinic lines quoting Korean.
- p8.py compare: CLEAN, core 150 noted = edition 150 noted, missing=[],
  extra=0, keydiff=[137, 138, 139] (French translation keys, expected).
- occlusion_audit.py: 0 flags (selftest fired). boxtitle_check.py: 102
  titles, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 52 boxes,
  0 SPILL.
- check_core.py: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  check_gloss.py: 11 misses, all false positives (8 instruction strings
  + -부터/-까지/-이래 attached in prose).
- pdftotext print = web byte-identical, 51,402 B (>0), raw and -layout.
  pdfinfo: 8 pages both, 1462.5×2025 pt.
- pdffonts print+web: Newsreader + Noto Serif/Sans CJK KR +
  UnifrakturMaguntia only — KR face, no SC face, no tofu. Han
  ideographs 0, U+FFFD 0 in text.md and print text.
- CJK↔Latin junction scan (PyMuPDF char boxes, gap<1 pt incl.
  negative): 14 hits, all legitimate no-space Korean compounds
  (광주FC, K리그1, KBS홀, MBC와, KBS의; 4 negative gaps ≤0.39 pt inside
  광주FC가/K리그1) — no eaten space at any gloss junction.
- TO-FILL: exactly 7, lines byte-identical to core (P3×3, P4×2, P5, P6;
  2 wrap across lines in print text, all present).
- ABSTRACT.txt: French, single line, no ASCII double quote, VOL.9 /
  A2–B2 / 150 exercices present (but see finding 1).
- Cards P1–P8 viewed: no overflow, overlap, truncation, footer
  intrusion, wrong image; chart bars 441/460/930/1,361/1,738 correct;
  pairing badge P1 and footer pairing every page present.

## Four SHA (recomputed, match dispatch and KIT)

Edition: text 40,660 B
`080308656ee9b7b7ba56ba71f63d122279dab05d56d9d247b63a85a290994423`;
print 595,085 B
`655537e6e6b486b6a5ebc481b26fd08a8428269ff29d27f744bb2d5370b3cdfd`;
web 1,197,779 B
`a981eeb06c00f3c7359cdff55f4b22ee368b82b46787ff1b525637a695b0d3ec`;
ABSTRACT 612 B
`85bb75ae4e98b515714c589306007882cc4f265fdaec17df1c8f49ff3ed2f84d`.
Core (recomputed, match): text 39,888 B `cd5d8747…f1ef`; print
725,160 B `13fff154…958`; web 1,494,217 B `ac66fdc6…8e6`; ABSTRACT
320 B `491789d0…dd1`.

Verdict: **NOT FINAL** (5 findings above; fix + full re-proofread
required).
