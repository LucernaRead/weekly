# Self-proofread — W51 zh-tw-en build 6 (cascade fix: Hi-Life 10-share mechanism)

- **Build:** 6 (fix agent fix-zh-tw-en-10share-dec08). Core reference: core-zh-tw
  build 10 (independent proofread round 8, FINAL, 0 issues).
- **Scope:** the round-3 issue only — the Hi-Life 10-share mechanism. All other
  content re-verified as unchanged (freeze diff build 5 → build 6: ONLY p5).
- **Method:** source re-verified from applealmond.com/posts/334947 (fetched
  2026-12-08, crawled 12:45 UTC) + CTEE 2026-12-03 via round 3; whole-edition
  greps on the SVG text layer and the print-PDF text; all 8 rendered cards
  viewed one by one. No key changed (p8 compare vs build 5 AND vs core
  build 10: CLEAN, keydiff=[]).

## 1. The truth (re-verified from the source, not from the brief)

applealmond L42: 「抽獎分為「序號登錄抽大獎」及「開卡立即抽」兩種方式。」
- **第一重 登錄序號抽** (L44–56): 台積電股票 1 張 (1,000 股) 2 名 + 現金
  10,000 元 20 名; both require registration in the window, 「等到 2027 年
  2 月 19 日統一抽出」; draw 2027/2/19 15:00 (L250, L262).
- **第二重 開卡立即抽** (L58–76): 台積電股票 10 股 300 名 (+ iPhone 18 Pro
  etc.), 「不必等到明年 2 月」; L76: 「與登錄序號抽出的整張台積電股票是
  不同獎項」. FAQ Q3 (L306): 「登錄抽獎的台積電股票大獎為每人 1 張
  （1,000 股），共 2 名；開卡立即抽則有台積電股票 10 股，共 300 名。」
- Registration window Dec 9 00:00 – Feb 17 23:59 (L30); 249-yuan bag on sale
  Dec 1, 100,000 bags (L14, L22).

## 2. The fix, as rendered (P5 card viewed)

- **Para :32** (Chinese, byte-identical to core build 10): 「登錄序號抽台積電
  股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡
  立即抽台積電股票10股（300名），當場揭曉。」— the two mechanisms are now
  two clauses separated by ；, cash prize included, Feb 19 attached only to
  the registration clause.
- **Gloss :34** (English): "Register the serial number for a draw of 1 TSMC
  share (2 winners) or NT$10,000 cash (20 winners), drawn Feb 19, 2027;
  opening the card is a separate instant draw for 10 TSMC shares
  (300 winners), revealed on the spot." — the split is visible in English.
- **Fiche** (Chinese, byte-identical to core build 10): 現金獎：1萬元，20名
  (new line); 二獎：台積電10股，300名，開卡立即抽; 登錄抽開獎：2027年2月
  19日 (was the bare 「開獎：2027年2月19日」). English fiche line:
  "Top prize: 1 TSMC share (2 winners); NT$10,000 cash (20 winners).
  Registration draw Feb 19, 2027; instant draw at card opening: 10 shares
  (300 winners)." — 6 lines, all inside the enlarged cream box (470 → 648,
  measured: last baseline 2466.5 + 23.1 padding; box top 1841.6, bottom
  2489.6, footer baseline 2624.0). spill_sweep 0 SPILL.
- **Untouched, verified:** para :33 (registration Dec 9–Feb 17, Feb 19 draw);
  ex. 70 (key C 1張; distractor A. 10股台積電 intact — 10 shares is a real
  prize, just not the 頭獎; distractor B. 10萬元 intact — cash is 1萬元);
  ex. 76 fill-in key 2月19日 + note "The lucky-bag draw is Feb 19, 2027."
  (the registration draw).

## 3. Whole-edition greps (SVG text layer, flattened)

- 「及10股」 0× (conflation gone).
- Split para verbatim 1×; 「開卡立即抽台積電股票10股（300名）」 1×;
  「現金獎」 1×; 「登錄抽開獎」 1×; bare 「開獎：2027年2月19日」 only as
  the substring of 「登錄抽開獎：2027年2月19日」.
- Print-PDF text: the para reads correctly in column order (pdftotext
  -layout interleaves the fiche box between the para's lines, so the
  flattened-string match is not applicable there; the P5 card was read
  directly instead).
- Earlier fixes intact: 「12月21日」 0×, 「冬至12月22日」 1×,
  「平安夜8年最大滿月12月24日」 1× (平安夜 12月24日 unchanged);
  「12月9日開賣」 0×, 「12月1日開賣」 1× (+ English "went on sale Dec 1");
  「全球約三分之一」 0×, 「三分之一」 2× (distractors only),
  「四分之一」 5×, "About a third" 0×, "About a quarter" 4×.
- Remaining 「Dec 9」 2× are both WTT finals Dec 9–13 (P4 gloss + P8 ex. 52
  note), correct and unrelated to Hi-Life.
- P8 keys in print text: 70. C / 76. 2月19日 / 90. C / 97. 四分之一 /
  128. C, each 1×.

## 4. P5 cascade lesson — English reader-native notes swept

Every English note carrying any of the four fact groups was grepped
(content56/7/8.py; `cascade-sweep-build6.txt` in scratch):
- 10-share mechanism: only the gloss :34 and the fiche English line state
  it — both fixed. All other English lucky-bag notes state only price
  (NT$249) / limit (100,000) — correct, no mechanism claim.
- Hi-Life dates: ex. 76 note "The lucky-bag draw is Feb 19, 2027." is the
  registration draw, correct; no English note says Dec 9 for the bag sale.
- 冬至: only content7.py:141 VOL.9 preview (Chinese, 12月22日); no English
  "solstice" string exists anywhere — nothing stale.
- Spoonbill: every English note says "About a quarter" — correct.
- No self-contradiction remains between the Chinese text and the English
  notes.

## 5. Cards viewed (all 8, build-6 render)

- P1: clean, byte-identical to build 5. P2: headline complete (no stray
  「了。」), weather box TO-FILL intact (known core open item, not a defect).
- P3: Monet caption + Art Institute of Chicago credit intact; 《復聯5》
  "系列重啟後的第一部" loose wording still present as in round 3 §7 —
  observation, not an issue; gloss does not repeat it. Not touched.
- P4: WTT Dec 9–13, marathon Dec 20 06:30, chart clean.
- P5: fix verified in para + gloss + fiche (Chinese + English); ex. 70/76
  intact; Bocchi Nov 13 / 工展會 Jan 4 intact; no overflow, overlap or
  footer intrusion; fiche box bottom padding clean.
- P6: 四分之一 in para + gloss + fiche + ex. 90/97; distractor B. 三分之一
  intact; timeline chart clean.
- P7: 冬至12月22日 + 平安夜12月24日 in VOL.9 preview; 8 quotes intact;
  B1 price words (福袋 NT$249 only) correct.
- P8: answer list 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 128. C;
  last body baseline 1907.46 pt = 2543.28 SVG units (ex. 74, "has over 900
  stalls."), footer 1968.0 pt = 2624.0 SVG, clearance 60.54 pt — same as
  build 5, no intrusion.

## 6. Gates (build 6, logs in scratch-fix-zh-tw-en-10share-dec08)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE (P5-main ends
  y=2507, bottom 2560).
- checks.py: PASS (exists; 8 P7 quotes 2×; SIMP_ONLY_HITS []; chart dots
  exact).
- freeze baseline: 8/8 byte-identical; freeze diff build 5 → build 6: ONLY
  p5 (+33/−11 strings); p1–p4, p6–p8 0/0.
- p8 extract 150/150; compare vs build 5 CLEAN keydiff=[]; compare vs core
  build 10 CLEAN keydiff=[].
- MCQ key balance recounted from the registry (79 MCQs): A 27 / B 25 / C 27
  — unchanged, KIT already correct (ex. 90/128 B→C reflected).
- occlusion_audit.py: selftest OK, 0 flags, NEW vs core: 0.
- boxtitle_check.py: 49 titles, 794 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 42 boxes, 0 SPILL, 158 OBSERVE (same non-spill class as
  build 5; down from 161 — the taller fiche box swallows 3 edge candidates).
- D2 eaten-space scan: 0 leading-space, 251 trailing-space (identical total
  to build 5, structural class).
- Render (lock-gated): claimed 13:05:51Z as fix-zh-tw-en-10share-dec08
  (pid 44135), memory available 1184 MB; render.py RC=0, webpdf.py RC=0
  (WROTE 2,197,620 bytes, 50,617 text bytes); lock released after (owner.txt
  matched my pid).
- Print PDF 12,086,284 B SHA-256
  `1dd766bb9c0f4eae8edc75897309f7a01432beff91046678172e79e013a0a741`;
  web PDF 2,197,620 B SHA-256
  `e99ea2c891d835838d90ccbd0263f0c07c2bdf502cc246df434dda5d66d5426f`;
  both 8 pages, 1462.5×2025 pt; pdftotext -layout byte-identical between
  print and web (114,794 bytes each); font minima per page unchanged
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt, 0 spans below
  the 9.75 pt floor.
- text.md re-exported from SVG source (same title arg): 55,248 bytes,
  SHA-256 `29c34f871e6a2c8f302da9075501e3aba0db90f10cf515a5139d98df326c120e`;
  diff vs build 5 is exactly the para/gloss rewrap + 現金獎 line +
  二獎/登錄抽開獎 lines + English fiche line. ABSTRACT.txt unchanged
  (326 bytes, `cf268d49…` — it mentions none of the changed facts).

## 7. Open / not touched

- P2 weather box TO-FILL (known core open item, fill round's item).
- Round-3 §7 observations (shared .text.md header template; 《復聯5》 loose
  wording) — not issues, not touched.
- Historical proofread records still describe build 5 — left as-is; they
  record what was reviewed then.
- Fresh independent full proofread round from scratch still required per
  SOP §8 rule 4. Nothing committed or pushed here.

**Verdict: SELF-CHECK PASS — 0 open findings. Build 6 fixes the round-3
issue; no new issue found.**
