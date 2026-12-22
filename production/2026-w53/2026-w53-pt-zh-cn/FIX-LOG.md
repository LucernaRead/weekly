# FIX-LOG — 2026-w53-pt-zh-cn (after proofread round 2 independent, 2026-12-22)

Scope: only the 2 findings in proofread-round2-independent.md. Not published.

## 1. ABSTRACT.txt rewritten
- Abstract is NOT embedded in the printed pages (no match in svg/*;
  run.py/render.py never read ABSTRACT.txt), so only ABSTRACT.txt changed;
  no re-render. text/print/web SHA unchanged (below).
- Removed banned phrasing 读新闻学葡萄牙语; framework now follows the FINAL
  it-zh-cn abstract: 以本周话题为素材的150道练习与答案，简体中文讲解，
  学葡萄牙语读巴西跨年周. Simplified Chinese, single line, no ASCII quotes.
- Qualifier restored: 预计超过10亿雷亚尔 (body/Q117: 奖金预计超过10亿雷亚尔）.
- 1.743雷亚尔 -> 1743雷亚尔 (body figure R$ 1.743, Portuguese thousands dot).
- New ABSTRACT.txt: 498 B, sha256
  2da7facf9e5356e0edd588f9b7dd9c4cf9e19a914768f2847e9ea438c6c06390
  (was 432 B df272006758badcda665eff0f87c600ebcd13452797cb1937a9c587700a449a5).
- Out of scope, flagged for parent: the same 1.743雷亚尔 string also sits in
  3 printed answer notes (content12.py:57, content56.py:203, content8.py:43).
  Round 2 did not flag the printed notes; left untouched per fix scope.
  Fixing them would need a re-render + full gate re-run.

## 2. WEEKLY-KIT.md measurements updated to re-measured values
Re-measured 2026-12-22 (QC in scratch-fix-pt-zh-cn/qc, no f-prefix names):
- freeze.py diff core-pt -> edition: added CJK 3,031 (was 3,057),
  added Latin 304 (was 305).
- Han-node face scan of 8 SVGs: Noto Serif CJK SC 299 nodes (was 305),
  Noto Sans CJK SC 278, non-SC 0.
- boxtitle_check.py: 20 titles, 273 body lines (was 280), 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 31 boxes, 0 SPILL / 73 OBSERVE (was 78).
- pdftotext -layout print = web = 105,955 B (was 105,636), cmp clean;
  plain 51,889 B unchanged.
- ABSTRACT byte count/SHA pin in KIT updated (498 B, sha above).
- proofread-round1.md: layout figure corrected to 105,955 B + fix note appended.

## Gates re-verified
- freeze diff, boxtitle, spill, han-node scan, pdftotext print/web: re-run
  above, all match the values now in KIT.
- Print/web/text files byte-unchanged (SHA below = round-2 values), so
  occlusion 0 flags / p8 CLEAN / kinsoku 0 from round 2 stand as-is.
- No render performed, render lock not taken.

## Four SHA256 (final)
- 2026-w53-pt-zh-cn.text.md — 51,461 B — 3d78d6fa182b9d5eff322c26f5acc6989dbab2496bbc922c90c98168043a5f3f
- A-Lucerna-VOL10.pdf — 1,117,166 B — ade4c4e3719b34501292da79a0844a80d2696de6509dda73577d99d24ed06ced
- 2026-w53-pt-zh-cn.web.pdf — 782,896 B — 4f5a587d83cee0b983d12c4f1fa3872e2592ade9a118a8a13dbf31a2819a3bf6
- ABSTRACT.txt — 498 B — 2da7facf9e5356e0edd588f9b7dd9c4cf9e19a914768f2847e9ea438c6c06390

## Fix2 (2026-12-22): printed answer notes 1.743雷亚尔 -> 1743雷亚尔
- Parent ruling: same true error as ABSTRACT, must fix before publish.
  Count-asserted exec edits, Chinese explanation layer only:
  content12.py:57 (Q6 note), content56.py:203 (Q85 note),
  content8.py:43 (Q126 note), each old-string count 1 -> new count 1.
  Portuguese frozen: R$ 1.743 stems/body and Q6 key "1.743" untouched.
- Full re-render under render.lock.d (atomic mkdir, owner
  w53-pt-zh-cn-fix2 verified own, MemAvailable 958,756 kB >=500MB,
  released own lock only). run.py TOTAL 150, zero warnings
  (A2 47/B1 72/B2 31, by page 10/18/18/18/18/18/12/38, model 90).
  Only svg/p8-avaliacao.svg changed vs before (p1-p7 byte-identical);
  .text.md diff is exactly the 3 notes.
- Gates re-run (scratch-fix2-pt-zh-cn/qc, no f-prefix names):
  freeze baseline core-pt 8/8 byte-identical, core unchanged;
  freeze diff added CJK 3,031 / added Latin 304 (unchanged);
  p8 compare CLEAN, note-set 150/150, missing=[] extra=0
  uncertain=[] keydiff=[]; occlusion selftest OK, 0 flags, NEW 0;
  boxtitle 20 titles/273 body lines/0 DEFECT/0 OBSERVE;
  spill 31 boxes/0 SPILL/73 OBSERVE; kinsoku whole-book 0;
  han nodes Serif SC 299 + Sans SC 278, non-SC 0, kana/hangul/
  cyrillic 0, pdffonts SC only; .text.md internal grep 0,
  stems/quote sources (Página 1-7)/TOC Pág.2-8+badges present,
  dup long lines none; pdftotext print=web byte-identical
  (plain 51,886 B, -layout 105,954 B), both 8 pp 1462.5x2025 pt,
  P8 min font 10.125 pt; compression render mean-abs-diff worst
  print 0.000116 / web 0.000469 (<=0.0005); 8 cards viewed clean
  (P8 Q6/Q85/Q126 now 1743雷亚尔, key/stems R$ 1.743 retained);
  TO-FILL text/print/web 14 each.
- ABSTRACT.txt unchanged (498 B, 2da7facf...). Not published.

## Four SHA256 (fix2 final)
- 2026-w53-pt-zh-cn.text.md — 51,458 B — 9092087c02023cb6273c78bfc39263d663bd2b0b7f905661b6a97ada1df6f41d
- A-Lucerna-VOL10.pdf — 1,117,168 B — 2318e8ecb3214785ca13f61fa53e5d4459a3a09d7213715a7aeaf3ce6cda9402
- 2026-w53-pt-zh-cn.web.pdf — 782,900 B — e5388ad869719f2c5f852a840dd4be37cd1f34ab68d735986aeddfa8c04bcc6d
- ABSTRACT.txt — 498 B — 2da7facf9e5356e0edd588f9b7dd9c4cf9e19a914768f2847e9ea438c6c06390
