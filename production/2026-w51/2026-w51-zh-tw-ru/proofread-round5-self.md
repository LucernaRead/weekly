# Self-proofread — W51 zh-tw-ru build 7 (Hi-Life 10-share mechanism split)

Builder's own full re-proof of build 7 (core build 10 cascade). Read from the
rendered print PDF text + all 8 cards, not from the brief. Verdict at the end.

## 0. Sources re-verified (independent of the brief)

- WalkerLand (walkerland.com.tw/subject/view/425881): 第一重序號抽獎 =
  台積電股票1張（共2名）+ 現金10,000元（共20名）；第二重開卡立即抽 =
  台積電股票10股（共300名）+ iPhone 18 Pro / 北海道機票 / 黃金 / 商品卡，
  開卡立即揭曉；福袋抽獎券同享兩重。
- CTEE 2026-12-03: 第一重序號抽獎 1張共2名 + 現金10,000元共20名；
  第二重開卡立即抽 10股共300名。
- blocktempo + vocus: same split (第一重序號登錄抽大獎 1張2名 + 萬元現金20名；
  第二重立即抽 10股300名）.
- Core build 10 FIX-LOG: applealmond L76 「與登錄序號抽出的整張台積電股票是
  不同獎項」. All agree: TWO mechanisms; Feb 19 covers the registration
  prizes only.

## 1. The fix, verified in print text (build 7, 117,568 bytes)

- Para :32 reads verbatim as core build 10: 「登錄序號抽台積電股票1張
  （2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽
  台積電股票10股（300名），當場揭曉。」 Byte-identical to core :32 (diff
  clean). 0× 「及10股」, 0× 「登錄序號可以抽」 in print text.
- Gloss :34 (Russian) splits the same way: registration draw = 1 акция
  TSMC (2) + 10 000 тайваньских долларов (20), 19 февраля 2027 года;
  instant = при открытии пакета — сразу 10 акций (300). 1× 「10 акций」,
  1× 「10 000 тайваньских」 in print text, both inside this gloss.
- Fiche: 「現金獎：1萬元，20名」 1× (new line); 「二獎：台積電10股，
  300名，開卡立即抽」 (wraps 立/即抽 over two lines on the card — wording
  verbatim, confirmed on the P5 card); 「登錄抽開獎：2027年2月19日」 1×.
  Fiche lines byte-identical to core :124–129 (diff clean). Box 470 → 570
  (core value); spill_sweep 0 SPILL; fiche box shows clean bottom padding
  on the P5 card; no candidate at all is filed against the fiche box.
- Para :33 registration (Dec 9–Feb 17, Feb 19 draw) untouched. Ex. 70
  (key C 台積電股票1張; distractors A 10股台積電 / B 10萬元 stay valid:
  10股 is a real instant prize, just not the 頭獎; cash is 1萬元 not
  10萬元) untouched. Ex. 76 (key 2月19日) untouched.
- No other instant prizes added (iPhone / 北海道機票 / 黃金 / 商品卡):
  minimal split per core build 10; the edition never claimed them.

## 2. Russian-notes sweep (Cyrillic grep over content*.py)

- 「10 акций」 1× — only the new gloss, correctly on the instant side.
- 「розыгрыш」/「Розыгрыш」 3× — new gloss (registration side, with cash),
  ex. 76 note 「Розыгрыш фукубукуро — 19 февраля 2027 года」 (registration
  draw date, correct, kept per brief), fiche gloss 「Розыгрыш — 19 февраля
  2027 года」 under the 登錄抽開獎 line. None attributes the 10-share
  prize to Feb 19.
- Fiche Russian gloss kept verbatim, mirroring core build 10 keeping its
  English fiche line untouched: it names only the draw date and sits
  directly under 登錄抽開獎, so it reads as the registration draw.
- No other Russian note mentions the draw, the cash, or the 10 shares
  (content7.py:46/47, content8.py:20/39/68 are price/limit notes only,
  all correct). No stale Cyrillic wording remains.

## 3. Earlier core fixes intact (print text + cards)

- 冬至12月22日 1×; 12月21日 0×. 平安夜 (12月24日滿月) intact on P7.
- 12月1日開賣 1× (para; gloss is Russian 「с 1 декабря」); 12月9日開賣
  0×. Registration 12月9日–2027年2月17日 intact.
- 四分之一 5× (para, ex. 90 option C, ex. 97 key, ex. 128 option C,
  fiche); 全球約三分之一 0×; 三分之一 2× — only the two MCQ distractor
  options (P6 + P8), as intended; Треть 0×.
- P8 keys re-verified in print text: 70. C / 76. 2月19日 / 90. C /
  97. 四分之一 / 128. C.

## 4. Gates (build 7, logs in scratch dir)

- run.py TOTAL 150 (A2 44 / B1 74 / B2 32; same distribution); zero FLOW
  OVERFLOW / HEAD TOO WIDE. P5-main ended 2507/2560 (was 2259 — the
  longer para/gloss rewrap); all other flows identical to build 6.
- checks.py PASS (SIMP_ONLY_HITS [], chart dots exact).
- freeze.py baseline 8/8 SVGs byte-identical. Only p5 SVG changed vs
  build 6 (77e9a3396964b493, was 31b5be2634639085); p1–p4/p6–p8
  byte-identical. freeze.py diff vs core --strict-cjk: added CJK 0.
- p8.py extract 150/150; compare vs core CLEAN (missing=[], extra_count=0,
  keydiff=[]). MCQ key balance recounted from source (AST over all five
  content files, 79 MCQs): A 27 / B 25 / C 27 — KIT §3 was already
  correct, no fix needed (reference updated core build 9 → build 10).
- occlusion_audit.py selftest OK, 0 flags. boxtitle_check.py 49 titles,
  770 body lines, 0 DEFECT, 0 OBSERVE (762 → 770 from the longer lines).
- spill_sweep.py 42 boxes, 173 candidates, 0 SPILL (168 → 173: pure
  reflow — every new OBSERVE is the same text shifted down as P5-main
  reflows; all same classes as build 6, adjudicated non-spill; the fiche
  box files zero candidates).
- D2 eaten-space scan (v2, sibling script): print 1344 / web 1344
  (build 6: 1335/1335; core-print 2192 unchanged). Net +9 are all on
  page 5, all on the changed lines, all gap 0.0–0.07 pt at junctions
  where the source has NO space (台積電10股, 1萬元, 2027年2月) —
  verdicts NOSPACE or UNMATCHED (same class as the 1309 pre-existing
  entries); zero SPACE verdicts. No eaten space introduced.
- Print/web pdftotext -layout byte-identical (117,568 bytes each;
  build 6 was 116,978).
- P8 last baseline MEASURED from PDF span origins (PyMuPDF, print PDF)
  + SVG text y: last content baseline 1917.96 pt = 2557.3 SVG units
  (key 115.B); SVG text y 2557.28; footer baseline 1968.0 pt = 2624.0;
  gap 50.04 pt. Inside the 2560 guide — identical to build 6 (p8 SVG
  byte-identical, no regression).
- Font minima per page (PyMuPDF): [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt — unchanged from build 6.
- Render lock 12:52:25Z–12:56Z (sleeper pid 36796 as owner; memory
  1296 MB available at claim, ≥500 MB); render.py RC=0, webpdf.py RC=0
  (WROTE 2,341,029 bytes, 60,768 text bytes), export RC=0. Release
  note: my first release used bare `rmdir` on the non-empty lock dir
  and failed; I then killed the sleeper before re-releasing, so the
  zh-tw-ko cascade agent legitimately took the lock at 12:56:08Z after
  verifying my pid dead. All my lock-gated work (render/webpdf/export)
  had finished by 12:55, before the takeover; no file was touched by
  either side afterwards. Lesson recorded in FIX-LOG: remove owner.txt
  first, then rmdir; never kill the sleeper before the lock is fully
  released.

## 5. Visual check (all 8 cards opened and looked at)

- P1: masthead + badge + glosses + rail clean.
- P2: weather TO-FILL box intact (pre-existing, fill round's item).
- P3: Monet caption (AIC 1906) intact; no defect.
- P4: chart + WTT Dec 9–13 intact (unrelated date, kept).
- P5: split para/gloss/fiche read correctly (see §1); ex. 70/76 intact;
  練習例子 box + match_set 79–82 fit above the footer; no
  overflow/overlap/footer intrusion.
- P6: spoonbill 四分之一 (para/gloss/fiche/ex. 90/ex. 97) intact;
  timeline chart intact.
- P7: preview reads 冬至12月22日、平安夜12月24日; ex. 106 福袋249元
  intact; quotes verbatim.
- P8: sections A–F + writing strip + all 150 keys; last key 115.B clear
  of the footer; keys 70/76/90/97/128 as in §3.

## Verdict

**Verdict: 0 open findings — build 7 ready for FINAL (fresh independent
full proofread round still required per SOP §8 before the coordinator
calls it FINAL).**
