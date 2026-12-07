# FIX-LOG — 2026-w51-de-es

## F1 (blocking) — P2 RECHNEN rule cut through `Jahr.` (found on the first build, occlusion audit + SVG inspection)

- **Symptom:** the full-width RECHNEN rule on P2 was drawn at y=1507.6, through the
  feature flow's col-0 last line `Jahr.` (baseline y=1518.1, ink to ~1525).
  Occlusion audit on the first build flagged `[LINEX] p2-leben.svg 'Jahr.'`.
- **Root cause:** the RECHNEN section's `dy` was computed from the col-3 boxes only
  (`dy = sy3 + sh + 26`); the shorter Spanish UND SIE box pulled box4 to 1493.6,
  so dy = 1519.6 and the rule at dy−12 = 1507.6. Same defect class as de-en.
- **Fix:** `content12.py:227` — `dy = max(sy3 + sh + 26, 1545)` (rule at 1533,
  ~8 clear below the `Jahr.` ink bottom). A higher floor (1566) was already known
  from de-en to overflow the P2 exercises flow, so the floor stays at the minimum
  that clears.
- **Re-verification:** rebuilt (`run.py` rc=0, TOTAL 150, zero overflows; P2-ex ends
  2270/2560, fits); `verify.py` rc=0; occlusion 0 flags (selftest OK); P2 card
  re-rendered and the fix region checked visually at 2× — the rule sits clearly
  below `Jahr.` with clean space. All other gates re-run on the fix build (see
  WEEKLY-KIT.md §6).

## R1 (incident, no product impact) — render driver killed by a runtime restart

- **Symptom:** the first render driver (pid 61952, started ~17:44Z) died at
  ~17:47:57Z with its log stopping mid-poll (attempt 37); no cards had been
  rendered yet. Other agents' drivers restarted at ~17:49Z, consistent with a
  runtime restart killing backgrounded drivers.
- **Recovery:** the driver was restarted with `setsid nohup` (pid 2896, 17:50:45Z);
  it claimed the lock when free, rendered all 8 cards + both PDFs rc=0, and
  released the lock 17:57:37Z after verifying its own marker. No foreign lock
  was touched at any point.
