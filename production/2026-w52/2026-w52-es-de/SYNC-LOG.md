# SYNC-LOG — W52 es-de (VOL.9)

- Core: production/2026-w52/core-es, FINAL (proofread-round3-independent,
  zero findings). Core four SHA re-verified before building:
  text 57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f (53,052 B);
  print b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57 (2,429,198 B);
  web be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86 (711,879 B);
  ABSTRACT 4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988 (244 B).
- Method: copied core to the edition dir; translated only the explanation
  layer into German via scratch map.json (284 entries, 499 occurrences,
  count-verified two-phase apply). Spanish core text, stems, keys, facts
  untouched; registry keydiff vs core = [137, 138, 150] (reader-language
  keys only).
- TO-FILL: 10 markers carried over verbatim (P1x1, P2x2, P3x1, P4x4, P6x2).
  29-N proclamation wording kept as in core: not completed at 14 Dec close,
  no party seats printed as official results.
- Fixes during build (German furniture only): four box titles shortened
  (Inhalt / Läufe / Zahlen / Fehler) after occlusion+boxtitle flags;
  P8 band title shortened to Übungen + Antworten. No core change.
- Not published: no insert, no commit, no push, index.json untouched.
- Correction (fix/takeover round, see FIX-LOG.md): p8.py compare
  keydiff is [137, 138], not [137, 138, 150] (150 note differs only
  in wording, key identical). Answer 103 now "wir werden schreiben";
  answers 65/128 and the P5 chart now "erwägen Gebrauchtes"
  (se plantea modality kept). Edition KIT and proofread-round1.md
  added; re-rendered, all gates green. New four SHA in FIX-LOG.md.
