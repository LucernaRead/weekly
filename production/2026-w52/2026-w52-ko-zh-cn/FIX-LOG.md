# FIX-LOG — 2026-w52-ko-zh-cn builder round

All changes are explanation-layer (Chinese) or measurement-layer;
Korean core text byte-frozen (Hangul multiset diff empty per page).
57 map entries / 61 replacements, count-verified two-phase
(scratch map.json + apply_map.py), plus svglib advance-cache patch.

1. Defect-class sweep: see WEEKLY-KIT.md counts (연휴/首次 scope/
   의사환자 분율 caliber/접종률 object share/연장 전반/flu subject
   + 2020-01-wk2 caliber/deadline inclusivity/tense incl. Q32/
   直播/market 13:00–21:00/高危人群/number format).
2. ABSTRACT.txt rewritten natively (423 B, single line, no ASCII
   double quotes, flu caliber with 住院患者 subject).
3. svglib.py: unkerned per-char run advance + text_w (CairoSVG
   draws unkerned). Boundary ink worst -2.45pt (core) -> -0.17pt.
4. Path repointing core-ko -> edition dir (OUT/BASE/ED).
No content facts changed; TO-FILL 7 verbatim; keydiff [139] only.

## Fix takeover 2026-12-14 (round-4 NOT FINAL)

Predecessor fixer (drained) had already: removed the P7 B1 head
tail 预订与考试 (content7.py back to core head), changed Q29
answer note 两天 -> 两晚 (content34.py), regenerated SVG + text.md.
This takeover completed:
1. P7 B1 head now `B1 '-부터 -까지' — 기간　期间` (content7.py:29,
   width 324.8/422.5px). All band/box/column heads re-checked
   one by one against Korean column content: no other mismatch
   (Chinese tails all match their Korean heads; Korean-only heads
   are core heads).
2. Same-class re-sweep verified in sources + PDF text: 연휴=连休
   x13 PDF + ABSTRACT x1 (incl. P7 quote, Q140 三天连休), 假期 0,
   桥假 0 (法定假日 = 공휴일 only); 의사환자 분율 每1,000名门诊患者
   x5, 每千人 0; flu subject 流感住院患者1,738人 x6 PDF + ABSTRACT,
   2020年1月第2周1,956人以来最高, 七年最多/纪录 0 in Chinese layer;
   처음 scope: 首次连办两晚 family x6 PDF (P7 quote/Q31/Q43/Q109/
   Q139/Q143), only Q31 with full 12月24日、25日 dates, ABSTRACT
   首次于12月24日、25日连办两晚, 首次主持年末歌谣庆典 x2 (Q74/Q112),
   Q29 两晚 (两天 only in 예약대기 deadline note). KIT count corrected.
3. Rebuilt: run.py TOTAL 150 zero warnings; dump_reg 150;
   textmd 558 items; render under render.lock.d tight polling +
   MemAvailable >=500MB gate (claimed 2026-12-14T22:41:07Z, own
   lock released) -> cards + print + webpdf + flate_to_jpeg q80 +
   font_dedup. Web q80 render diff max 0.000278 <= 0.0005 (no q85);
   print slim max 0.000083.
4. Gates re-run: freeze baseline 8/8 byte-identical, core SVGs
   unchanged; freeze diff rc 0 (added Latin 12 adjudicated);
   Hangul multiset per page identical core vs edition
   (1292/1362/1328/1080/1287/1069/1023/1293, diff empty);
   p8 compare CLEAN 150/150 missing=[] extra=0 keydiff=[139];
   occlusion_audit 0 flags NEW vs core 0; boxtitle 104 titles
   0 DEFECT/0 OBSERVE/0 marginal; spill 52 boxes 0 SPILL;
   check_core gloss fails 0, P7 quotes 8/8, orphan 0;
   check_gloss 11 known instruction-line/hyphen false positives;
   PDFs 8pp 1462.5x2025pt, pdftotext print=web byte-identical
   51,327 B, TO-FILL 7; pdffonts KR+SC, no JP/TC;
   P8 answer min 9.98pt, last baseline 1897.76pt.
   P7 card viewed: B1 head 期间 fits, no overflow.
5. New four SHA: text 40,041 B 7adea63c...fb9167; print 727,409 B
   5d9a4b1e...8df6f; web 1,500,155 B 661116e5...ff93;
   ABSTRACT 423 B e97501c0...0568 (unchanged).
Korean frozen, TO-FILL 7, 150 exercises. Not final: fresh full
independent proofread required. No insert/commit/push.
