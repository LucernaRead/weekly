# Self-proofread round 5 — build 10 (Hi-Life 10-share mechanism correction)

- Edition: `2026-w51-zh-tw-it`, build 10. Scope: cascade of core build 10
  (round-8 proofread FINAL, 0 issues) — the Hi-Life 10-share mechanism split.
- Method: read all 8 rendered cards (cards/*.png, rendered 2026-12-08 13:07 UTC);
  whole-text grep on both PDFs (PyMuPDF, whitespace-flattened) + text.md +
  SVGs; all gates re-run from scratch (see FIX-LOG.md, build-10 section).
- Source re-verification (this round, independent of the brief): WalkerLand
  2026-12-04, CTEE 2026-12-03, blocktempo, vocus — all agree: 第一重 登錄序號抽
  = 台積電股票1張 (2名) + 現金10,000元 (20名), registration to Feb 17 2027;
  第二重 開卡立即抽 = 台積電股票10股 (300名), revealed at card opening,
  no registration, unrelated to the Feb 19 draw.

## 1. The fix itself (P5) — verified in print text, web text, cards

- Para :32 reads verbatim the core build-10 split: 「登錄序號抽台積電股票1張
  （2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽
  台積電股票10股（300名），當場揭曉。」 1× in each PDF (flattened).
- Italian gloss :34 splits the two mechanisms in Italian: registration draw
  for 1 azione TSMC (2 vincitori) + 10.000 dollari in contanti (20 vincitori),
  estrazione 19 febbraio 2027; opening the bag reveals at once whether
  10 azioni TSMC (300 vincitori) were won. Read on the P5 card; no stale
  wording left.
- Fiche :123–128: 「開賣：12月1日，一袋249元」 / 「限量：10萬袋」 /
  「頭獎：台積電股票1張，2名」 / 「現金獎：1萬元，20名」 (new) /
  「二獎：台積電10股，300名，開卡立即抽」 (wraps to 2 lines, as core) /
  「登錄抽開獎：2027年2月19日」. Feb 19 now attaches to the registration
  prizes only. Grey Italian para unchanged (names only the top prize + its
  Feb 19 draw — still true, same as core build 10).
- Conflated strings 0× everywhere (both PDFs, text.md, all SVGs):
  「及10股」, 「登錄序號可以抽」. Old fiche line 「開獎：2027年2月19日」
  survives only as the substring of 「登錄抽開獎：2027年2月19日」.
- Para :33 (registration Dec 9–Feb 17, Feb 19 draw) untouched. Ex. 70
  (registry, key C 台積電股票1張) untouched — distractors stay valid:
  A. 10股台積電 is a real prize (instant draw), just not the 頭獎;
  B. 10萬元 is wrong (cash prize is 1萬元) and not the 頭獎. Ex. 76
  (fill-in 2月19日, note "Estrazione delle buste: 19 febbraio 2027.")
  untouched — the registration draw date, correct.

## 2. Italian reader-native notes — cascade grep (P5 lesson)

- Grepped all content*.py + P8 keys for the same facts (10-share mechanism,
  Hi-Life dates, 冬至， spoonbill). Only the gloss :34 stated the mechanism
  wrongly; fixed. P7 quote 「福袋一袋249元，頭獎是台積電股票」 →
  "Il primo premio della busta è un'azione." states no mechanism — correct.
  P8 key 70 note "Il primo premio è 1 azione TSMC." correct. No other
  Italian note mentions the 10-share draw, the cash prize, or the Feb 19
  draw. No self-contradiction between target text and Italian notes.

## 3. Earlier fixes intact (both PDFs, flattened counts)

- 冬至12月22日 1×; 冬至12月21日 0×. 平安夜8年最大滿月12月24日 1×,
  unchanged.
- 福袋12月1日開賣 1×; 福袋12月9日開賣 0×. (Dec 9 is the 發財卡 on-sale
  date and the registration start — both correct where they appear.)
- 四分之一 5×; 三分之一 2×, both distractor options only (P6 :191, P8 :50).
- Bocchi: 孤獨搖滾 11月13日起 1×; 12月4日起 0× (12月4日 is DoReMi,
  correct). Monet caption: 「圖中這幅並非富邦美術館展出的版本」 1×
  (AIC 1906 Water Lilies).

## 4. Keys — no key changed

- Registry recount (this build, from the live REG): 79 MCQs
  (單選 67 + 完形單選 12), balance **A 27 / B 25 / C 27** — identical to
  core build 9/10 and to this edition's build 9. Ex. 90 = C, ex. 128 = C,
  ex. 70 = C, ex. 76 = 2月19日. p8 compare vs build 9: CLEAN, keydiff=[].
- P8 card read: keys 70. C / 76. 2月19日 / 90. C / 97. 四分之一 /
  128. C correct; 114. A ("La busta 萊爾富 costa 249 dollari, non 231.")
  correct; 123. C correct.

## 5. Layout — read on the cards

- Fiche box 496 → 588 (+92: one new line + one wrapped line, 61.7/line
  measured from SVG baselines; bottom padding 15.1, matching build 9's
  14.5). Box bottom 2429.6, footer baseline 2624.0 — no conflict.
  Grey para 4 lines sit inside the box with clean bottom padding.
- P5-main flow end 2259 → 2507 (bottom 2560): the match_set 79–82 ends
  with whitespace below; no crowding, no footer intrusion.
- All 8 cards read: P1/P2/P3/P4/P6/P7/P8 unchanged in content (SVGs
  byte-identical to build 9); P3 Monet caption correct; P6 spoonbill
  四分之一 correct; P7 VOL.9 preview 冬至12月22日 / 平安夜12月24日
  correct; P8 keys + writing strip + footer clear. No overflow, overlap,
  widow, or lone punctuation found on any card.

## 6. Gates (build 10, logs in scratch-fix-zh-tw-it-10share-dec08/)

- run.py TOTAL 150, 0 overflow. checks.py PASS (8 quotes 2×, SIMP_ONLY [],
  chart dots exact). freeze baseline 8/8. freeze diff vs build 9: ONLY p5
  (+28/−8 strings; p1–p4/p6–p8 0/0). p8 extract 150/150; compare vs build 9
  CLEAN, keydiff=[]. occlusion 0 flags. boxtitle 49 titles / 827 body lines /
  0 DEFECT / 0 OBSERVE. spill 0 SPILL / 162 OBSERVE (build 9: 158; +4 from
  the longer para/gloss rewrap, all adjudicated non-spill text lines of
  adjacent boxes). D2 scan: 1,383 small-gap adjacencies (build 9: 1,374;
  +9 from the new P5 text), 0 SPACE verdicts; the 5 fixed junctions
  re-measured identical (P5 gloss 3.39, k56 2.34, k112 2.41, k114 2.41,
  k148 2.37 pt; controls 2.36/2.36). P8 last baseline MEASURED: SVG text y
  2328.24 px (`150.` key line), PDF span origin 1746.18 pt (exact ×0.75);
  lowest key 116 at 1917.96 pt, 29.04 pt above the footer rule — identical
  to build 9. Font minima unchanged [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75]; 0 spans below 9.75 pt. Print-vs-web pdftotext
  byte-identical (112,021 bytes each).

## Verdict

**Verdict: 0 issues found — ready for independent proofread (SOP §8 rule 4).**

This is a self-proofread; per SOP §8 rule 4 a fresh independent full
proofread round from scratch is still required before this build is FINAL.
Build-10 SHAs: print `66c7fce7…` (12,097,551 B), web `45314b7c…`
(2,205,858 B), text.md `79bab8c8…` (55,833 B), ABSTRACT `052d3699…`
(342 B, unchanged).
