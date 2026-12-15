# FIX-R2 — 2026-w52-de-zh-tw (PROOFREAD-R2 NOT FINAL, 2 defects)

Date: 2026-12-15. Fixer round; not a FINAL verdict — fresh independent
full proofread round still required.

## Fixes (content7.py only, German core frozen)
1. P7 intro: 「這一版屬於語言：」→「這一版專講語言：」
   ("Diese Seite gehört der Sprache" = devoted to language).
2. P7 FEHLERKLINIK sinken/steigen note: 「所以工資是上升。」→
   「所以最低工資上升。」(grammar + Mindestlohn precision).

## Same-class sweep (whole edition, explanation layer)
- 屬於: exactly 1 hit edition-wide (the fixed intro); none left.
- 是+上升/下降/增加/減少/提高/降低/變成/成為: only the clinic gloss
  definitions 「sinken 是下降，steigen 是上升。」(correct copula gloss);
  the ungrammatical predicate use was the fixed one. Other 是X hits are
  還是/不是/是原形/是德語 etc., all grammatical.
- 進行/通過/對於/關於/被…了 calque patterns: 0 hits.
- Frozen German gehört (P3 Sissi) and steigt sentences (P6 article,
  P8 Q-notes/stems) untouched; replacements were exact-count (1 each)
  in content7.py only, no same-string spill into P8 reading passage.

## Rebuild (clean)
SVG rebuilt (run.py TOTAL 150, no FLOW OVERFLOW/TOO WIDE), dump_reg
re-exported text (2,186 lines, 44,326B) + reg.json. Old 8 cards and
both PDFs deleted before rendering; 8 cards + print + web re-rendered
under render lock `/home/hatch/workspace/weekly-git/tools/render.lock.d`
claimed 2026-12-15T05:42:08Z, avail 1472MB (≥500MB gate), owner.txt
w52-de-zh-tw-fix, own lock released after pipeline rc=0
(render.py → webpdf.py → flate_to_jpeg q80 web+print → font_dedup
print+web). P7 card visually inspected: both fixes in place, no
overlap/clipping.

## Gates re-run (all rc=0)
- verify.py rc=0; TOTAL 150 continuous.
- occlusion_audit: selftest OK, 0 flags, 0 NEW vs core-de.
- boxtitle_check: 30 titles, 291 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
- spill_sweep: 32 boxes, 99 candidates, 0 SPILL, 99 OBSERVE.
- p8.py compare: CLEAN, core 150 noted = edition 150 noted,
  missing=[] extra_count=0 uncertain=[] keydiff=[] (note-set equal).
- pdftotext print = web byte-identical, 44,972B,
  sha256 8c94a7f032aeeac47cf28cbfebca47376b6615f197fdc0e33bde306ac431e0dd;
  web text layer present; both PDFs 8 pages, 1462.5x2025 pts.
- TO-FILL 1–10 each exactly once in text export and print text.
- pdffonts print+web: Noto Serif/Sans CJK TC faces only, no SC/JP/KR.
- Render diff 50dpi gray mean abs/255: web raw→final (q80) max
  0.000194 ≤ 0.0005 (q85 not needed); print slim→final 0.0.

## New deliverables (measured)
- text `b3c11df1c1d9667159a08b106e2f73e1c59280051f4af4563af95f3577111f85` 44,326B
- print `ce162f83f034b642ee4197ec98bb176d3439be7c629efa3b5f741e5df8aecd8d` 869,323B
- web `b1dbc8bb3bc8849995c36a82f772debe01e2217f16e294ff90f94882376e6429` 615,792B
- ABSTRACT `2907b84dfe2db97a7edeb444368a5e3c9c1b81c80aa9cc2ea0d676303c7493ae` 411B (unchanged)

KIT counts updated to the above. Not inserted/committed/pushed;
weekly-direct untouched.
