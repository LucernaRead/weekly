# Self-proofread — build 8 (Hi-Life 10-share mechanism split)

Agent: fix-zh-tw-fr-10share-dec08-build8. Date: 2026-12-08.
Scope: cascade of core build 10 (independent round 8 FINAL, 0 issues).
Only `content56.py` changed; only `p5-youth.svg` changed (all other 7 SVGs
byte-identical to build 7). Full round: P5 read end-to-end in the print text
layer + all 8 cards viewed; P1–P4/P6–P8 byte-identical SVGs re-viewed to
confirm nothing else moved.

## Verdict: 0 issues.

## The fix, verified present in the rendered pages (both layers)

Source re-verified first-hand from applealmond.com/posts/334947 (published
2026-12-08): two separate mechanisms — 第一重 登錄序號抽 (1張 TSMC ×2名 +
現金1萬元 ×20名, register Dec 9–Feb 17 2027, drawn Feb 19 2027 15:00) and
第二重 開卡立即抽 (10股 TSMC ×300名, revealed at card opening, no
registration, unrelated to Feb 19).

- P5 para (`content56.py:32`, byte-identical to core build 10):
  「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年
  2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」— present
  in print + web text and on the P5 card.
- P5 French gloss (`:34`, split, terse): 「Numéro enregistré : 1 action
  TSMC (2 gagnants) et 10 000 NT$ en espèces (20 gagnants), tirage le
  19 fév. 2027 ; à l'ouverture, 10 actions TSMC (300 gagnants), tirage
  immédiat.」— present, 6 lines, inside the Notes box, no spill.
- Fiche lucky bag (`:123–128` + French note, box 470 → 570): 開賣：12月1日，
  一袋249元 / 限量：10萬袋 / 頭獎：台積電股票1張，2名 / 現金獎：1萬元，
  20名 / 二獎：台積電10股，300名，開卡立即抽 / 登錄抽開獎：2027年2月19日 /
  「Tirage d'enregistrement le 19 fév. 2027.」— all present on the P5 card,
  inside the taller cream box with clean bottom padding (box bottom 2411.6,
  footer line 2596).
- Old conflated wording absent from every SVG and both PDF text layers:
  「及10股（300名）。」 0×, 「Tirage le 19 fév.」 0×, 「開獎：2027年2月19日」
  as a bare line 0× (the only hit is the substring of 登錄抽開獎）,
  「登錄序號可以抽台積電股票1張」 0×.

## Untouched, verified intact

- Para `:33` registration window: 「序號登錄12月9日到2027年2月17日，
  2027年2月19日開獎。」— present, unchanged.
- Ex. 70 (registry) stem + options + key C 1張; ex. 76 (registry) fill stem +
  key 2月19日 — present on the P5 card and in the P8 keys list
  (70. C — Le gros lot : 1 action TSMC. / 76. 2月19日 — Le tirage des lucky
  bags, c'est le 19 fév. 2027.). Key 76's note is unchanged per brief: it
  names the registration draw, which IS Feb 19.
- 冬至12月22日 ×1 (P7 teaser, card viewed), 平安夜12月24日 ×1, 12月21日 0×.
- Hi-Life 249元福袋 on sale Dec 1: 「12月1日開賣」 ×1 (para + fiche),
  「12月9日開賣」 0×. Remaining 「12月9日」 ×2 are WTT finals Dec 9–13 and
  the registration start — both correct.
- Spoonbill 四分之一 ×5 (para, gloss, Fiche, ex. 90/97, P8 128) /
  三分之一 ×2, both MCQ distractors (ex. 90 B, P8 128 B); un tiers/Un tiers
  0×.
- Bocchi 11月13日 ×2, Leslie 2027年1月4日 ×3, DoReMi 12月4日起 — intact.
- No other French note in the edition states the 10-share mechanism:
  checked content7.py (ex. 106 note 「Un lucky bag Hi-Life coûte 249 NT$.」,
  quote gloss 「Le gros lot du lucky bag, c'est une action.」) and
  content8.py (ex. 114/123/137 notes, all price/count only) — none stale,
  none changed.

## Keys

- All 150 printed keys re-verified: `p8.py compare` vs core build 10 CLEAN,
  keydiff=[] — no key changed. Registry recount: 單選 A 21 / B 19 / C 27;
  單選+完形 A 27 / B 25 / C 27 (matches the core build-9 KIT figure).
  Ex. 90 C, ex. 97 四分之一, ex. 128 C, ex. 70 C, ex. 76 2月19日.
- P5 keys 65–82 spot-checked stem-vs-key on the P5 card (65 A 12月2日到3日,
  66 B 超過6萬人, 67 C 旺角創興廣場, 68 B 10元, 69 A 249元, 70 C 台積電股票
  1張, 71 周杰倫, 72 窮, 73 芙莉蓮, 74 900, 75 249, 76 2月19日, 77 B 498元,
  78 C 50元, 79–82 match) — all correct. P8 keys list read in full on the
  P8 card: 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 128. C.
- Weekdays re-checked in build 7 and unchanged since (no date touched):
  12/12 Sat, 12/14 Mon, 12/15 Tue, 12/16 Wed, 12/17 Thu, 12/18 Fri,
  12/19 Sat, 12/20 Sun, 12/30 Wed, 12/31 Thu. Arithmetic re-checked
  (249+249=498, 10×5=50) — unchanged.

## Geometry / gates (all in scratch dir)

- run.py TOTAL 150, 0 overflow. P5-main ends col 2/2 y=2507 (bottom 2560);
  the core build-10 P5-main ends 1763 — the edition's P5 flow has always run
  longer than the core's (French glosses; build 7 already ended 2259), and
  the +248 here is the para (+2 lines) + gloss (+1 line) growth plus the
  column reflow it triggers. No overflow; the match_set ends well above the
  footer on the viewed card.
- checks.py PASS (8 quotes 2×, SIMP_ONLY_HITS [], chart dots exact).
- Freeze baseline 8/8 (core build-10 p5 `db78c2ec…` reproduced); freeze diff
  vs core build 10 adjudicated PASS — added CJK 16, all 法/語 (badge +
  footer, same as build 7); added Latin 495 (+1 vs build 7, gloss rewrap).
- p8.py extract 150/150; compare CLEAN, keydiff=[].
- occlusion_audit.py 0 flags (selftest OK). boxtitle_check.py 49 titles,
  755 body lines, 0 DEFECT, 0 OBSERVE. spill_sweep.py 42 boxes, 161
  candidates, 0 SPILL (161 OBSERVE — build 7's 159 plus 2 reflow shifts of
  the same adjudicated class; diff vs build 7 shows only y-shifts).
- D2 eaten-space scan: print/web 1362 small-gap adjacencies each, identical
  sets; 0 SPACE — no space-intended junction eaten.
- Print-vs-web pdftotext: raw sorted diff is exactly 1 extra blank line in
  web (1203 vs 1202 — known masthead reading-order artifact, same as
  builds 4–7); -layout sorted multisets byte-identical.
- Raw sorted print-text diff build 7 → build 8 shows exactly the intended
  line changes (para/gloss rewrap, fiche lines, French note) plus 10 blank
  lines from the P5 reflow; -layout diff is confined to P5 rows.
- P8 last content baseline MEASURED from PDF span origins: 1906.62 pt
  (2542.2 px), footer 1968.00 pt, gap 61.38 pt — identical to builds 5–7.
  No footer intrusion.
- All 8 cards viewed: no overflow, overlap, or footer intrusion on any page.

## Known residual (NOT a defect)

- P2 weather box still TO-FILL (core open item, unchanged).
