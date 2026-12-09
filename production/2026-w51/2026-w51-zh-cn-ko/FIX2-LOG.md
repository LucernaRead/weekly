# FIX2-LOG.md — 2026-w51-zh-cn-ko (build 3)

Round-2 independent proofread (`proofread-round2.md`, 2026-12-08) returned
**NOT FINAL — 2 issues**. One was fixable in-map; the other is
coordinator-adjudicated non-blocking (see below). Build 3 rebuilds the
edition from the fixed map and re-runs every gate. No core-layer text was
touched; no other edition-layer string was changed.

## Defect fixed (round-2 issue 1)

- **Defect**: Korean particle error — `词元가` → `词元이`, P7 A2 column
  (“이번 주 단어” paragraph).
- **Reason**: 词元 ends in 받침 ㄴ (원), so the subject particle must be
  이, not 가. The same sentence already correctly uses `Token이`.
- **Fix location**: `content7.py:17`, one character
  (`词元가 정상을 차지했다` → `词元이 정상을 차지했다`).
- **Applied by**: the predecessor fix agent, 2026-12-08 ~20:12 UTC
  (`scratch-fanout-zh-cn-ko-dec08/fix2_apply.py`, count-verified
  two-phase apply; entry also appended to `map.json`). This resume agent
  verified the fix in place before rebuilding and did NOT re-apply it:
  `content7.py:17` reads `词元이`; a repo-wide scan finds `词元가` only
  inside `proofread-round2.md` itself (the defect description), never in
  any source, SVG, text.md, or PDF.

## Adjudicated, NOT fixed (round-2 issue 2)

- **Q112 key `中式DNA觉醒` not derivable from the issue** (core-inherited;
  the P7 articles name only 9 of the 10 buzzwords). Per the standing
  adjudication in `brief-resume-drain-dec08.md` (§ Standing adjudication)
  and the coordinator's `coordinator-adjudication-round2.md`, Q39 / Q111 /
  Q112 are NON-BLOCKING observations, not defects: identical questions in
  every zh-cn edition, core-zh-cn passed 3 rounds FINAL with these facts
  explicitly verified, and the answers ARE in the printed issue in the P8
  answer notes. Not re-litigated, not touched; fixing it needs a core-side
  change, which this edition cannot make (core layer must stay
  byte-identical).

## Rebuild (build 3)

Predecessor state on resume: `run.py` had already re-run at ~20:18 UTC
(`run-build3.log`: REGISTRY TOTAL 150; by page 10/18/18/18/18/18/12/38;
levels A2 60 / B1 64 / B2 26; types 完成句子 69 / 单选 49 / 词汇配对 20 /
完形单选 11 / 写作 1). The 8 SVGs were regenerated; only `p7-ciyu.svg`
differs from build 2 (`c222390e…` → `907af42a…`, all other pages
byte-identical to the KIT build-2 hashes). The predecessor's render chain
was killed by the 2026-12-08 ~22:03 UTC runtime drain while waiting for
the render lock (455 s in queue); text.md + cards + both PDFs were still
build 2 (stale).

This agent (resume, `scratch-fix-zh-cn-ko-r2-dec08/`):

- Rebuilt with the render-lock waiter protocol (5 s poll, atomic claim,
  `owner.txt`, guarded release only if this script claimed it; memory
  gate ≥ 500 MB). Round-1 wait: 40 min timeout (never won the lock
  against ~17–18 waiting drivers; log preserved as
  `render-build3-wait-round1.log`). Round 2: lock claimed
  2026-12-08T22:57:17Z, released 2026-12-08T23:00:05Z.
- Chain: `render.py` rc=0 (8 cards + print PDF) → `webpdf.py` rc=0 →
  `export_textmd.py` rc=0. Log: `render-build3.log`.
- New files (names kept as before; the publish agent handles renaming):
  `Lucerna-VOL8-zh-cn-ko.pdf` 26,436,519 B,
  `Lucerna-VOL8-zh-cn-ko-web.pdf` 3,137,166 B,
  `2026-w51-zh-cn-ko.text.md` 50,661 B (same byte count as build 2: 가→이
  is 3 bytes → 3 bytes in UTF-8).

## Gates re-run on build 3 (all by this agent)

All SVG-level gates ran on the build-3 SVGs (the exact sources of the new
PDFs); PDF-level gates ran on the new PDFs.

- **freeze diff** (`tools/freeze.py diff`, no `--strict-cjk`): rc=0.
  Added CJK 3,464, all Hangul (0 non-Hangul). Added Latin strings 171 —
  byte-identical set to the one round 2 inspected and cleared (fragments,
  pinyin re-segmentation, acronyms, brand, level tags, `p. N` refs, P8
  key prefixes, `TO-FILL:`, `VOL.9`, `Token`, `China Haul`). The ONLY
  difference vs the round-2 freeze JSON is the fix itself: `이` 103→104,
  `가` 46→45. PASS.
- **p8 compare** (`tools/p8.py compare`, core vs edition P8 SVG):
  CLEAN. Core 150 noted, edition 150 noted, missing=[], extra_count=0,
  keydiff=[]. PASS.
- **occlusion audit** (`tools/occlusion_audit.py`): selftest OK (all 6
  planted classes fired, clean controls silent); **0 flags**. PASS.
- **boxtitle check** (`tools/boxtitle_check.py`): 56 titles, 876 body
  lines, 0 DEFECT, 0 OBSERVE, 0 marginal. PASS.
- **spill sweep** (`tools/spill_sweep.py`): 36 boxes, 157 candidates,
  0 SPILL, 157 OBSERVE (same counts as round 2; observes adjudicated
  non-spill). PASS.
- **key-in-article** (fill-in keys from the build-3 registry vs article
  prose only — exercise stems and the P8 Answers section excluded;
  numeric keys token-aware, not skipped): **68/69**. The single missing
  key is Q112 `中式DNA觉醒` — the adjudicated non-blocking item above.
  Q39 key `21` IS found in the prose. PASS per adjudication.
- **abstract**: `ABSTRACT.txt` unchanged (sha
  `ea67f0fe78c0118eb8e0c18779e6ac41aafcfde72dae3c86f98a2623c12d5460`),
  Korean, 1 line, no ASCII double quotes. PASS.
- **registry**: build-3 `registry.json` TOTAL 150, matching
  `run-build3.log` exactly (pages, levels, types, MCQ keys A 23 / B 23 /
  C 14). PASS.
- **text layer** (new PDFs): `pdftotext -layout` print vs web
  byte-identical (84,808 B); raw extraction byte-identical (46,199 B).
  8 pages, 1462.5×2025 pt, both PDFs. PASS.
- **P8 baseline** (new print PDF, span origins, footer excluded): max
  content baseline **1892.8 pt = 2523.7 px**, 36.3 px above the 2560 px
  bottom; min font 9.98 pt (P8 9.975 pt) — identical to build 2. PASS.
- **Fix verified in the new artifacts**: new `p7-ciyu.svg` run sequence
  reconstructs `…나왔고, 词元이 정상을 차지했다 — Token이 1위다.`; new
  `.text.md` contains `词元이` 1×, `词元가` 0×; new print/web PDF text
  layers contain `元이 정상을 차지했다 — Token이 1위다.` and no `词元가`;
  the re-rendered P7 card was visually inspected (crop
  `p7-a2-crop.png` in scratch) — the sentence renders cleanly, no
  overflow or overlap.

## New defects found during the re-gate

None. No gate found any new defect; nothing else was changed in-map.

## Build-3 SHAs (final)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `88686a6b6fd812828e4c40685e266289f8a29b9b1626a5faff236cd1feb4a128` |
| `Lucerna-VOL8-zh-cn-ko.pdf` (print) | 26,436,519 | `7ded0df305d89c2a73f2e055a0f781bd2872374172613f11da03cf38bd42b98a` |
| `Lucerna-VOL8-zh-cn-ko-web.pdf` (web) | 3,137,166 | `13ce6ac79194377d1fd771f881347be2cb8027e1ab4c21ee91d4a50ef3492cbc` |
| `WEEKLY-KIT.md` | 10,537 | `2fee440e0963c19ee50398836a6d13306d85a286190cfbb72df8932252000ad6` |

`WEEKLY-KIT.md` is unchanged from build 2 (this log, not the KIT, is the
build-3 record). The edition still needs an independent proofread round
(round 3) for FINAL — this log is the fix agent's record, not a verdict.
