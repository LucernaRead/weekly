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

## 2026-12-28 zh-tw-nl fix (independent proofread round 2, NOT FINAL)

Source: `proofread-round2.md` — 2 findings, both fixed. TO-FILL 31
preserved; zh-cn not consulted. No publication, no git.

1. P6 core sentence (`content56.py:130`): 「比連假前後各多一天多」
   → 「比連假前多兩天、後多一天，共多三天」 (verbatim with the
   core fix; only this sentence changed).
2. Dutch compound missing linking -s-: `Nieuwjaarinkopen` (P2
   gloss, `content12.py:130`) and `nieuwjaarinkopen` (ABSTRACT)
   → `Nieuwjaarsinkopen` / `nieuwjaarsinkopen`. Full compound
   scan (nieuwjaar*/eindejaars*/kaartjes*/kaartverkoop/
   studentenkaart/verkoopdag/feestdag etc.): no other defect.

Rebuild: scratch copy only (`tools/run_build.py --steps run`,
TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE; only p2/p6 SVGs
changed); render under `tools/render.lock.d` (atomic mkdir +
owner.txt, available 2109 MB, own lock released): render.py →
webpdf.py → flate_to_jpeg q80 → font_dedup (web);
jpeg_passthrough → font_dedup (print); text.md export.

Gates re-run: checks.py PASS (quotes 2×, SIMP_ONLY_HITS []);
freeze diff --strict-cjk added CJK 0; p8 compare --total 150
CLEAN missing=[] extra=0 keydiff=[] (150/150); occlusion_audit
selftest OK, 0 flags, NEW vs core 0; boxtitle_check 46 titles /
576 body lines, 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 46
boxes, 0 SPILL (164 OBSERVE, core class); pdftotext -layout
print vs web byte-identical, 105,496 B; both PDFs 8 pages
1462.5×2025 pts; pdffonts print Noto Serif/Sans CJK TC +
Newsreader, web Lucerna*TC + LucernaNewsreader, no SC/JP/KR
face; 8 cards viewed, no overflow/overlap/footer intrusion.

## SHA-256 / bytes after fix (zh-tw-nl)

- 2027-w01-zh-tw-nl.text.md — b64665594678a6b407bea28daa68904009e78c252bcda6432cdba33d63dde895 — 49,018 B
- Lucerna-VOL11.pdf — 2fe87f847c42d1603b125eb8374790d5157c952b556cd1fdd7a310912ac8272f — 893,252 B
- Lucerna-VOL11-web.pdf — de39fd9fbb36b789047bcbdbb14506985f2003a4d668d31aee8f9d830a8c77c5 — 900,731 B
- ABSTRACT.txt — 91f023cb637e22da0d2266f9dbfc475833a7324f0bd6a69f5f3ab399c8c09399 — 549 B
