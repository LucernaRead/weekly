# Builder self-proofread round 1 — 2027-w01-zh-cn-ru (2026-12-28)

Scope: full visible text (text.md + 8 cards), all 150 keys/notes against
stems, dates/weekdays (date -d Asia/Shanghai), furniture/badge, TO-FILL.

Findings fixed during build (before this round closed):
1. P1 gloss 5 lines pushed numbers box into next column (FLOW OVERFLOW):
   gloss shortened to 4 lines; numbers-box date prefixes shortened.
2. HEAD TOO WIDE x7 (exercise section heads): Russian heads shortened.
3. Footer extra U+3000 x2/page failed freeze --strict-cjk: separators
   changed; added CJK = 0.
4. One English note missed by the de-derived inventory
   ("3 percentage points.", P8 Q130): translated; residual-English grep
   clean apart from proper names (Lucerna/CBA/Tmall/JD/Genshin/CCTV/CC0).

Round result: zero remaining findings. Core Chinese layer unchanged
(freeze diff added CJK = 0; p8 CLEAN keydiff []); Russian layer native,
dates in Russian form, 24-hour colon times; TO-FILL 7 items / 8 markers
verbatim, no answers depend on them. Not self-certified FINAL —
independent proofread pending.
