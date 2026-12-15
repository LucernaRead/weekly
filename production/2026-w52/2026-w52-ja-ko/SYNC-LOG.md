# SYNC-LOG — 2026-w52-ja-ko

- Core: `core-ja` (VOL.9, frozen Japanese, TO-FILL 5). Core four SHA
  verified against core KIT at takeover start; core untouched.
- Predecessor builder: copied core, Korean explanation layer via
  map.json + apply_map.py (two-phase count-verified), JP+KR dual font
  layer, SVG + gates + text.md + ABSTRACT done; killed by restart
  drain mid-render holding the render lock (p1 card only).
- Takeover builder (2026-12-14): verified existing progress as
  trustworthy; fixed Q97 note (Chinese residue → 연하장 1장에 85엔）
  and Q88 note （票 → 표）; rebuilt (TOTAL 150, zero warnings);
  re-ran freeze diff / p8 compare / occlusion / boxtitle / spill /
  ja-core-checks — all pass (details in WEEKLY-KIT.md); inherited the
  dead predecessor's same-edition render lock in place (pid verified
  dead, owner.txt rewritten, avail 1,338 MB), rendered 8 cards +
  print/web PDFs, released own lock; print jpeg-passthrough +
  font-dedup, web flate q80 (diff ≤0.0005, q85 not needed);
  pdftotext print = web byte-identical; 8 cards viewed.
- Deliverables + SHA in WEEKLY-KIT.md. Self-proofread round 1 in
  proofread-round1.md. Not FINAL; independent proofread required.
  No insert/commit/push by builder.
