# WEEKLY KIT — The Lucerna English Weekly VOL.7 (2026-W50) · Reader German (de)

Edition: `2026-w50-en-de` (target English, reader German). Week 7–13 December
2026. VOL.7 (from `production/volumes.json`). 8 pages, 150 exercises, levels
A2–B2. Core `production/2026-w50/core-en/` finalized before fill-in (fix5;
print SHA `d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`).

English body text, numbers, facts and answer keys are frozen from the core —
only the explanation layer was written in German (glosses, notes, furniture,
answer notes, section instructions). TO-FILL items are kept verbatim.

## Deliverables

- Print PDF: `The-Lucerna-VOL7-en-de.pdf`, 16,978,477 B, 8 pages, sha256
`ebc3f30f5992b1e10a92e6678afffaa2919992f5a00fff451b33edf95a690b99`
(fix1 re-render 2026-12-02; round1 was 16,978,481 B).
- Web PDF: `The-Lucerna-VOL7-en-de.web.pdf`, 1,747,561 B, 8 pages, sha256
`212f61dbfea342db46a79cf523c28d0118e262bd5dd7ed1eeeb960843761b50a`
(< 7 MB; text layer 48,600 B, byte-identical to print; round1 was
1,747,569 B / 48,604 B).
- Text: `2026-w50-en-de.text.md`, 54,050 B, 1,333 lines, sha256
`378fd84909ee1409f6f3034a6433209d8eeb17aeeb049ef6c16bea9aa03400bc`
(150 exercises, Answers appendix 1–150, exported from build sources;
round1 was 54,054 B).
- Cards: `cards/` P1–P8 PNG 1950×2700, 9,510,464 B total (round1: 9,511,466 B).
- ABSTRACT.txt: German, single line, no ASCII double quotes, 322 B, sha256
`793f85481cddb2233b3110ce554b09079346b3fcfe920e4a8be56ed5a22a0921`.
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
1437/2560; P4-col3 1769/2560; P5-main 1599/2560; P5-col3 1658/2560;
P6-main 2501/2560; P6-col3 1288/2560; P7-main 1598/2560; P7-col3
2042/2560; P8-battery 1334/1555; P8-keys 2532/2560.
- P8 answers minimum font size: **11.25pt** (SOP §1.1 target; floor
9.75pt), measured from print-PDF spans on page 8 (answer zone,
134 spans, median 11.25pt) — same as core.
- P8 level chips vs core: A2 6 / B1 12 / B2 4 — identical.

## Production history (this round)

- Prior work (fanout-A, 2026-12-01 00:48–05:59 EST) built 8/8 SVGs and
found exactly one real defect: de P6-main FLOW OVERFLOW (flow end
y=2689, 7 lines incl. ex. 99 into the footer zone), caused by German
explanations running ~129px long. Fixed by shortening German
explanation strings only (`shorten_de_p6.py`, core English untouched);
fix2 re-run: P6-main 2501/2560.
- This round (continuation) independently re-ran the full build under
the render lock (`render_one.sh de`, serial): `run.py` rc=0, TOTAL
150; `render.py` rc=0; `webpdf.py` rc=0 (1,747,569 B, 48,604 text
bytes). Render lock note: the lock owner file was overwritten at
08:34:32 UTC by another agent's take-lock (de-core-fix2) while this
run held the lock (acquired ~08:31) and was mid-freeze-baseline; the
two webpdf runs overlapped briefly with no failure (memory stayed
≥1,100 MB available). This run's release correctly refused to remove
the foreign owner file (owner already gone at exit). The other
agent's lock script should use noclobber atomic creation.
- `.text.md` re-exported from build sources (`export_text_fanout.py
de`): 54,054 B, registry cross-check vs core keydiff only [150]
(Q150 writing key "open question" translated, legitimate).
- Fix1 (2026-12-02 01:24–01:35 UTC, render-only, scratch
`hidden_files/w50/scratch-en-de-fix1/`, log `FIX1-LOG.md`): fixed round1
blocking defect F1 — `content12.py:85` P1 SEARCHES gloss shortened to
`Relative Beliebtheit, keine genauen Zahlen.` (ink now inside the box;
boxtitle 0 DEFECT). Full re-render under the render lock
(`en-de-fix1-2026-12-02T01:24:18Z`, acquired after 965 s wait, 3rd
attempt; memory 1012 MB available): `run.py` rc=0 TOTAL 150, 0 overflow;
`render.py` rc=0 (print 16,978,477 B); `webpdf.py` rc=0 (1,747,561 B,
48,600 text bytes); `.text.md` re-exported 54,050 B, keydiff only [150].
All gates re-run green (`gates_post.py` ALL PASS, occlusion 0 flags,
boxtitle 0 DEFECT, spill 1 = known core-inherited +10.40px `Palace.
(p. 5)`, verified identical in core-en). Lock released after
owner-token verification. No commit/push/Discord; round2 proofread
still to come — fix1 is not final.

## Gates (all independently re-run this round on the final artifacts)

Fix1 note (2026-12-02): `gates_post.py de` re-ran freeze / p8 / text /
fontsize / chips / §1.1 on the fix1 artifacts — **ALL PASS**
(`scratch-en-de-fix1/gates-post-de.log`, `gates/gates-de.json`):
freeze 8/8, p8 CLEAN (keydiff [150]), print/web posdiff 0, P8 min
11.25pt. Occlusion and boxtitle below were likewise re-run on the
fix1 SVGs.

- `freeze.py baseline` (core self-reproduction, `freeze-baseline.log`):
**8/8 SVGs byte-identical**, shipped core SVGs unchanged.
- `freeze.py diff` core vs this edition (`gates/freeze-diff-de.json`):
added CJK characters 20, all U+3000 full-width space (SOP §1.1
separator, no CJK text); added Latin strings 292, all German
explanation layer. Removed strings audited item by item: 24 furniture
(`English Weekly VOL.7`, `Page N of 8`, `English text and notes`),
11 `Note:` gloss fragments, remainder P8 answer-note lines whose
English registry notes were replaced by German translations (p8
compare confirms the noted set is unchanged). No article text removed.
`verify_maps.py`: 0 problems (204 map keys all real core literals,
all 136 registry notes translated, 0 frozen-role collisions).
- `p8.py extract` (`gates/p8-extract-de.json`): noted set **74/150**.
`p8.py compare` vs core (`gates/p8-compare-de.json`): **CLEAN**,
missing=[] extra=[] keydiff=[150] (Q150 key translated, see above).
- `occlusion_audit.py` (`gates/occlusion-de.json`): selftest OK (6
planted classes fired, clean controls silent); **0 flags**, core
0 flags, NEW vs core 0.
- Column-head / overflow sweep `sweep_en.py` (`gates/sweep-de.json`,
text right edge >1890 or y>2690): **0 flags**.
- `spill_sweep.py` (`gates/2026-w50-en-de.json`, run 2026-12-01
14:12 UTC on the final SVGs): 34 cream boxes, 153 candidates,
**1 SPILL**, 152 OBSERVE. The SPILL is core-origin, not a fan-out
defect: P1 "IN BRIEF" cream box bottom y=2290, last line "Palace.
(p. 5)" at y=2300.4 — identical in core-en and in en-es / en-fr /
en-it. Fix belongs to the core (`core-en/content12.py:131`, box
height 416 → ~444) + re-render; see the fr KIT "Known defect"
section for the full record and visual evidence. Fix1 re-verified
2026-12-02 on the new SVGs: same 1 SPILL, same box, same +10.40px,
same line; core-en re-run the same day shows the identical SPILL.
- `boxtitle_check.py` (fix1, `boxtitle-de.log`): 20 titles, 203 body
lines, **0 DEFECT, 0 OBSERVE, 0 marginal** — round1 F1 (P1 SEARCHES
gloss +16.5px over) fixed by the shortened string.
- Print/Web text layer: 8/8 pages, token position-diff 0,
multiset-diff 0 (per page 878/948/1066/892/984/1096/971/1839
tokens); pdftotext print = web = **48,600 B, byte-identical** (fix1;
round1 was 48,604 B).
- §1.1 SVG audit: off-palette fills {}, no gold, 0 stroked rects,
VOL.7 count 11 = core 11, paper `#fbfaf6` fills 8, footer `·` 0.
- 8-card visual check (cards P1–P8, `gates/qc-de/`): **8/8 pass** —
P1 top banner / masthead / German explanation line spacing clean, no
collision; P6 Q99 "Reading enjoyment ___ in 2026 …" fully in place
above the footer; no overflow, overlap or footer intrusion on any
page. P8 answers end at y=2532, above the footer rule.

## TO-FILL 4 items (core KIT, kept verbatim — fill before printing, never invent)

- T1 SPOTY: shortlist revealed Mon 2026-12-07; winner announced Sun
2026-12-13 evening. P1 box "THE WINNER — TO BE FILLED IN" (shortlist
names + winner). German box: "Der Gewinner wird vor dem Druck
eingetragen".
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-en-de
# under the render lock (see hidden_files/w50/render.lock.d/owner.txt),
# memory available >= 500 MB, TMPDIR under workspace scratch:
TMPDIR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/tmp \
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL7-en-de.web.pdf
# text export + gates (no lock needed):
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/export_text_fanout.py de
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/gates_post.py de
```

Logs: `hidden_files/w50/scratch-en-fanout-A/` — `build-de-rerun.log`,
`render-driver-de.log`, `webpdf-de.log`, `freeze-baseline.log`,
`gates/gates-de.json`, `gates/freeze-diff-de.json`,
`gates/p8-extract-de.json`, `gates/p8-compare-de.json`,
`gates/occlusion-de.json`, `gates/sweep-de.json`.

## Status

- Fix1 rendered 2026-12-02: round1 blocking defect F1 fixed (boxtitle
0 DEFECT), all mechanical gates green on the new artifacts (see Gates
above and `scratch-en-de-fix1/FIX1-LOG.md`). **Not final**: round2
independent full proofread still required before delivery.
- Known open items (not blocking, core fill-in round): TO-FILL T1–T4;
P1 IN BRIEF spill +10.40px (core-en inherited, see Gates above);
Q126 double correct answer (core-en inherited).
- No insert, no commit, no push, no Discord in this round.
