# WEEKLY KIT — The Lucerna English Weekly VOL.7 (2026-W50) · Reader Italian (it)

Edition: `2026-w50-en-it` (target English, reader Italian). Week 7–13 December
2026. VOL.7 (from `production/volumes.json`). 8 pages, 150 exercises, levels
A2–B2. Core `production/2026-w50/core-en/` finalized before fill-in (fix5;
print SHA `d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`).

English body text, numbers, facts and answer keys are frozen from the core —
only the explanation layer was written in Italian (glosses, notes, furniture,
answer notes, section instructions). TO-FILL items are kept verbatim.

## Deliverables

- Print PDF: `The-Lucerna-VOL7-en-it.pdf`, 16,976,176 B, 8 pages, sha256
`135fe9fd552c4d0d3045e34771fff2a2e0db159ad91286f488b2f6403cba9ecd`
(fix1, 2026-12-02; was 16,976,194 B `d404abb0…`).
- Web PDF: `The-Lucerna-VOL7-en-it.web.pdf`, 1,745,249 B, 8 pages, sha256
`ca506b3da72fab9d6be8aad5ee3d953ce4cdfc678df496f2aaea2ddbc5191e97`
(< 7 MB; text layer 48,343 B, byte-identical to print; fix1).
- Text: `2026-w50-en-it.text.md`, 53,882 B, 1,333 lines, sha256
`b653561847050f3ebfdf94ab866c8ffbfcee9fd763641851199216c2022e5dc2`
(150 exercises, Answers appendix 1–150, exported from build sources; fix1).
- Cards: `cards/` P1–P8 PNG 1950×2700, 9,355,550 B total (fix1).
- ABSTRACT.txt: Italian, single line, no ASCII double quotes, 305 B, sha256
`2c9df5e8d0672c7afdfef68cada55feea1419404d3b31f53cab83df7e2d92b76`.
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
- Flow end positions (fan-out build `run.py` re-run, 0 FLOW OVERFLOW /
HEAD TOO WIDE / BOX TITLE TOO WIDE; fix1 re-run 2026-12-02 confirms the
same ends — P1 captions are direct `p.text`, not Flow; the P3 Moyin para
still spans 10 lines in col 0, so no Flow moved): P1-headline 1773/1828;
P1-countries 2264/2300; P1-quiz 2487/2560; P2-feature 904/1540;
P2-ex 2231/2560; P3-main 2280/2560; P3-col3 1605/2560; P4-main
1279/2560; P4-col3 1739/2560; P5-main 1599/2560; P5-col3 1658/2560;
P6-main 2472/2560; P6-col3 1288/2560; P7-main 1598/2560; P7-col3
1980/2560; P8-battery 1334/1555; P8-keys 2532/2560 (inside the bottom
marker, unlike fr/es at 2571).
- P8 answers minimum font size: **11.25pt** (SOP §1.1 target; floor
9.75pt), measured from print-PDF spans on page 8 (answer zone,
134 spans, median 11.25pt) — same as core; fix1 re-measured identical.
- P8 level chips vs core: A2 6 / B1 12 / B2 4 — identical (fix1 re-checked).

## Production history (this round)

- Prior work (fanout-A, 2026-12-01 00:48–08:19 EST) built 8/8 SVGs,
ran the preview gates on them (p8 CLEAN, occlusion 0, sweep 0, freeze
diff audited) and exported `.text.md` (53,916 B). No it-specific
defect was found in that round.
- First render attempt (2026-12-01 14:17–14:29 UTC) re-ran `run.py`
rc=0, TOTAL 150, then `render.py` was killed (`Terminated`,
14:29:24 UTC) with 0 PDFs produced; the lock was released cleanly by
the driver's exit trap. The SVGs from that run (14:29) survived.
- This round (continuation, 2026-12-01 16:34–16:44 UTC) re-ran the
full build under the render lock (`render_one.sh it`, serial):
`run.py` rc=0, TOTAL 150; `render.py` rc=0; `webpdf.py` rc=0
(1,745,271 B, 48,377 text bytes). Render lock note: the lock was
held in turn by es-nl-fix1b and zh-tw-fanout-A-cont (which rendered
several editions under one hold); this run polled 5s intervals and
acquired in cycle 1 at 16:43:40 UTC, released cleanly at 16:44:40 UTC
(token-verified, no foreign owner touched). Memory available was
1,092–1,426 MB through the run (above the 500 MB floor).
- `.text.md` re-exported from build sources (`export_text_fanout.py
it`) after the render: byte-identical to the 08:22 export (53,916 B);
registry cross-check vs core keydiff only [150] (Q150 writing key
"open question" translated, legitimate).
- fix1 (2026-12-02 07:07–07:15 UTC, `FIX1-LOG.md`, scratch
`scratch-en-it-fix1b`): fixed round1's 2 findings — P1 SEARCHES captions
shortened (`content12.py:84-85`, “di ricerca” dropped from both lines;
boxtitle 2 DEFECT → 0 DEFECT, pixel-verified inside the cream panel) and
P3 Moyin wording (`content34.py:20`, “He went on to earn a first in his
degree.”). Source edits had been made by the first fix1 attempt (04:34)
but never rendered; this round verified them against the round1 report,
re-rendered everything under the render lock (token
`en-it-fix1b-2026-12-02T07:07:17Z`, acquired in 1 poll cycle, released
token-verified; memory 1,325–1,354 MB available), and re-ran all gates.
New SHAs: print `135fe9fd…`, web `ca506b3d…`, text `b6535618…`
(see Deliverables). Gates re-run: gates_post ALL PASS (freeze repro 8/8,
print/web text 8/8 posdiff=0 msdiff=0, pdftotext 48,343 B identical,
P8 min 11.25pt, chips = core, §1.1 clean), freeze diff rc=0 (CJK 9, all
U+3000; removed 226 strings, max 2 chars — no article text removed),
occlusion 0 flags, boxtitle 0 DEFECT, spill still the single known
core-origin IN BRIEF SPILL (+10.40px, unchanged). No other source touched;
core-en untouched.

## Known defect (core-origin, NOT fixed in this fan-out round)

- `spill_sweep.py` flags **1 SPILL** in this edition, identical in
core-en and in en-de / en-es / en-fr (same box, same text, same
coordinates): P1 col 3 "IN BRIEF" cream box
(`content12.py:131`, `p.rect(bx, 1874, CW, 416, fill=BOX)`, bottom
y=2290) is 416px tall while its paragraph flow runs to y=2300.4, so
the last line "Palace. (p. 5)" (20px, x=1461.5, same x/size/advance
as the three lines inside the box) falls outside the cream box, on
white paper. Re-verified on the final SVGs (text element
y=2300.4 in `svg/p1-front.svg`) and visually confirmed on the P1
card: the DARTS item's last line sits below the cream box edge.
- Fix belongs to the core: raise the box height (416 → ~444, bottom
~2318) in `core-en/content12.py:131` and the same line in each
fan-out's `content12.py`, then re-render P1. It was NOT fixed here:
the core is frozen for this fan-out round, and fixing it in the
fan-outs alone would diverge them from the core that all 130
editions share. Flagged for the core-fix team and for round1
proofread. All other spill candidates (152) are OBSERVE, not defects.
- Evidence: `gates/2026-w50-en-it.json` (spill report; 34 cream
boxes, 153 candidates, 1 SPILL), core-en spill run flags the same
single SPILL.

## Gates (all independently re-run this round on the final artifacts)

- `freeze.py` repro (`gates_post.py`, run.py re-run): **8/8 SVGs
byte-identical** to the shipped SVGs; core SVGs unchanged.
- `freeze.py diff` core vs this edition (`gates/freeze-diff-it.json`,
re-run on the final SVGs): added CJK characters 9, all U+3000
full-width space (SOP §1.1 separator, no CJK text); added Latin
strings 270, all Italian explanation layer. Removed strings 222
(19/22/17/18/18/18/35/75 per page), audited: none longer than 50
characters — all short furniture / `Note:` gloss fragments / P8
answer-note lines replaced by Italian translations, same pattern as
the fr audit (214 removed). No article text removed.
`verify_maps.py` (earlier round): 0 problems (204 map keys all real
core literals, all 136 registry notes translated, 0 frozen-role
collisions).
- `p8.py extract` (`gates/p8-extract-it.json`): noted set **74/150**.
`p8.py compare` vs core (`gates/p8-compare-it.json`): **CLEAN**,
missing=[] extra=[] keydiff=[150] (Q150 key translated, see above).
- `occlusion_audit.py` (`gates/occlusion-it.json`, re-run on the
final SVGs): selftest OK (6 planted classes fired, clean controls
silent); **0 flags**, core 0 flags, NEW vs core 0.
- Column-head / overflow sweep `sweep_en.py` (`gates/sweep-it.json`,
text right edge >1890 or y>2690, re-run on the final SVGs):
**0 flags** (all four en-fanout-A editions 0).
- `spill_sweep.py` (`gates/2026-w50-en-it.json`): 34 cream boxes,
153 candidates, **1 SPILL** (the core-origin IN BRIEF defect above),
152 OBSERVE. Content files unchanged since 05:56 UTC, so the 14:15
spill report still applies to the final SVGs; the SPILL geometry
was re-verified directly on the final `p1-front.svg` (y=2300.4).
- Print/Web text layer: 8/8 pages, token position-diff 0,
multiset-diff 0 (per page 885/950/1062/894/981/1112/986/1868
tokens); pdftotext print = web = **48,377 B, byte-identical**.
- §1.1 SVG audit: off-palette fills {}, no gold, 0 stroked rects,
VOL.7 count 11 = core 11, paper `#fbfaf6` fills 8, footer `·` 0.
- 8-card visual check (cards P1–P8, `gates/qc-it/`): **8/8 pass** —
no overflow, overlap or footer intrusion on any page; P8 answers end
above the footer rule; P6-main ends 2472/2560. The single known
defect is the P1 IN BRIEF spill documented above (core-origin).
TO-FILL boxes T1 (P1), T2 (P5), T3 (P1), T4 (P4) are present as in
the core, awaiting the fill round.
- fix1 re-run (2026-12-02, `FIX1-LOG.md`, logs in
`scratch-en-it-fix1b/gates/`): gates_post ALL PASS on the new artifacts
(freeze repro 8/8; print/web text 8/8 posdiff=0 msdiff=0, per-page tokens
881/950/1061/894/981/1112/986/1868 — P1 −4, P3 −1 from the two shortenings;
pdftotext 48,343 B identical; P8 min 11.25pt; chips = core; §1.1 clean);
freeze diff rc=0 (added CJK 9, all U+3000; removed 226, max 2 chars);
occlusion 0 flags; **boxtitle 0 DEFECT** (was 2 DEFECT — round1 problem 1
fixed, pixel-verified: caption ink ends x=1796/1785 vs panel edge 1862);
spill still 1 SPILL + 152 OBSERVE (the same known IN BRIEF item, unchanged).
New product SHAs are in Deliverables above.

## TO-FILL 4 items (core KIT, kept verbatim — fill before printing, never invent)

- T1 SPOTY: shortlist revealed Mon 2026-12-07; winner announced Sun
2026-12-13 evening. P1 box "THE WINNER — TO BE FILLED IN" (shortlist
names + winner). Italian box: "Il vincitore sarà indicato prima
della stampa".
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-en-it
# under the render lock (see hidden_files/w50/render.lock.d/owner.txt),
# memory available >= 500 MB, TMPDIR under workspace scratch:
TMPDIR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/tmp \
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL7-en-it.web.pdf
# text export + gates (no lock needed):
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/export_text_fanout.py it
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/gates_post.py it
```

Logs: `hidden_files/w50/scratch-en-fanout-A/` — `build-it-rerun.log`,
`render-it.log`, `webpdf-it.log`, `lock-wait-it.log`,
`driver-it-2.log`, `gates/gates-it.json`, `gates/freeze-diff-it.json`,
`gates/p8-extract-it.json`, `gates/p8-compare-it.json`,
`gates/occlusion-it.json`, `gates/sweep-it.json`,
`gates/2026-w50-en-it.json` (spill sweep), `gates/qc-it/`
(8 cards + P1 top crop).

## Status

- Not proofread as a standalone edition: this KIT records the fan-out
build + mechanical gates only. Standalone full proofread (one whole
round, zero findings) is still required before delivery. One known
core-origin defect is open (P1 IN BRIEF spill, see above) and must be
fixed in the core + re-rendered before the edition is final. No insert,
no commit, no push, no Discord in this round.
- fix1 done (2026-12-02): round1's 2 findings fixed, mechanical gates
re-run green (see FIX1-LOG.md). **Not final**: SOP §8 requires a round2
full re-proofread from scratch; zero findings in that round is the
定稿 condition. Round2 is dispatched separately by the coordinator.
