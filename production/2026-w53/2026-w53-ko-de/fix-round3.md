# Fix round 3 — 2026-w53-ko-de (VOL.10), 2026-12-21

Fix for the single problem in `proofread-round2-independent.md`
(NOT FINAL), per coordinator ruling. No git, no publication, no
index.json change, no other edition/core touched.

## Pre-check

Four SHA recomputed before any change; all matched the dispatch
exactly (text 40,561 B `4dbf3d3c…`, print 658,584 B `7bcc95ff…`,
web 1,233,583 B `e07184a6…`, ABSTRACT 551 B `27808ff4…`).

## Change (1 gloss line, P5, German explanation layer only)

- `content56.py` line 26: 입춘 gloss `Frühling` → `Frühlingsbeginn`
  (consistent with the Q73 answer note `73. 4 — Frühlingsbeginn,
  4. Feb.`). Applied via count-asserted Python replace scripts in
  scratch (`fix_round3.py`, `fix_round3b.py`).
- Making room: with the longer word in the original entry order the
  gloss wraps to 3 lines and the P5 feature flow cascades
  (1550 → 1703, bottom 1560; the 청년 숫자 box is pushed to the next
  column). The four gloss entries were therefore reordered within
  the same gloss so it packs back to 2 lines, with every entry's
  wording unchanged (no other gloss shortened or degraded):
  `제시하다 zeigen · 띠 Tierzeichen · 입춘 Frühlingsbeginn · 전망 Ausblick.`
  P5-feature flow end restored to 1550/1560; all page flows identical
  to the previous build.
- Nothing else changed: Korean core, stems, keys untouched
  (Q137–139 German keys and Q140 DE→KO stem as ruled);
  `assets/flu.jpg` still copied, not printed; P7's 5 quoted Korean
  chars unchanged. Proof: pdftotext diff old vs new print PDF is
  exactly the two gloss lines, nothing else.

## Rebuild

Whole issue rebuilt and re-rendered: `run.py` (TOTAL 150, zero
warnings) → `dump_reg.py` → text export (562 items, pages 1–8) →
render under render lock (own lock `ko-de-w53-112155`,
MemAvailable 1227 MB, released after) → `webpdf.py` →
flate_to_jpeg q80 (print + web) + font_dedup (print).

## New four SHA

- text `2026-w53-ko-de.text.md`: 40,568 B,
  sha256 `65c9d44e2d0eab1f6f13b2bb1b497812b5592eb8bae27263d1023116441f1ae7`
- print `Lucerna-VOL10.pdf`: 658,593 B,
  sha256 `0bbff7ffb74d562056334e1382b2fa89c9e3a2684e6983c44196b89ec2c2c608`
- web `Lucerna-VOL10-web.pdf`: 1,233,593 B,
  sha256 `1f09ac7f5c75891b833d1f2de3220e0f25405efdacfa8fe501bc42b89dd24480`
- `ABSTRACT.txt`: 551 B (unchanged),
  sha256 `27808ff452cf6eb3f81a5cab199380f68e2f2abf4e10a7173a53458d51f2ed84`

## Gates re-run (all green, values as before unless noted)

- `run.py`: rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE;
  P5-feature 1550/1560.
- `freeze.py baseline`: 8/8 byte-identical, core SVGs unchanged.
  `freeze.py diff`: added CJK = 5, all on P7 (날/에/기/번/전);
  added Latin strings 473.
- `p8.py extract`: noted set 150/150. `compare`: CLEAN,
  missing=[], extra=0, keydiff=[137, 138, 139].
- `occlusion_audit.py`: selftest fired, 0 flags, NEW vs core 0.
- `boxtitle_check.py`: 77 titles, 1005 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 53 boxes, 0 SPILL (387 OBSERVE).
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  `check_gloss.py`: gloss fails 0.
- pdftotext print = web byte-identical, 51,546 B; raw vs slimmed
  text byte-identical (print and web). Raster mean-abs diff raw vs
  slimmed at 100 dpi: print max 0.000081, web max 0.000289 (≤0.0005).
- Both PDFs 8 pages, 1462.5×2025 pt. pdffonts (print + web):
  Newsreader, Noto Serif/Sans CJK KR, UnifrakturMaguntia only —
  no SC face.
- All 8 cards viewed: no overflow, overlap, truncation or footer
  intrusion; P5 gloss sits in its box on 2 lines
  (`Anm. — 제시하다 zeigen · 띠 Tierzeichen · / 입춘 Frühlingsbeginn · 전망 Ausblick.`).
- Leakage scan on text.md: 0 hits (译注/VOL.9/2026-w52/ko-zh-cn/
  TODO/FIXME/SOP/proofread/occlusion/core-ko); Han ideographs 0;
  U+FFFD 0; TO-FILL exactly 14; badge + `Seite n von 8` on all
  8 pages (pdftotext).

Self-proofread: `proofread-round3-self.md` (not a FINAL
certification; a fresh independent round follows).
