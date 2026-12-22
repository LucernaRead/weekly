# FIX-LOG — 2026-w53-zh-tw-ja (independent round 2, 6 findings)

Fix round only; NOT FINAL, NOT published. Traditional Chinese core,
exercise stems and answer keys frozen; only the Japanese explanation
layer + ABSTRACT + KIT numbers changed. All edits applied to build
sources by counted Python replace (each old string count == 1).

## Item-by-item
1. P5 GSAT gloss (content56.py): 「12月28日から25日です」
   -> 「12月28日からあと25日です」.
2. P7 golden quote (content7.py) + ABSTRACT.txt:
   「一つの深夜、二つの都市、3連休」 -> 「一つの真夜中、二つの都市、3連休」.
   P1/P3/P7/P8 「深夜0時」 kept (0時 qualifier present).
3. 散場 mistranslated as 帰路 -> 退場, all 7 occurrences:
   P2 band 「10連休、退場、初日の出」 (content12.py);
   answer 19 note 「終了後の退場：散場。」 (content12.py);
   P7 B1 head 「退場・試験語彙」, expl 「散場（退場）」,
   golden quote 「終夜運行の捷運、退場の計画。」 (content7.py);
   answer 135 note 「カウントダウン後の退場。」,
   answer 149 note 「まず退場、次に日の出。」 (content8.py).
   Post-fix grep 帰路 = 0 in sources, SVG, .text.md and print text;
   退場 = 7 in .text.md and print layout text.
4. P7 B1 expl (content7.py): 「學測」 -> 「學測（大学入試）」
   (full line: 4語：散場（退場）、分流（分散）、學測（大学入試）、
   試場（試験会場）。); answer 107 note 「學測は1月。」
   -> 「學測は1月22日から。」 (core fact: GSAT Jan 22-24).
5. P2 Taipei Metro gloss (content12.py):
   「0時から6時に南京三民駅か…」 -> 「1月1日0時から6時に南京三民駅か…」.
6. KIT self-check numbers re-measured after re-render:
   freeze strict-CJK added CJK 4,355 (was KIT 4,330; round-2 measured
   4,341 pre-fix, fix adds net Japanese-layer characters);
   JP sans SVG nodes 837 (was KIT 834; round-2 measured 835 pre-fix);
   pdftotext -layout 90,634 B (was KIT 90,481 B; round-2 measured
   90,603 B pre-fix). KIT four SHA updated to the new files.

## Re-render
run.py rc=0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
Render under atomic render.lock.d (owner.txt verified own, only own
lock released; memory available 976 MB at claim): render.py (8 cards
+ print raw) + tools/webpdf.py (web raw), then flate_to_jpeg.py q80 +
font_dedup.py on print AND web, export_zhtw_textmd.py for .text.md.

## Self-check gates (all re-run on the fixed build)
- checks.py PASS (8 quotes 2x, SIMP_ONLY_HITS [], P4 dots / P6 bars exact).
- freeze baseline 8/8 byte-identical, core SVGs unchanged.
  freeze diff --strict-cjk rc=1 adjudicated: added CJK 4,355 all
  Japanese explanation layer. TC-face node diff vs core: removals
  only badge/page-line/gloss-prefix/word-of-week (translated) +
  P3 ・ run split; additions only badge run splits + that ・ split.
  Traditional Chinese text frozen, zero change.
- p8 compare CLEAN 150/150, keydiff=[].
- occlusion_audit 0 flags (positive control fired);
  boxtitle 48 titles 0 DEFECT / 0 OBSERVE; spill 0 SPILL.
- Seam scan both directions: 2,900 junctions each, min gap -0.08px,
  0 overlaps (<-0.5px). Kinsoku line-start violations 0.
  P8 answer min 13.0px = 9.75pt, last baseline y=2542.16 (footer 2580);
  P8 notes full-coverage crop visually checked, no occlusion.
- Dual CJK layering: SVG Noto Serif/Sans CJK TC + JP only
  (JP sans 837, JP serif 1, TC serif 1,337, TC sans 154);
  pdffonts print/web TC+JP only (plus Newsreader/DejaVu/
  UnifrakturMaguntia), no SC/KR, all emb/sub/uni = yes.
- pdfinfo both 8 pages 1462.5x2025pt. pdftotext -layout print = web
  = raw stages byte-identical, 90,634 B. TO-FILL 24 in print, web
  and .text.md (unchanged).
- Final vs raw render diff 72dpi grey mean abs: print max 0.000145,
  web max 0.000106 (gate <=0.0005).
- .text.md internal-semantics grep 0 per class (serif/sans/colour
  codes/Noto/SOP/proofread/lint/scratch/freeze/registry/occlusion/
  cover), 帰路 0, 「一つの深夜」 0.
- All 8 cards viewed page by page: no overflow/overlap/footer
  intrusion; fixed strings visible in place (P2 band + gloss,
  P5 gloss あと25日, P7 head/expl/quote, P8 answers 19/107/135/149).

## New four SHA
- 2026-w53-zh-tw-ja.text.md 53,894 B
  a6c55de26f2f569347bada0d7097dae244810de5cb9dd1593193e9396b87ca9a
- Lucerna-VOL10-zh-tw-ja.pdf 1,394,814 B
  6bf39f73494a00f6e7c7d38cb69c9c5c30edd8f19e060237ae2a7830dc38bfb8
- Lucerna-VOL10-zh-tw-ja-web.pdf 1,159,064 B
  49170d0f53c8828c8e3774101472e6cd701a98e3a440e705d7709e885701c2e1
- ABSTRACT.txt 558 B
  c317683e487d64b6b18aefb8a3061d7e9adc75d003cd89c83bf3f56b6c219c75

Awaiting coordinator-assigned independent full re-proofread.
