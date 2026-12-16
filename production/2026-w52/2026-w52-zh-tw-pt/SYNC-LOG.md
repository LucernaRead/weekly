# SYNC-LOG — W52 zh-tw-pt

- Core: `core-zh-tw` FINAL round4, four SHA re-verified before build
  (text be28c8dc… 49,446 B; print 392ed9bb… 1,137,577 B;
  web cbd34458… 905,689 B; ABSTRACT b866c129… 465 B). Unchanged.
- Method: copied core; map.json 252 [old,new,count] pairs, 340
  replacements, two-phase count-verified apply (longest-first);
  then fix rounds for layout (P3 gloss shortening, P7 B1/B2 heads)
  and semantic sweeps (see proofread-round1.md). Changed source
  lines per file identical in count to the zh-tw-es fan-out
  (67/79/80/44/60/2); svglib/render/run/checks untouched.
- Traditional Chinese target text, 150 exercises, keys, numbers,
  dates and 19 TO-FILL markers byte-identical to core; only the
  explanation layer rewritten natively in European Portuguese
  (bilhetes, comboios, telemóvel, prendas). No other edition's
  translation copied.
- ABSTRACT rewritten in Portuguese; Hong Kong holidays stated as
  Christmas (25 Dec) + first Sunday after Christmas (27 Dec).
- export_zhtw_textmd.py page headings localised to Portuguese.
- No insert/commit/push; weekly-direct untouched.
