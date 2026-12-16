# SYNC-LOG — 2026-w52-zh-cn-pt

- Core: production/2026-w52/core-zh-cn (FINAL round 4, four SHAs in WEEKLY-KIT.md).
- Edition dir was absent at start; created fresh by copying the core
  (excluding .git/__pycache__/cards/svg/PDFs/text.md/proofreads/KIT/ABSTRACT).
- Translation: map.json 290 entries / 436 replacements + 2 special edits
  (footer page line, text.md title line), applied by apply_map.py with
  per-entry count verification before writing; then 3 head shortenings
  (A/B/D exercise heads, W51 pt precedent), 4 P7 column shortenings and
  2 P1 shortenings (boxtitle/spill fixes). Scratch:
  hidden_files/w52/scratch-fanout-zh-cn-pt/ (trans1.py, apply_map.py,
  map.json, gate logs, render intermediates).
- No insert / commit / push; weekly-direct untouched.
- Takeover 2026-12-15: verified predecessor state (SVG == rendered
  cards byte-identical), fixed 2 Portuguese phrasings in content7.py,
  reran run.py/dump_reg/gates, rendered cards + print/web PDFs under
  render lock (finish_takeover2.py in scratch), wrote WEEKLY-KIT.md
  with measured gates and four SHAs. No insert/commit/push.
- Fix3 2026-12-15: independent round 1 NOT FINAL 1 item (P7 clinic
  note dropped month qualifier) fixed in content7.py (`desde 24 de
  dezembro`; predecessor had already edited source+text.md, PDFs were
  still pre-fix), same-class sweep clean, full gates rerun, clean
  re-render under render lock, KIT measurements updated. No
  insert/commit/push; not self-certified FINAL.
