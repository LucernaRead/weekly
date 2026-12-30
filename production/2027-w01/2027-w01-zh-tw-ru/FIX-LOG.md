# FIX-LOG — 2027-w01 zh-tw core (VOL.11)

## 2026-12-28 fix round (independent proofread round 2, NOT FINAL)

Source: `proofread-round2-independent.md` — 1 finding, fixed.
No publication, no git operations.

**P3 Dihua Street market hours** (`content34.py`, 「兩座城市辦年貨，
兩種走法」): the sentence printed 中午12點到晚上12點 for the whole
Jan 23–Feb 4 run, omitting the last-day exception. Source check
2026-12-28: the official Taipei travel page
(travel.taipei event 68526, 臺北市商業處） confirms the dates
2027-01-23–2027-02-04 but gives no hours; the hours
12:00–24:00 with the final day (Feb 4) to 22:30 are the
merchant-association/media schedule (sumomo.com.tw,
blake.com.tw, taiwanderers.com, all checked 2026-12-28; city
notice still pending). So the copy now marks the caliber instead
of stating the hours as official:

> 迪化街一段南北貨、糖果餅乾、肉乾和春聯擺滿騎樓；商圈公布
> 中午12點到晚上12點，最後一天2月4日到晚上10點半，出門前以
> 市府公告為準。

No exercise, answer, gloss or ABSTRACT change (the gloss gives
dates only; Q32/Q41 keys unchanged).

Rebuild: scratch copy only
(`hidden_files/w01/scratch-core-zh-tw/fix/buildcopy`, OUT
repointed in the content copies; `run.py` never run in the
edition dir). Only `svg/p3-culture.svg` and `cards/p3-culture.png`
changed; the other 7 SVGs/cards are byte-identical to the
proofread build. Re-render under `tools/render.lock.d` (atomic
mkdir + owner.txt, available 1552 MB at acquisition, own lock
released after): render.py → webpdf.py → flate_to_jpeg q80 →
font_dedup on both PDFs → text.md export.

Gates re-run (logs in scratch `fix/`): run TOTAL 150, zero FLOW
OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; checks.py PASS
(quotes 2× each, SIMP_ONLY_HITS [], P4 dots / P6 bars exact);
occlusion_audit selftest OK, 0 flags; boxtitle_check 46 titles,
569 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal; spill_sweep
46 boxes, 0 SPILL (155 OBSERVE, same class as before);
p8 extract noted set 150/150; pdftotext -layout print vs web
byte-identical, 102,674 B each; both PDFs 8 pages,
1462.5×2025 pts; pdffonts print Noto Serif/Sans CJK TC +
Newsreader, web LucernaNoto*TC subsets + LucernaNewsreader —
no SC/JP CJK face in either.

Fixer full self-proofread: all 8 cards viewed page by page (no
overflow, overlap or footer intrusion; the new P3 sentence wraps
cleanly), full text scanned (no VOL.10/W53 leftover, TO-FILL
markers unchanged, answers/registry unchanged at 150). Zero
remaining findings; awaiting independent re-proofread for FINAL.

## SHA-256 / bytes after fix

- 2027-w01-zh-tw-en.text.md — 233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34 — 48,133 B
- Lucerna-VOL11.pdf — 2c0f2a6501e212bd9449646367db7de01f9308d4b9460b4583a05ad3400538ad — 1,098,890 B
- Lucerna-VOL11-web.pdf — 83148c5230e79b2a5eb410687d0748073a11a0ba22e4ecdb86b1d26f71f5ed65 — 901,515 B
- ABSTRACT.txt — 983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6 — 471 B (unchanged)

## 2026-12-28 fix round 2 (zh-tw-nl independent proofread round 2, problem 1)

Source: `2027-w01-zh-tw-nl/proofread-round2.md` problem 1 — core-layer
defect, fixed in core and synced to zh-tw-en (same wording verbatim in
every zh-tw edition). No publication, no git operations.

**P6 deep-read first paragraph** (`content56.py:130`): 「高鐵疏運期間
2月2日到11日共十天，比連假前後各多一天多」 was ungrammatical and the
day split wrong: break Feb 4–10, HSR transport Feb 2–11 is 2 days
before (Feb 2–3) + 1 day after (Feb 11) = 3 more days. Now reads
「比連假前多兩天、後多一天，共多三天」. Nothing else in the core
changed; no exercise/answer/gloss/ABSTRACT change (Q84 key 3天 already
agreed).

Rebuild: scratch copy only (`hidden_files/w01/fix-p6-zhtw/core/`,
tools/run_build.py wrapper, run+render; `run.py` never run in the
edition dir). Only `svg/p6-deep.svg` and `cards/p6-deep.png` changed;
the other 7 SVGs/cards are byte-identical. Render under
`tools/render.lock.d` (atomic mkdir + owner.txt, MemAvailable
3064 MB at acquisition, own lock released after): wrapper render
(jpeg_passthrough A4 150 PPI q80 + font_dedup, so print is now
894,051 B, under the 1 MB target) → webpdf.py → flate_to_jpeg q80 →
font_dedup → text.md export.

Gates re-run (logs in scratch fix-p6-zhtw/): run TOTAL 150, zero FLOW
OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; checks.py PASS
(quotes 2× each, SIMP_ONLY_HITS [], P4/P6 chart geometry exact);
freeze.py baseline 8/8 byte-identical; occlusion_audit selftest OK,
0 flags; boxtitle_check 46 titles, 569 body lines, 0 DEFECT /
0 OBSERVE / 0 marginal; spill_sweep 46 boxes, 0 SPILL (155 OBSERVE,
same class as before); p8 extract noted set 150/150; pdftotext
-layout print vs web byte-identical, 102,689 B; both PDFs 8 pages,
1462.5×2025 pts; pdffonts print Noto Serif/Sans CJK TC + Newsreader,
web LucernaNoto*TC + LucernaNewsreader — no SC/JP/KR face. TO-FILL
31 in SVG preserved. Cards: P6 viewed in full (new sentence wraps
cleanly, no overflow/overlap/footer intrusion), P1 spot-checked;
other 6 cards byte-identical to the proofread build. Awaiting
independent re-proofread; not self-certified FINAL.

## SHA-256 / bytes after fix round 2

- 2027-w01-zh-tw-en.text.md — 4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d — 48,154 B
- Lucerna-VOL11.pdf — 3f3566f669bd0fa11e2b82ee3cfed4ab4b8035d8f7993743dab97664c3ec2289 — 894,051 B
- Lucerna-VOL11-web.pdf — fc2d6ede4c4cdfc7e57650eb0ffcf540e641a2bfae700f7eda5baa14935b7d89 — 901,529 B
- ABSTRACT.txt — 983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6 — 471 B (unchanged)
