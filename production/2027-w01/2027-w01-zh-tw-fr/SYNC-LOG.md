# SYNC-LOG — 2027-w01-zh-tw-fr

- 2026-12-28: fan-out from core-zh-tw FINAL (text 233cceba…);
  core four SHA recomputed and matched dispatch before work.
- Copied core to edition dir (core KIT/FIX-LOG/proofreads/old text
  to scratch core-copies/); explanation layer written natively in
  French via scratch map.json (251 entries) + apply_map.py two-phase;
  Traditional Chinese core untouched, zh-cn not consulted.
- Fixes during build: P4/P6 French glosses shortened after FLOW
  OVERFLOW, re-ran to TOTAL 150 zero warnings.
- Gates green (see WEEKLY-KIT.md); TO-FILL 31 preserved verbatim.
- Builder self-proofread round 1 done; independent proofread
  pending. No insert/commit/push/index change.
- 2026-12-28 core-sentence sync fix (nl round2 problem 1): P6
  「比連假前後各多一天多」→「比連假前多兩天、後多一天，共多三天」,
  scratch rebuild, all gates green, P6 card checked; new text
  64527b9a… (see FIX-LOG.md). Not FINAL; re-proofread pending.
