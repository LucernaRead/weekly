# Self-proofread round 7 — W51 zh-tw-nl build 10 (Hi-Life 10-share mechanism split)

- Agent: fix-zh-tw-nl-10share-dec08
- Date: 2026-12-08 (build 10; mirror of core-zh-tw build 10, round-8 proofread FINAL, 0 issues)
- Basis: core-zh-tw `content56.py` build 10 (para :32, gloss :34, fiche :126–128), re-verified
  against the source before editing: applealmond.com/posts/334947 (crawled 2026-12-08 12:45 UTC) —
  第一重 登錄序號抽 = 台積電股票1張 (2名) + 現金1萬元 (20名), registration Dec 9–Feb 17, 2027,
  drawn Feb 19, 2027 15:00; 第二重 開卡立即抽 = 台積電股票10股 (300名), revealed at card
  opening, no registration, "與登錄序號抽出的整張台積電股票是不同獎項" (L76). 249元羊年福袋
  on sale Dec 1 (L14/L22/L136). CTEE 2026-12-03, WalkerLand, blocktempo, vocus cited in the
  brief agree; the applealmond page alone confirms both mechanisms and all dates used.
- Method: whole-edition sweep of sources + SVGs + `.text.md` + both PDF text layers (reading-order
  extraction via PyMuPDF; `pdftotext -layout` interleaves columns and breaks long-string checks —
  see note below), all 8 cards viewed, all gates re-run from scratch. Logs in
  `hidden_files/w51/scratch-fix-zh-tw-nl-10share-dec08/`.

## What changed (content56.py only)

1. Para :32 → core build-10 wording verbatim: "登錄序號抽台積電股票1張（2名，約231萬元）
   及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。"
2. Gloss :34 (Dutch) → split: "Met het serienummer maak je kans op 1 aandeel TSMC
   (2 winnaars) en 10.000 dollar contant (20 winnaars); de trekking is op 19 februari 2027.
   Bij het openen van de kaart maak je meteen kans op 10 aandelen TSMC (300 winnaars)."
3. Fiche :123–128 → core lines verbatim: "現金獎：1萬元，20名" added;
   "二獎：台積電10股，300名，開卡立即抽"; "登錄抽開獎：2027年2月19日".
   Fiche box 470 → 570 (same as core build 10). Dutch grey para under the fiche kept
   (mirrors core's untouched English line: top prize + its Feb 19 draw only — still true).
4. Untouched as required: para :33 (registration para), ex. 70 (key C 台積電股票1張),
   ex. 76 (key 2月19日, Dutch note "De trekking van de gelukszakjes is op 19 februari 2027"
   — the registration draw; core kept it too). No key changed anywhere.

## Dutch-layer sweep (P5 cascade lesson)

Grep of all Dutch notes/gloss boxes for the same facts (10-share mechanism, Hi-Life dates,
冬至, spoonbill): the only stale Dutch wording was the P5 gloss :34 (fixed above). Checked
and clean: P6 gloss "Ongeveer een kwart van alle kleine lepelaars…" (een kwart ✓);
keys 90/97/98/128 notes "Een kwart overwintert in Tainan" ✓; "een derde" 0× anywhere;
P7 VOL.9 preview "冬至12月22日、平安夜8年最大滿月12月24日" ✓ (unchanged, correct);
WTT finals "12月9日到13日" (correct, not a 福袋 date); registration "12月9日到2027年2月17日"
(correct). No other Dutch note mentions the lucky-bag draw.

## Earlier core fixes verified intact (sources + SVGs + text.md + both PDFs)

- 冬至12月22日 ×1 (content7.py:148); 冬至12月21日 0×.
- Hi-Life 249元福袋 12月1日開賣 ×1; 12月9日開賣 0×.
- spoonbill 四分之一 ×5 (para, gloss, fiche, ex. 97 key, ex. 128 stem/key note);
  三分之一 ×2 — the two MCQ distractors only (P6 ex. 90 option B, P8 ex. 128 option B).
- 平安夜滿月12月24日 — unchanged, correct.

## Whole-edition string sweep (sources)

- New strings 1× each: 登錄序號抽台積電股票1張 / 現金1萬元（20名） /
  開卡立即抽台積電股票10股（300名）/ 現金獎：1萬元，20名 /
  二獎：台積電10股，300名，開卡立即抽 / 登錄抽開獎：2027年2月19日 /
  10.000 dollar contant / Bij het openen van de kaart.
- Old error strings 0×: 登錄序號可以抽 (the both-prizes-one-draw para);
  Dutch "of 10 aandelen (300 winnaars); de trekking is op 19 februari 2027" 0×.
- Both PDFs (PyMuPDF reading order): all 17 fixed-string checks PASS in print AND web,
  incl. both new para clauses, both Dutch gloss clauses, all three fiche lines, para :33,
  and all negatives above. 三分之一 count 2, 四分之一 count 5 in each PDF.

## Gates (all re-run after the fix; logs in the scratch dir)

- run.py: rc=0, TOTAL 150; 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 44 / B1 74 / B2 32;
  by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; by type 單選 67 /
  完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1.
- MCQ key balance (registry, 79 MCQs): A 27 / B 25 / C 27 — matches core build 9/10 KIT;
  the build-8 B→C moves at ex. 90 and ex. 128 are reflected. This edition's KIT had no
  balance line; one is added with build 10.
- checks.py: PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact).
- freeze baseline: 8/8 SVGs byte-identical, rc=0.
- Freeze diff build 9 → build 10: ONLY p5 changed (+28/−8 strings, +46 CJK, +5 Latin
  from the Dutch gloss rewrap); p1–p4/p6–p8 +0/−0. Added CJK all from the split wording.
- Freeze diff vs core build-10 SVG: STRICT-CJK FAIL is the standing fan-out adjudication —
  only added CJK are 荷/蘭/語 (the P1 badge "繁體中文正文　荷蘭語講解", the only new
  Chinese in this edition, per KIT); added Latin strings are the Dutch explanation layer.
- p8 extract: 150/150. p8 compare vs core build-10 P8: CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[] (no key changed).
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 49 titles, 837 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep: 42 boxes, 0 SPILL, 172 OBSERVE (168 in build 9; the +4 are reflow
  re-appearances of the same adjudicated edge-proximity classes after the longer para/gloss
  pushed the P5 flow down — ABOVE/BELOW/SIDE at 28–56 px clearances, gutter-adjacent text,
  no spill). Fiche box measured in SVG: y=1841.6, h=570, bottom=2411.6; Dutch grey para
  ends y=2388.5, 23.1 px inside the box; box bottom 288.4 SVG units (216.3 pt) above the
  page bottom, 159.3 pt above the footer baseline (1968.0 pt).
- D2 scan v2: print 798 NOSPACE / 568 UNMATCHED, web identical sets, 0 SPACE verdicts.
  Delta vs build 9 (+1 NOSPACE, +8 UNMATCHED) is exactly the new split wording: all 28
  added junctions come from the new para/gloss/fiche strings, all 19 removed from the old
  error strings; UNMATCHED are wrap-split contexts, same class as build 9's 560.
- Render: lock claimed 2026-12-08T13:01:01Z (waited through ru/ko/pt/es holders, all alive,
  none touched), 1,218 MB available; render.py rc=0, webpdf.py rc=0 (2,119,785 B, 51,336
  text bytes), export rc=0; lock released 13:01:56Z, owner matched.
- Print/web text: `pdftotext -layout` 110,131 B each; byte-differ on one line only (the
  known P1 masthead spacing artifact, same as build 9); whitespace-normalised identical.
  Font minima per page identical on both PDFs: [12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75] pt; 0 spans below 9.75 pt.
- P8 last baseline MEASURED from PDF span origins: lowest key span origin y=1907.0 pt
  (key 38); footer baseline y=1968.0 pt — 61.0 pt clear, identical to build 9 (P8 SVG
  byte-identical to build 9). SVG max text y 2624.0 (footer).
- Cards viewed (all 8): no overflow, overlap, cut-off, or footer intrusion. P5: split
  para + Dutch gloss + 6-line fiche + Dutch grey para all inside the enlarged fiche box;
  ex. 70 key C, ex. 76 key 2月19日 correct. P6: spoonbill 四分之一 + een kwart intact.
  P7: 冬至12月22日 + 平安夜滿月12月24日 intact. P8: keys 70. C / 76. 2月19日 /
  90. C / 97. 四分之一 / 128. C correct; keys end well above the footer.

## Note on the first GATE-10 run

The first `pdftotext -layout` + whitespace-strip check failed 5 long-string checks
(split para clauses, Dutch gloss, fiche 二獎 line, para :33). This is a check-method
artifact, not a content defect: `-layout` interleaves the three P5 columns line by line,
so a sentence wrapping across layout lines gets other columns' text spliced into it and
the contiguous string never appears. Re-verified with PyMuPDF reading-order extraction:
all 17 checks PASS in both PDFs. The `-layout` check is kept for the print/web identity
gate only; long-string verification must use reading-order extraction.

## Verdict

**PASS — 0 open findings.** Build 10 mirrors core build 10 exactly on the split (para,
gloss, fiche, box 470→570), the Dutch layer carries the same split with no stale wording
left, no key changed, all earlier fixes intact, all gates green.
