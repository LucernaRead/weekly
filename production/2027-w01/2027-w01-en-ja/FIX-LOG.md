# FIX-LOG — 2027-w01-en-ja Q115 (2026-12-28)

Source: proofread-round2-independent.md (1 problem); core-en already fixed,
new core text 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e.

## Change (only this)
- content8.py cloze_defs Q115: ("A2", "wear", "wear＝複数") →
  ("A2", "wears", "wears＝三人称単数"). Stem/options unchanged
  (A. wears B. wear C. wearing; "the crowd (115)__ pink in Sydney").
- WEEKLY-KIT.md: core four SHA updated to post-fix core (re-hashed, match
  core KIT); this-edition four SHA + pdftotext size updated. Nothing else.

## Rebuild
run.py (TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE) →
dump_reg.py (150; A2 60/B1 68/B2 22) → export_text_fanout.py →
render under tools/render.lock.d (owner fix-en-ja-q115-230662,
2026-12-28T16:49:23Z, avail 1750MB, own lock released): render.py
cards+print raw, webpdf.py, flate_to_jpeg q80 both, font_dedup print.
Scratch: hidden_files/w01/scratch-fix-en-ja-q115/.

## Gates (rerun)
- occlusion_audit: selftest OK, 0 flags.
- p8.py compare vs core-en: CLEAN 76=76, missing=[] extra=0
  uncertain=[] keydiff=[150] only.
- pdftotext print = web byte-identical, 50,281 B; "115. wears
  (wears ＝三人称単数)" present, "wear＝複数" absent; both PDFs
  8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK JP only, no SC/TC/KR, emb=yes.
- P8 card viewed in full: clean, Q115 key wears visible in answers.

## New four SHA-256
- text 61,536 B f333e3de0019aa2d8fafb70d7fdd2fbf63bcf379b22703e2f752876ea0741e81
- print 862,097 B ba4071e1c900423b8f8a7a3f6e96044020eb759a8acc218cb4974e1ac89e908a
- web 744,433 B b2864f7728756567296c13e2368471ac11ce57805a69e116efc808b5d77d3e4b
- ABSTRACT 595 B df31beb0f6725a07998f2a24147b3108b110df5f12c024c4230a8cae7e932f0d (unchanged)

Not FINAL — independent re-proofread decides. No insert/commit/push.
