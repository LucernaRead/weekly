# FIX-LOG — 2026-w53-zh-cn-ko (independent proofread round2, NOT FINAL → fix)

Date: 2026-12-22. Source of findings: proofread-round2-independent.md
(first line NOT FINAL, 5 findings). Explanation layer only; frozen
Simplified core text untouched. Not published (no insert/commit/push/
index.json). Awaiting a fresh full independent proofread round.

## Fixes (count-asserted Python replace, two-phase; scratch fix_round2.py)

1. 跨年夜 mistranslation 섣달그믐 밤 (lunar New Year's Eve) → 새해 전날 밤
   at all 8 logical places (10 source occurrences: P3/P6 prompts are
   duplicated in height-calc + draw strings):
   - content12.py ×2 (P1 gloss, P8 Q1 note)
   - content34.py ×3 (P3 여러분은요 ×2, P8 Q32 note)
   - content56.py ×2 (P6 여러분은요 ×2)
   - content7.py ×1 (P7 sentence prompt)
   - dump_reg.py ×1 (.text.md title), ABSTRACT.txt ×1
   Whole-book grep 섣달그믐 = 0 (svg/, *.py, ABSTRACT.txt, .text.md,
   pdftotext; no legitimate lunar-eve context exists in this issue).
2. P7 golden sentence Korean: 「연휴는 짧고, 휴가가 길게 만들어요」
   → 「연휴는 짧지만, 연차를 붙인 사람들이 길게 만들어요」
   (subject 拼假的人 and object restored; content7.py ×1).
3. P8 Q14/Q115 notes: 「새해에는 고속도로 무료 통행이 없어요」
   → 「원단 연휴에는 고속도로 무료 통행이 없어요」
   (元旦假期 only, not the whole new year; content12.py ×1, content8.py ×1).
4. P8 Q90 note: 「337 - 316 = 21이에요」 → 「337 - 316 = 21퍼센트포인트예요」;
   Q91 note: 「100포인트 미만이에요: 325에서 225 넘음을 빼요」
   → 「100%포인트 미만이에요: 325에서 225를 넘는 값을 빼면 100 미만이 돼요」
   (content56.py ×1 each).
5. WEEKLY-KIT freeze counts re-measured after the fix (freeze.py diff
   --strict-cjk re-run, not copied): added CJK 3,615 = 3,581 Hangul +
   34 Han/book-title marks; added Latin 168. KIT Gates section, four
   SHA, pipeline sizes, seam/pdftotext/render-diff numbers updated to
   post-fix measurements.

P5 shàitú kept (text.md ×1, pdftotext ×1, shàitu ×0, visible on card).

## Rebuild

run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE →
dump_reg.py --textmd → render under atomic lock
(w53-zh-cn-ko-fix2 pid=77237 2026-12-22T06:52:13Z, MemAvailable
1697MB ≥500MB, own lock released) → render.py + flate_to_jpeg q80 +
font_dedup (print) → webpdf.py + flate_to_jpeg q80 + font_dedup (web).
Print raw 8,039,098 B → q80 6,075,767 B → final 964,284 B;
web raw 2,132,394 B → q80 1,613,652 B → final 801,944 B.

## New four SHA

- text 55,166 B `98dad2ca64c4e26f65cc8a551893b12e12a064a752165bd28b8039615ad260f1`
- print 964,284 B `46869727fd0cfcaf83bf60b8a80ebd820f0ed4d0e2d5379a1bcf2227de26ba32`
- web 801,944 B `7ebcd0b264d8bb294bbc4063915dac9987c92011d5904aef715cd8a23ea076fe`
- ABSTRACT 577 B `60706fb5a9a9cd4c642954254aad62183479d3e39bc7d0552336bf3be74676d6`

## Gates re-run (logs in scratch-zh-cn-ko/*-fix2.log)

- freeze baseline rc=0, 8/8 core SVGs byte-identical, core unchanged.
- freeze diff --strict-cjk rc=1 adjudicated (Korean edition): added
  CJK 3,615 = 3,581 Hangul + 34 Han/marks quoted in Korean notes
  (《活久久》《沙丘3》《如约》《原神》智/词元); added Latin 168.
  Han multiset deficit = furniture only (第×8 版×16 共×8 +
  简体中文正文英语讲解 badge), excess = the 22 quoted Han (+12 《》).
  Frozen Simplified core zero drift.
- p8.py compare CLEAN: 150/150, missing=[] extra_count=0
  uncertain=[] keydiff=[] (note-set equality).
- occlusion_audit 0 flags (selftest OK). boxtitle 107 titles /
  917 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep
  39 boxes / 199 candidates, 0 SPILL. style_check rc=0 (P8 min font
  9.98pt ≥9.75, badges 135, no mismatches). pdf_edge_scan 0 TOUCH /
  0 NEAR.
- Seam scan bidirectional (SVG run coordinates, whole book): 4,242
  junctions (Han↔Hangul, Hangul↔Latin/digit/punct both ways);
  advance-gap minimum −0.10 units (rounding, core-inherited).
- .text.md internal-semantics grep 0 (standalone serif/sans, colour
  codes, font names, process words, build paths); TO-FILL ×8.
- PDF: both 8pp 1462.5×2025pt. pdftotext print=web byte-identical,
  53,901 B, TO-FILL ×8, 섣달그믐 ×0, shàitú ×1. pdffonts both:
  Noto Serif/Sans CJK SC + KR only (no TC/JP) + Newsreader +
  UnifrakturMaguntia, emb/sub/uni all yes. Render diff web vs print
  72dpi mean 0.000338 ≤0.0005 (P1 0.001070 large-image downscale).
- Visual: all 8 cards viewed — fixes visible (P1 gloss 새해 전날 밤,
  P3/P6 여러분은요, P7 prompt + golden sentence, P8 Q1/Q14/Q32/Q90/
  Q91/Q115 notes), no overflow/overlap/tofu/footer intrusion;
  P5 shàitú visible; P8 last answer clear of footer.
