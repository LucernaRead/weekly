# PROOFREAD ROUND 4 — 2026-w50-ja-zh-tw (VOL.7, Dec 7–13)

**Round:** 4 (post-M1-fix re-proof; round 3 NOT FINAL, 2026-12-06).
**Proofreader:** independent of the M1 fix+sync agent.
**Date:** 2026-12-07, ~03:20–03:35 EST (08:20–08:35 UTC).
**Scope:** the M1-fixed product (M1 log `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`, rendered 23:31 UTC Dec 6).
**Verdict: FINAL — 0 issues.**

## 0. Baseline SHAs — re-measured, MATCH (start and end of round)

| Product | Size | SHA-256 |
|---|---|---|
| print `Lucerna-VOL7-JA-ZH-TW.pdf` | 19,608,652 B | `5d421802016e21debd020eb1f9929588189f49776832f7917749d45c37e0de73` |
| web `Lucerna-VOL7-JA-ZH-TW-web.pdf` | 2,682,225 B | `03ed107e56dfd1174cb34b2cda6eb9153070bafa5d8077373f66e62902d3ad5a` |
| text `2026-w50-ja-zh-tw.text.md` | 52,151 B, 4675 lines | `42ebfbc4a5668d893f337f14bdfb54c1d96437c9a052aa487bf6738e95e2ba39` |

Core-ja also re-measured: print `c74bb155…`, web `6f80eda6…`, text `a3bc85ac…` — all match. No source edits, no commits, no lint runs by this round. Work dir: `hidden_files/w50/scratch-ja-zh-tw-round4-dec06/` (gates script, log, gate JSONs, `pdftotext` extracts).

## 1. M1 fix verified — all 14 sites past tense in every layer

Confirmed past tense in source, SVG, text.md, print PDF-raw and web PDF-raw: content12.py:27 (cover banner `東京會舘で発表されました`), :40 P1 para 1 (`発表されました` ×3), :42 P1 para 3, :127 P1 mini-feature, :54 ex. 1 stem (key 1), :58 ex. 3 stem (key 7), :151 ex. 7 (key A, `発表されましたか`); content56.py:17 P5 M-1 para 1 (`開かれました` / `ありました`); content7.py:33 P7 B1 para 1 (`両方が発表されました`), :116 金句 quote + Traditional gloss (`流行語大獎在12月1日星期二發表`); content12.py:76 trend box (`31組が挑んだ`). Keys unchanged.

Counts (joined text, all layers agree): `発表されました` 13 — 9 P1 + 1 P3 紅白出演者 (11月13日, pre-existing) + 2 P7 + 1 P8 E-section (pre-existing); `挑んだ` ×1, `挑む` ×0. (The M1 log's "×10" was a `grep -c` line count missing 3 line-split occurrences; joined-text 13 is correct.) No stale `発表されます` / `挑む` / `開かれます` for any Dec 1–3 event remains anywhere.

**Keepers still future tense — confirmed, not flagged:** content12.py:64 (今年の漢字 ex., Dec 14), :173 (slot-6 bonus, Dec 10), content7.py:123 (今年の漢字 quote, Dec 14). Joined-text `発表されます` ×6 are exactly these keeper sentences (article + exercise + quote repetitions): Dec 10 slot-6 ×2, Dec 14 kanji ×4.

## 2. Tense-consistency pass — all filled prose swept, 0 further defects

Every future-tense verb in content12/34/56/7/8 was checked against its event date. All remaining futures are genuinely upcoming: Dec 9 FNS第2夜, Dec 10 bonus and GPファイナル, Dec 13–14 kanji, Dec 20 敗者復活戦/決勝, Dec 31 紅白, Dec 23/24–27 next-issue preview, 2027 J1 dates. Tenseless date labels (P1 headline `12月1日に発表！`, `M-1準決勝は12月3日`) are headline style, not tense claims. The round-3 contradictions (past-tense results under future-tense leads on P1/P5) are gone.

## 3. Exercises — all 150 re-derived, 0 key drift

- `p8.py extract`: **150/150**; `compare` vs core: **CLEAN**, keydiff **[137, 138, 139, 140]** only (E-section Traditional translation answers, expected); self-compare CLEAN.
- Answer keys **identical round 3 → round 4** (0 diffs across all 150).
- `ex_audit.py`: TOTAL 150 (A2 48 / B1 75 / B2 27), zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. Spot checks: ex. 1 key `1`, ex. 3 key `7`, ex. 7 key `A`, ex. 51 key `A` (2位 ✓), ex. 126 key `C` (31組 ✓).
- Prior fixes survived: D1 `シリーズポイント＝2場比賽的合計積分 a` (Traditional; `verify_c.py`'s only problem, the known tolerated deviation); FIX1 `2戦の合計点`; FIX4 Q51 stem; Q139 Traditional sentence; P7 B1 bridge gloss still gone (0 hits).

## 4. Gates re-run (`run-gates-r4.sh`, lock-free) — ALL GREEN

ex_audit TOTAL 150; freeze baseline 8/8; freeze diff vs core CJK 870 / Latin 0 (sync-baseline composition, unchanged); p8 150/150 CLEAN keydiff [137–140], self CLEAN; occlusion 0 flags; checks BARE 2, KINSOKU 0, sweep 0, wrap-check R4 0; lines 1170; pdf-check print=web per page, P8 min 9.975 pt; boxtitle 35/489, 0 DEFECT; spill 36 boxes / 123 OBSERVE, 0 SPILL; verify_c problems=1 (D1 only, tolerated, not re-litigated); pdftotext 3-mode print=web byte-identical (49,190 / 87,215 / 48,216 B); verify-fill problems=0.

## 5. Visual — changed cards目检 (P1/P5/P7/P8)

- **P1:** clean. Banner + para 1 + mini-feature past tense; trend box `31組が挑んだ`; ex. 1/3 past-tense stems, ex. 6 keeper future (Dec 14); ex. 7 `発表されましたか`; no overflow.
- **P5:** clean. Para 1 `開かれました…ありました` above the past-tense results para; TO-FILL bridge intact; Q65–82 present; no overflow.
- **P7:** clean. B1 para `両方が発表されました`; 金句 quote past tense with correct Traditional gloss; kanji keeper quote still future (Dec 14); no overflow.
- **P8:** clean. All answers 1–150 present; D1 answer 143 in Traditional; Q139 Traditional sentence; model essay 175字; photo in place; no overflow.

## 6. Open TO-FILL — exactly 2, not defects

`TO-FILL` ×2 in source / SVG / text.md / print / web (`___` count 76, identical in core and this edition): (1) content12.py:174 — slot 6, 国家公務員冬のボーナス平均額 (Dec 10); (2) content56.py:20 — M-1 敗者復活の1組 (Dec 20). Neither filled nor flagged.

## 7. Disposition

- **FINAL — 0 issues.** Round 3's single issue (stale future tense, 10 locations + quote + trend-box observation) is fixed in every layer, keepers intact, no new defect found.
- Ready for the next pipeline step by the owning agent (insert/commit/push — not done by this round).
