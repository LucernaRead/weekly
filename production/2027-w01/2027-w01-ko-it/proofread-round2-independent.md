FINAL — 2027-w01-ko-it independent proofread round 2, 2026-12-28: zero findings in a full round.

## Scope
Read SOP.md and brief-proofreader.md in full; KIT, round-1 self-proofread,
SYNC-LOG, ABSTRACT.txt, assets/CREDITS.md. Full close read of all visible
text (text.md 563 items + print PDF text), Italian explanation layer checked
against Korean body (every gloss headword occurs in body; explanation fully
Italian, no residual Chinese/other-language explanation), all 150 answers
recomputed item by item against stems/text/chart, all 8 cards viewed,
facts re-checked against fresh sources, weekdays via `date -d`, TO-FILL
vs KIT, mechanical gates re-run by me in scratch
(hidden_files/w01/scratch-proof-ko-it-r2; run.py only in scratch copy with
OUT redirected, never in the edition dir). No files changed except this
report; no publish, no git.

## Four SHA (recomputed, match dispatch + KIT exactly)
- text.md 40,607 B `0337893af7674c742cba17409f520825aa1ba9c213f1abcc775c7d7492650303`
- print 658,696 B `bb1c4c659a048228347bd90c9005c379ff98d623f81dfd26d85e24164ae1b0bb`
- web 1,204,604 B `cf7d1f6830d6c6678c1eeefb0ff29d7d71d4417c6bf29a594e258e7e13e39ae5`
- ABSTRACT 456 B `bb4db736c4ea1e1b4ecad2c9512f4840770debe367628c402a2cece3bea94806`
  (Italian single line, no ASCII double quotes, facts match issue.)

## Text / language
Korean core byte-identical to core-ko except sanctioned Q137–139 Italian
keys, Q140 IT→KO stem, masthead badge (coordinator-adjudicated, W53
precedent). Italian layer: spelling/accents/agreement checked throughout
(glosses, furniture, band/box glosses, E tu? prompts, clinic/pattern notes,
letter disclosures, P7 quote translations, 150 answer notes, ABSTRACT) —
no errors found. Han ideographs 0, U+FFFD 0; leakage scan 0 hits for
译注/VOL.10/2026-w53/ko-zh-cn/TODO/FIXME/SOP/proofread/occlusion/core-ko.
Pairing badge visible P1 (`TESTI IN COREANO　SPIEGAZIONI IN ITALIANO`) and
in every footer; page lines `Pagina n di 8`; contents/levels/cross-refs
(P1 contents vs P2–P8 heads and badges) consistent.

## Answers (150/150 recomputed)
Numbering continuous 1–150; by page 10/18/18/18/18/18/12/38; levels
A2 50/B1 73/B2 27; types Completare 48, Scelta multipla 52, Abbinare 16,
Cloze 13, Formare 8, Trasformare 4, Vero o falso 4, Traduci 4, Scrivi 1.
Matching 25–28 b/d/c/a, 43–46 c/d/b/a, 61–64 b/d/c/a, 141–144 b/c/d/a —
all correct against option lists. Past forms 57–60 correct. Sentence
building 79–82, 133–136 correct. Q137–139 Italian keys faithful to Korean
stems; Q140 Korean key exact. Q150 model 154 chars (no-space count,
within 150–200). Arithmetic: car-tax Jan 5%×334/365=4.58%, Mar 3.77%,
Jun 2.50%, Sep 1.25% (period basis as chart states), Jan−Mar 0.81 points;
519,740−495,950=23,790; weather 40+40+20=100; 22=11+11. All keys match
printed P8 answer set (p8 extract 150/150).

## Facts / dates (fresh check, not KIT self-report)
`TZ='Asia/Seoul' date -d`: Jan 3 Sun, 4 Mon – 10 Sun, 15 Fri, 16 Sat,
19 Tue, 20 Wed, 24 Sun, 31 Sun; Feb 1 Mon, 5 Fri, 6 Sat, 7 Sun, 9 Tue —
every printed weekday matches. Fresh web sources confirm: 41st Golden
Disc Jan 9–10 2027, Vietnam Exposition Center Hanoi outdoor stage,
20:00 KST/18:00 Hanoi, hosts Sung Si-kyung + Moon Ga-young, 22 acts
11/night (ZEROBASEONE/CORTIS day 1; IVE/HWASA/Jay Park day 2), first in
Vietnam, no Korean broadcaster announced (TO-FILL correct); Sohan
Jan 5 23:10, Daehan Jan 20, Seollal Feb 7 Sun with Feb 6–9 break and
Feb 9 substitute holiday; Hwacheon Jan 9–31 (25,000 won, 15,000 back),
Hongcheon Jan 8–24 (20,000), Pyeongchang Jan 8–Feb 9 after Jan 1 delay;
Samsung The First Look Jan 5 12:00 KST Wynn Las Vegas, LG World Premiere
Jan 6 01:00 KST physical-AI/CLOiD bipedal, CES 2027 Jan 6–9 local.
Unannounced items are carried as TO-FILL, not asserted.

## TO-FILL
11 printed markers = 10 items, exactly the KIT list (dates: 01-04 ×1,
01-05 ×1, 01-06 ×1, 01-08 ×1, 01-09 ×2, 01-10 ×5; Seollal trains twice
P2+P6). Wording unchanged from core; markers sit cleanly in flow.

## Visual (8/8 cards viewed)
No overflow, overlap, truncation, footer intrusion, or wrong image.
Captions match images and credits: P1 MODIS satellite Feb 2017 (Jeff
Schmaltz/NASA GSFC, PD), P2 DDP night (lumoplank CC0), P3 concert crowd
2015 (Hannah Rodrigo CC0), P4 Siena arena 2004 (Sundance Kid PD),
P7 1893 Montreal Victoria Rink (William Notman & Son PD), P8 Yongpyong
ski slope Mar 2013 (Kalatpadai CC0); all marked 자료 사진. P6 chart bars
match labels 4.58/3.77/2.5/1.25%.

## Mechanical gates (re-run by me)
- Scratch-copy `run.py`: rc 0, zero warnings (no FLOW OVERFLOW / HEAD TOO
  WIDE), TOTAL 150, model 154; rebuilt 8/8 SVGs byte-identical to shipped.
- `occlusion_audit.py` (selftest fired): 0 flags; NEW vs core 0.
- `boxtitle_check.py`: 97 titles, 1077 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
- `spill_sweep.py`: 53 boxes, 0 SPILL (403 OBSERVE, adjudicated non-spill).
- `p8.py extract`: noted 150/150. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, keydiff=[137,138,139] (sanctioned translation keys).
- `freeze.py diff`: added CJK 9 = badge U+3000 ×7 (P1) + 날/팀 quoted in
  Italian clinic notes (P7); added Latin strings 483 (explanation layer).
- `style_check.py`: rc 0, 8 pages, badge mismatches none, P8 min font
  9.98pt (≥9.75 floor), P1 min 11.25pt (badge).
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR.
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  `check_gloss.py`: gloss fails 0.
- pdftotext print = web byte-identical, 51,605 B (>0).
- pdffonts print + web: Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only, all embedded/subset — KR face, no SC face.

## Verdict
FINAL. Zero findings; edition is ready for insert per coordinator flow.
