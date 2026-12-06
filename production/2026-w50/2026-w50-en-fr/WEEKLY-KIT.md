# WEEKLY KIT — The Lucerna English Weekly VOL.7 (2026-W50) · Reader French (fr)

Edition: `2026-w50-en-fr` (target English, reader French). Week 7–13 December
2026. VOL.7 (from `production/volumes.json`). 8 pages, 150 exercises, levels
A2–B2. Core `production/2026-w50/core-en/` finalized before fill-in (fix5;
print SHA `d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`).

English body text, numbers, facts and answer keys are frozen from the core —
only the explanation layer was written in French (glosses, notes, furniture,
answer notes, section instructions). TO-FILL items are kept verbatim.

## Deliverables

- Print PDF: `The-Lucerna-VOL7-en-fr.pdf`, 16,979,510 B, 8 pages, sha256
`9a098db19e1e4e80553cb85c825c458023cd2aff184acd952e2aec307aaa1fbf`.
- Web PDF: `The-Lucerna-VOL7-en-fr.web.pdf`, 1,748,596 B, 8 pages, sha256
`d17c60ca956549cca7af409da74216a7fb044d705e9cf48239c634820a2898c3`
(< 7 MB; text layer 48,785 B, byte-identical to print).
- Text: `2026-w50-en-fr.text.md`, 54,508 B, 1,333 lines, sha256
`2439d39f96bae5ae60f17ef6b0301ee930efe3fda86aaf58e45d291045e29b03`
(150 exercises, Answers appendix 1–150, exported from build sources).
- Cards: `cards/` P1–P8 PNG 1950×2700, 9,394,784 B total.
- ABSTRACT.txt: French, single line, no ASCII double quotes, 340 B, sha256
`846818e0e7c975b62804a416cd1129919d0155cbb849dbf9e4265815c81fd4a6`.
- Core fingerprint (verified untouched this round): print
`The-Lucerna-VOL7-en.pdf` 16,972,595 B sha256
`d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`; web
`The-Lucerna-VOL7-en.web.pdf` 1,741,679 B sha256
`70fe3cccc12881556a40bf06d5e58326a0aee7ba4d09acf18b02b2a71e68ae26`;
core text `2026-w50-en.text.md` 53,052 B sha256
`e253ba972730401b8c895e88e4fd523710ebd48854086937d04083c910f52f88`.

## Contents (frozen from core; see core WEEKLY-KIT.md for sources)

- P1 Front (A2) "Sunday Night, Britain Votes": SPOTY lead, Strictly
semi-final, jungle final; SEARCHES chart; contents; word of the week
"shortlist"; SPOTY trophy image; IN BRIEF; Lightning Quiz 4. Ex. 1–10.
- P2 Life (A2) "More Trains, More Seats — and Post It by Friday": new train
timetable, Royal Mail last posting dates, weather, schools break up;
Flying Scotsman image; DID YOU KNOW; AND YOU? (VOL.8); SAY IT strip.
Ex. 11–27.
- P3 Culture (A2→B1) "The Race for Christmas Number One": Xmas No.1 race,
Bake Off winner Moyin, cinema Wicked / Zootropolis 2; Christmas-tree cake
image; FIVE SENTENCES. Ex. 28–45.
- P4 Sport (B1) "France 40, South Africa 34 — and the Big Games": Nations
final, WWC 2035, Matchweek 15; White Horse Final 1923 image. Ex. 46–63.
- P5 Youth (B1) "Ally Pally Lights Up — and Two Dances to the Final": darts,
Strictly semi-final, Zootropolis 2; Alexandra Palace image. Ex. 64–81.
- P6 Deep Read (B2) "The Winter Bills — and the Reading Plan": energy bills
£2,166 +26%, curriculum / reading plan, Poundland administration; winter
chart; practice-bill box in col 3. Ex. 82–99.
- P7 Language in Hand (A2/B1/B2): words vote / chart; grammar present
simple / present perfect vs past simple / passive / second conditional;
8 golden sentences; 8 drills; 4 error-clinic items; toolbox; Readers'
Corner; NEXT WEEK VOL.8. Ex. 100–111.
- P8 Test (all levels): A cloze 8, B MCQ 9, C reading 4, D sentences 4,
E paraphrase 4, F matching 4, G dialogue 5, H writing 1 (model text
97 words). Answers 1–150 with short notes. Ex. 112–150.

## Measured quantification

- TOTAL exercises: **150** (registry continuous 1–150; by page
10/17/18/18/18/18/12/39, same as core).
- Flow end positions (this round's `run.py` re-run, 0 FLOW OVERFLOW /
HEAD TOO WIDE / BOX TITLE TOO WIDE): P1-headline 1773/1828;
P1-countries 2264/2300; P1-quiz 2487/2560; P2-feature 904/1540;
P2-ex 2231/2560; P3-main 2339/2560; P3-col3 1605/2560; P4-main
1437/2560; P4-col3 1739/2560; P5-main 1599/2560; P5-col3 1658/2560;
P6-main 2501/2560; P6-col3 1288/2560; P7-main 1658/2560; P7-col3
2042/2560; P8-battery 1334/1555; P8-keys 2571/2560 (last answer line
ends 11px past the 2560 bottom marker but sits in the gap above the
footer rule at y=2596; visually clear on the P8 card, same as es).
- P8 answers minimum font size: **11.25pt** (SOP §1.1 target; floor
9.75pt), measured from print-PDF spans on page 8 (answer zone,
135 spans, median 11.25pt) — same as core.
- P8 level chips vs core: A2 6 / B1 12 / B2 4 — identical.

## Production history (this round)

- Prior work (fanout-A, 2026-12-01 00:48–08:19 EST) built 8/8 SVGs and
found one real fr defect the build log missed: the P1 SEARCHES caption
"L'intérêt des recherches change…" ran to right edge 1908.8, ~47px
past its column edge (1862), while the core's own caption ends at
1783.3. Fixed by shortening the French explanation string only
(`content12.py:84` → "L'intérêt change au cours de la journée.",
`map_fr.json` synced; core English untouched). Re-render verified:
sweep 0 flags, caption right edge 1782.6, level with the core.
- This round (continuation) re-ran the full build under the render
lock (`render_one.sh fr`, serial): `run.py` rc=0, TOTAL 150;
`render.py` rc=0; `webpdf.py` rc=0 (1,748,596 B, 48,785 text bytes).
Render lock note: lock was held in turn by de-core-fix3, fr-pt-fix1,
fr-ko-fanout-r6, en-fanout-B-ja, de-core-fix4 and nl-fanout-A-en; this
run polled 5s intervals, cycle 1 timed out at 13:54:39 UTC, acquired
in cycle 2 at ~14:03 UTC and released cleanly at 14:07:50 UTC
(token-verified, no foreign owner touched).
- `.text.md` re-exported from build sources (`export_text_fanout.py
fr`): 54,508 B, registry cross-check vs core keydiff only [150]
(Q150 writing key "open question" translated, legitimate). The new
caption string is in the export; the old caption string is gone.

## Known defect (core-origin, NOT fixed in this fan-out round)

- `spill_sweep.py` flags **1 SPILL** in this edition, identical in
core-en and in en-de / en-es / en-it (same box, same text, same
coordinates): P1 col 3 "IN BRIEF" cream box
(`content12.py:131`, `p.rect(bx, 1874, CW, 416, fill=BOX)`, bottom
y=2290) is 416px tall while its paragraph flow runs to y=2300.4, so
the last line "Palace. (p. 5)" (20px, x=1461.5, same x/size/advance
as the three lines inside the box) falls outside the cream box, on
white paper. Visually confirmed on the P1 card crop
(`gates/qc-fr-spill-p1.png`): the DARTS item's last line sits below
the cream box edge.
- Fix belongs to the core: raise the box height (416 → ~444, bottom
~2318) in `core-en/content12.py:131` and the same line in each
fan-out's `content12.py`, then re-render P1. It was NOT fixed here:
the core is frozen for this fan-out round, and fixing it in the
fan-outs alone would diverge them from the core that all 130
editions share. Flagged for the core-fix team and for round1
proofread. All other spill candidates (151) are OBSERVE, not defects.
- Evidence: `gates/2026-w50-en-fr.json` (spill report), core-en
spill run flags the same single SPILL.

## Gates (all independently re-run this round on the final artifacts)

- `freeze.py` repro (`gates_post.py`, run.py re-run): **8/8 SVGs
byte-identical** to the shipped SVGs; core SVGs unchanged.
- `freeze.py diff` core vs this edition (`gates/freeze-diff-fr.json`,
re-run on the final SVGs): added CJK characters 9, all U+3000
full-width space (SOP §1.1 separator, no CJK text); added Latin
strings 275, all French explanation layer. Removed strings 214,
audited item by item: 25 standard furniture (masthead line,
`English Weekly VOL.7`, `English text and notes`, `Page N of 8` ×8),
1 Readers' Corner line (VOL.6 letters sentence, translated),
17 `Note:` gloss fragments (replaced by French `Note :` versions),
64 P8 answer-note lines (English registry notes replaced by French
translations; p8 compare confirms the noted set is unchanged), and
107 translated furniture / kicker / instruction lines. No article
text removed. `verify_maps.py`: 0 problems (204 map keys all real
core literals, all 136 registry notes translated, 0 frozen-role
collisions).
- `p8.py extract` (`gates/p8-extract-fr.json`): noted set **74/150**.
`p8.py compare` vs core (`gates/p8-compare-fr.json`): **CLEAN**,
missing=[] extra=[] keydiff=[150] (Q150 key translated, see above).
- `occlusion_audit.py` (`gates/occlusion-fr.json`): selftest OK (6
planted classes fired, clean controls silent); **0 flags**, core
0 flags, NEW vs core 0.
- Column-head / overflow sweep `sweep_en.py` (`gates/sweep-fr.json`,
text right edge >1890 or y>2690): **0 flags** (P1 caption fix
verified here).
- `spill_sweep.py` (`gates/2026-w50-en-fr.json`): 34 cream boxes,
152 candidates, **1 SPILL** (the core-origin IN BRIEF defect above),
151 OBSERVE.
- Print/Web text layer: 8/8 pages, token position-diff 0,
multiset-diff 0 (per page 887/960/1073/896/990/1118/1006/1881
tokens); pdftotext print = web = **48,785 B, byte-identical**.
- §1.1 SVG audit: off-palette fills {}, no gold, 0 stroked rects,
VOL.7 count 11 = core 11, paper `#fbfaf6` fills 8, footer `·` 0.
- 8-card visual check (cards P1–P8, `gates/qc-fr/`): **8/8 pass** —
no overflow, overlap or footer intrusion on any page; P8 answers end
above the footer rule. The single known defect is the P1 IN BRIEF
spill documented above (core-origin).

## TO-FILL 4 items (core KIT, kept verbatim — fill before printing, never invent)

- T1 SPOTY: shortlist revealed Mon 2026-12-07; winner announced Sun
2026-12-13 evening. P1 box "THE WINNER — TO BE FILLED IN" (shortlist
names + winner). French box: "Le gagnant sera indiqué avant
l'impression".
- T2 Strictly semi-final list: out Sun 2026-12-06 evening (Musicals
Week results). P5 box "SEMI-FINAL LIST — TO BE FILLED IN".
- T3 I'm a Celebrity final: listings point to Mon 2026-12-07 9pm ITV1,
but ITV has NOT confirmed the date; winner also unknown. P1 box "THE
JUNGLE — TO BE FILLED IN" (date + winner). Re-verify at press time.
- T4 Matchweek 15 results: played 2026-12-12–14. P4 box "MATCHWEEK 15
— TO BE FILLED IN" (results only; fixtures are printed).
- Total 4, all marked in the issue with tags (verified in
`.text.md`: T1/T2/T3/T4 present, 4/4).

## Images (frozen from core; all public domain / CC0, Wikimedia Commons)

- P1 `spoty.jpg` — SPOTY trophy, silver TV camera. Public domain.
Parrot of Doom.
- P2 `scotsman.jpg` — Flying Scotsman steam train, 2005. Public domain.
Mjirlam.
- P3 `xmascake.jpg` — Christmas-tree cake. CC0. Sarah Stierch.
- P4 `whitehorse1923.jpg` — 1923 FA Cup Final crowd, Wembley ("White
Horse Final"). Public domain. Unknown author. (Reused from W49.)
- P5 `allypally.jpg` — Alexandra Palace, vintage postcard. Public
domain. Mark Crombie.
- P7 `johnson.jpg` — Samuel Johnson by Sir Joshua Reynolds, 1772.
Public domain. (Reused from W49.)
- P8 `readingroom.jpg` — Main Reading Room, Library of Congress. Public
domain. Carol M. Highsmith. (Reused from W49.)
- Masthead `lucerna-moth.svg` — vector moth brand mark (reused).

## Reproduce

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-en-fr
# under the render lock (see hidden_files/w50/render.lock.d/owner.txt),
# memory available >= 500 MB, TMPDIR under workspace scratch:
TMPDIR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/tmp \
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL7-en-fr.web.pdf
# text export + gates (no lock needed):
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/export_text_fanout.py fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/gates_post.py fr
```

Logs: `hidden_files/w50/scratch-en-fanout-A/` — `build-fr-rerun.log`,
`render-driver-fr.log`, `webpdf-fr.log`, `lock-wait-fr.log`,
`gates/gates-fr.json`, `gates/freeze-diff-fr.json`,
`gates/p8-extract-fr.json`, `gates/p8-compare-fr.json`,
`gates/occlusion-fr.json`, `gates/sweep-fr.json`,
`gates/2026-w50-en-fr.json` (spill sweep), `gates/qc-fr/`
(8 cards + P1 top crop + spill crop `qc-fr-spill-p1.png`).

## Status

- Not proofread as a standalone edition: this KIT records the fan-out
build + mechanical gates only. Standalone full proofread (one whole
round, zero findings) is still required before delivery. One known
core-origin defect is open (P1 IN BRIEF spill, see above) and must be
fixed in the core + re-rendered before the edition is final. No insert,
no commit, no push, no Discord in this round.
