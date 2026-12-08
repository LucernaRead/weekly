# FIX-LOG.md — 2026-w51-ja-zh-cn

## Build fixes

None. The edition was built clean from the FINAL core (round 3, 0 issues):
run-build-1 TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / OPTION TOO WIDE /
MATCH RIGHT WRAPS; all 8 SVGs byte-identical to the core at build time.

## Core-fix sync (2026-12-07, after first render)

After the first render, the core moved (caption fix 14 + watermark fix 15,
rounds 4–7). The first full gate re-run flagged exactly one freeze-diff
string (P1 caption). This edition adopted both core fixes; no edition-side
defect was found.

1. **P1 cinema photo caption (core fix 14)** — `content12.py:122`:
   「映画館の客席。」 → 「映画館の外観。」 (the photo is the Opéra cinema
   exterior facade in Reims, not auditorium seats); `assets/CREDITS.md`:
   "Cinema auditorium" → "Cinema facade (exterior)". Re-verified in the
   re-rendered print text: 外観 1×, 客席 0×; photo visually confirmed as
   an exterior facade on the P1 card.
2. **Kiyomizu photo watermark (core fix 15)** — `assets/kiyomizu-red-house.jpg`
   replaced with the cropped core asset (960×720 → 960×668; SHA matches the
   core). The burned-in "REDMI NOTE 13 PRO" + "2026.06.18 06:49" watermark
   is gone; P3 card re-checked, corners clean.
3. Rebuilt in scratch (run-build-2, TOTAL 150, 0 warnings); only p1/p3 SVGs
   changed; all 8 SVGs byte-identical to the current core. `.text.md`
   re-exported (only line 328 changed). Re-rendered, re-slimmed, all 17
   gates re-run green (freeze diff 0/0/0, p8 CLEAN, print/web text
   byte-identical).

## Render waiter note (2026-12-07)

- The first waiter (free-memory gate ≥500MB) polled 624 times without ever
  claiming the lock: the `free` column sat at 150–400MB under page-cache
  pressure while `available` held 800–2100MB, and lock-free windows never
  coincided with free ≥500MB. The gate was switched to available ≥800MB
  (the fix-en-fr driver used available ≥500 the same evening); the waiter
  then claimed the lock after 28 polls. Script: `wait-and-render.sh` (v2).
- The original waiter (proc_2096a6a634d3, 900 polls) was killed by a runtime
  restart before rendering; it was restarted cleanly. A stale lock held by
  a dead PID (fix-en-fr-p7, pid 102149, restart casualty) was removed by
  another agent; this waiter never touched another holder's lock.

## Abstract fix (round-2 issue 1, 2026-12-07 23:18 UTC)

Round-2 independent proofread returned NOT FINAL — 1 issue, isolated to
this edition: `ABSTRACT.txt` was written entirely in Japanese (near-verbatim
the core-ja abstract plus a "Lucerna日本語版VOL.8：" prefix) and news-list
framed, violating SOP §9 (abstract in the reader's native language,
practice-framed). Everything else verified clean.

Fix: rewrote `ABSTRACT.txt` as a single Simplified Chinese line,
practice-framed ("以150道A2–B2练习读日语——…"), modeled on the sibling
ja-zh-tw abstract structure, covering the same topics (VIVANT 3日58亿日本
纪录、双子座流星雨14日夜极大、今年的汉字14日发表、日银12月17–18日或加息、
M-1决赛与高中接力赛20日、红白歌会、年末奖金与年末巨奖).
SHA/size: `b23c37b34a0d564534321e027b3204c2b6c10b248d34ac1d7284e5db1d76be9a`
(428 B) → `23f2b6b7afe8e21e7d34847eb61b86398d81c541b355b36c9e807e22275155e8`
(323 B). Single line + trailing newline; no Traditional characters, no kana.
Old version backed up at
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-ja-zh-cn-abstract-dec07/ABSTRACT.txt.old`.
Verified: no other edition file embeds the old abstract (the distinctive
phrase "日本語で読む週刊新聞" appears only in `proofread-round2.md`, which
quotes it as evidence of the defect); print/web PDFs and `.text.md` SHAs
unchanged (472de928… / efdd28ce… / 17e95fec…); nothing re-rendered.

## Status

Round-2 independent proofread NOT FINAL — 1 issue (ABSTRACT.txt language),
fixed 2026-12-07 23:18 UTC (see above). Awaiting fresh independent round-3
proofread. TO-FILL items remaining: 5 (P3 kanji, P3 Kōhaku songs, P4 ekiden
winners, P5 M-1 winner, P6 BOJ result) — boxed, unfilled, per the core.
