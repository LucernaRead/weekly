# SYNC-LOG — 2026-w52-ru-ko

- 2026-12-15: takeover build. First builder (restart-drain killed) had
  finished translation (map.json 347 entries / 533 replacements,
  two-phase count-verified apply), TOTAL 150 build, text.md, ABSTRACT
  and gates (occlusion 0, p8 CLEAN keydiff=[], boxtitle 0 DEFECT,
  spill 0 SPILL, freeze baseline 8/8 + diff) but no render/PDF/KIT.
  Progress audited against core-ru FINAL (proofread-round4-independent,
  zero issues; core four SHA re-verified, match core KIT) and judged
  credible; continued, not redone.
- Korean layer full re-read (map + text.md): 연휴 = 신년 연휴 at all
  3 occurrences, 해요체 consistent, no added facts, golden glosses keep
  qualifiers, seams clean, NOTE_RIGHT on grey right-edge notes.
  Four fixes: 그리고로비치 transliteration, 새해 상, 곧 새해예요,
  P2 reader-call qualifier (7면 독자 편지) restored. Map synced.
- Rebuilt + all gates re-run green (run TOTAL 150 zero warnings,
  check_core clean, occlusion 0, boxtitle 0 DEFECT / 1 marginal,
  spill 0 SPILL, p8 150/150 compare CLEAN keydiff=[], freeze
  baseline 8/8, diff adjudicated Korean layer).
- Rendered under shared render lock (own lock only; memory gate
  available ≥ 500 MB waited inside lock, claimed 529,304 kB).
  Print flate q80 + font_dedup → 886,036 B (< 1 MB), text identical.
  Web flate q80 diff max 0.000533 > 0.0005 → redone q85 → 936,558 B,
  diff max 0.000190. pdftotext print = web byte-identical (66,050 B).
  8 cards viewed clean. TO-FILL ×19 verbatim, none filled.
- Not published: no insert/commit/push; index.json untouched.
  Ready for independent proofread.
- 2026-12-15 fix takeover: independent round 1 NOT FINAL (6 edition
  findings + 2 KIT). Predecessor fixer had already applied findings
  1–6 in sources + text.md before being killed; verified credible,
  kept. Same-class sweep added: 링크 → 스케이트장 ×5, 밝은색/노란색,
  ABSTRACT 대표 트리, P8 band Russian restored; KIT каникулы count
  corrected to 4 + ABSTRACT. Clean rebuild TOTAL 150 zero warnings;
  gates: check_core clean, occlusion 0, boxtitle 0 DEFECT/1 marginal,
  spill 0 SPILL, p8 150/150 compare CLEAN keydiff=[], freeze diff
  added CJK 3,005 / Latin 75. Render under shared lock (claimed after
  3,415 s queue, MemAvailable 1,373,848 kB, own lock released):
  print flate q80 + font_dedup → 890,764 B; web q80 diff max
  0.000533 > 0.0005 → q85 → 940,099 B, diff max 0.000190.
  pdftotext print = web byte-identical 66,170 B, TO-FILL ×19.
  Changed cards p2/p5/p6/p8 viewed clean. New four SHA in KIT.
  Not published: no insert/commit/push; index.json untouched.
  NOT FINAL — ready for fresh independent proofread.
