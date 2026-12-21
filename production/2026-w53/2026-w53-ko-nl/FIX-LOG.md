# FIX-LOG — 2026-w53-ko-nl, proofread-round2 coordinator adjudication (2026-12-21)

Dutch explanation layer only; Korean frozen layer untouched. Source edits
via exec Python replace with count assertions (scratch:
`hidden_files/w53/scratch-fix-ko-nl/apply_fix.py` etc.). No git, no
insert, no index.json change, not FINAL.

## Fixes (original → new, count)

1. Answer note 89 (`content56.py`): `Premie nationale pensioen: 10 procent`
   → `Premie nationaal pensioen: 10 procent` ×1.
2. Answer note 80 (`content56.py`): `onderwerp + bereik + werkwoord`
   → `onderwerp + per persoon + werkwoord` ×1.
3. Answer notes 66/71/72/76, `live kijken` nominalised, 4 places total
   (`content56.py`, each ×1):
   - 66: `BTS live kijken, 29 dec. 20.45 uur` → `BTS-livevertoning, 29 dec. 20.45 uur`
   - 71: `BTS live kijken, 29 december` → `BTS-livevertoning, 29 december`
   - 72: `Kaartje live kijken: 59.000 won` → `Kaartje voor de livevertoning: 59.000 won`
   - 76: `Live kijken, 20.45 uur` → `Livevertoning, 20.45 uur`
4. `in de laatste drie avonden` → `op de laatste drie avonden`, 2 places:
   ABSTRACT.txt ×1; answer note 31 (`content34.py`)
   `Zes grote shows in de laatste drie avonden` →
   `Zes grote shows op de laatste drie avonden` ×1.
5. P5 gloss (`content56.py`): `입춘 lente` → first
   `입춘 begin van de lente` ×1 — overflowed (P5 feature 1703/1560), so
   per adjudication shortened to `입춘 lentebegin`; that alone still
   overflowed (gloss wrapped 2→3 lines, feature 1703/1560), so the same
   gloss line was shortened `띠 dierenriemteken` → `띠 dierenriem` ×1,
   restoring the 2-line gloss and P5 feature 1550/1560. Final printed
   gloss: `띠 dierenriem · 입춘 lentebegin · 전망 vooruitzicht · 제시하다 presenteren.`
6. P3 gloss (`content34.py`):
   `생방송 live · 진행 presentatie · 편성표 schema` →
   `생방송 live-uitzending · 진행 presentatie · 편성표 uitzendschema` ×1.
   Gloss wraps to 3 lines in its box; P3 feature 1485/1560, no overflow.
7. P7 reader-letter disclosure (`content7.py`), deadline framing removed:
   `Let op: bij de deadline waren er nog geen echte brieven of beste teksten van pagina 8 binnen, dus het voorbeeld blijft staan, tot VOL.11.`
   → `Let op: er waren nog geen echte brieven of beste teksten van pagina 8 binnengekomen, dus het voorbeeld blijft staan, tot VOL.11.` ×1.

## Rebuild + gates (all re-run)

- run.py: TOTAL 150, zero warnings (no FLOW OVERFLOW / HEAD TOO WIDE);
  P3 feature 1485/1560, P5 feature 1550/1560, P8 keys 2502/2540.
- Render under atomic lock `tools/render.lock.d` (owner.txt read back,
  MemAvailable 1297MB ≥500MB, own lock released); print slimmed
  flate_to_jpeg q80 + font_dedup, web via webpdf.py + flate_to_jpeg q80.
- freeze.py baseline 8/8 core SVGs byte-identical; diff rc=0, added CJK
  = 5 (날·에·기·번·전, Dutch P7 notes quoting Korean particles), Han
  ideographs 0, U+FFFD 0.
- p8.py extract 150/150; compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138, 139].
- occlusion_audit.py 0 flags (NEW vs core 0); boxtitle_check.py 77
  titles, 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep.py 53 boxes,
  0 SPILL / 390 OBSERVE; style_check.py rc=0 (8 pages, P8 min 9.98pt,
  badges 138, no mismatches); pdf_edge_scan.py 0 TOUCH, 0 NEAR.
- check_core.py / check_gloss.py: gloss fails 0, P7 phrases verbatim,
  orphan issues 0.
- pdftotext print = web byte-identical, 52,583 B each (>0).
- pdffonts print+web: Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — no SC face.
- 8 cards viewed in full: all 7 fixes on page (P3 gloss, P5 gloss,
  P7 disclosure, P8 notes 31/66/71/72/76/80/89), no overflow/overlap/
  tofu, Korean KR glyphs throughout.

## New four SHA

- text.md 41,047 B
  `9d0f0c2f3034763f7a242b73dd3df50b2d59ce5c9fdc8b4ed543f22863cbf606`
- print PDF 653,379 B
  `9ab6ecf557ede4f1fd7f9654f10cc446457e4613323fe3d74fd336c7bd15e1e7`
- web PDF 1,228,356 B
  `ba861201952f9d150029689b32ffaca86d0e48a2df2dd8b626915a1e1639e683`
- ABSTRACT.txt 664 B
  `a184600054bbf0cd0460b547c72ddd2c5e1df66ddead586f0223b232ce571c26`

WEEKLY-KIT.md updated with the new four SHA. Not FINAL; a fresh full
independent proofreading round is still required.
