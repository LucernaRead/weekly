# SYNC-LOG — W52 zh-cn-nl (VOL.9)

- First builder: copied core-zh-cn, translated explanation layer EN→NL
  via map.json (290 entries, scratch-fanout-zh-cn-nl), built 8 SVGs
  (TOTAL 150), ran gates (freeze baseline 8/8, p8 CLEAN, occlusion 0,
  boxtitle 0 DEFECT, spill 0 after fix), exported text.md + Dutch
  ABSTRACT.txt. Killed by restart drain before rendering; no
  cards/PDFs/KIT produced.
- 2026-12-15 takeover builder: re-verified core four SHA; audited
  existing edition state (kept, no content changes); full Dutch-layer
  self-proofread (map entries + text.md; je/jij consistent, no u/uw,
  no English residue; keys Q2=16 Q4=328 Q7=C Q9=B Q113=A Q116=A
  Q121=A Q122=B; TO-FILL-1…9 each once); re-ran gates on final SVG:
  p8 CLEAN keydiff=[], occlusion 0, boxtitle 0/0/0, spill 0,
  freeze added CJK 98 = furniture pairing string only, adjudicated.
  Render lock: claimed 10:12 UTC but MemAvailable 482 MB <500 gate,
  released; claimed again 11:40 UTC, MemAvailable 936 MB, rendered
  cards + print/web PDFs, flate_to_jpeg q80 + font_dedup both.
  11:52 UTC lock ownership changed to another agent during final web
  font_dedup; stopped driver parent so its cleanup could not delete
  the other owner's lock, child completed web PDF. pdftotext
  print=web 45,260 B byte-identical; web-vs-print render diff mean
  0.000426 ≤0.0005 (q80 kept); 8 cards visually checked incl.
  CJK↔Latin seams. Wrote WEEKLY-KIT.md + proofread-round1.md.
- Final four SHA recorded in WEEKLY-KIT.md. No insert/commit/push
  performed by builders.
