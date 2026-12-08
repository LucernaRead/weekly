# FIX-LOG — 2026-w51-it-nl

Every fix made during this fan-out build (2026-12-07). All fixes are in
the Dutch explanation layer or the build wiring; no Italian article text,
key, body, caption, or model text was changed.

## Fix 1 — P8 answer notes shortened (10 notes)

**Why:** Build 1 had P8-keys FLOW OVERFLOW ×3 (flow ends 2580 vs bottom
2552). 13 wrapped keys; the Dutch notes were longer than the Italian
originals and pushed 5 keys to 2 lines.

**What:** `fix_p8_notes.py` (scratch, count-asserted; each shortened note
verified 1 line at 13.3pt in 422.5px via `wrap()`):

| Q | Before (wrapped) | After (1 line) |
|---|---|---|
| 5, 8 | `In de VS starten de twee films op vrijdag 18 december` | `In de VS starten de twee films op 18 december` |
| 9 | `De film van Özpetek komt op donderdag 17 december in de bioscoop` | `De film van Özpetek komt op donderdag 17 december` |
| 12 | `De cadeaus kosten gemiddeld 216 euro per persoon in 2026` | `De cadeaus kosten gemiddeld 216 euro per persoon` |
| 58 | `Frosinone–Inter is de mooiste wedstrijd van de dag voor de tifosi` | `Frosinone–Inter is de mooiste wedstrijd van de dag` |
| 82 | `Anna Safroncik staat bovenaan in het klassement, niet onderaan` | `Anna Safroncik staat bovenaan in het klassement` |
| 121 | `De Dunesday is in de VS op vrijdag 18 december 2026` | `De Dunesday is in de VS op vrijdag 18 december` |
| 125 | `De manovra moet vóór 30–31 december zijn goedgekeurd door het Parlement` | `De manovra moet vóór 30–31 december zijn goedgekeurd` |
| 130 | `Marco ziet donderdag 17 december de film van Özpetek` | `Marco ziet donderdag 17 december Özpetek` |
| 139 | `De staking is vrijdag 18 december, niet op de 19e` | `De staking is vrijdag 18 december, niet de 19e` |

**Result:** Build 2 — TOTAL 150, 0 overflows, P8-keys ends y=2516
(core 2531).

## Fix 2 — P7 ERRORI TIPICI head shortened

**Why:** Build 3 `boxtitle_check.py` found the P7 cream box title
`ERRORI TIPICI　TYPISCHE FOUTEN` overflowing the box by +41.8px.

**What:** Head changed to `ERRORI TIPICI　FOUTEN` (apply script REPL
updated too, so the verifier stays consistent). The box content is
unchanged; the four error/correction pairs and their Dutch glosses fit.

**Result:** Build 3 — TOTAL 150, 0 overflows; `boxtitle_check.py`
0 DEFECT; only `p7-lingua.svg` changed (cmp-verified, copied alone into
the edition svg/). Visually confirmed on the P7 card and the ERRORI zoom.

## Fix 3 — Q150 rendering condition extended (build wiring)

**Why:** The core's P8 keys flow renders the writing exercise as
`150. ✓ <note>` only when the type is "Scrittura"; the Dutch type label
is "Schrijven", so the condition never fired and Q150 would have
rendered without its ✓ marker.

**What:** Condition extended to `if e_["type"] in ("Scrittura",
"Schrijven")` (via the apply script; the verifier whitelist keeps
"Scrittura" as a legitimate frozen literal).

**Result:** Q150 renders as "150. ✓ Modeltekst in kader H (87 woorden)"
at SVG y=2500.8. Registry keydiff vs core is `[150]` only (expected —
the open-task marker).

## Not a fix — inherited D2 "→" flags

The D2 scan flags 8 different-font gaps <1pt, all "→" arrow glyphs
(CJK fallback font) abutting Newsreader ink in unchanged Italian
content. The identical scan on the core print PDF returns the same 8
entries (same pages, gaps, contexts). Inherited from the core, not
fan-out defects; no change made. The true-ink occlusion audit is clean.
