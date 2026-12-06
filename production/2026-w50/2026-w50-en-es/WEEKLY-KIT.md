# WEEKLY KIT — The Lucerna English Weekly VOL.7 (2026-W50) · Reader Spanish (es)

Edition: `2026-w50-en-es` (target English, reader Spanish). Week 7–13 December
2026. VOL.7 (from `production/volumes.json`). 8 pages, 150 exercises, levels
A2–B2. Core `production/2026-w50/core-en/` finalized before fill-in (fix5;
print SHA `d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`).

English body text, numbers, facts and answer keys are frozen from the core —
only the explanation layer was written in Spanish (glosses, notes, furniture,
answer notes, section instructions). TO-FILL items are kept verbatim.

## Deliverables

- Print PDF: `The-Lucerna-VOL7-en-es.pdf`, 16,980,157 B, 8 pages, sha256
`c629fb444e6b489affb8e6d147b7a88571398a007b0b545fa8e2cffd6f542b45`.
- Web PDF: `The-Lucerna-VOL7-en-es.web.pdf`, 1,749,272 B, 8 pages, sha256
`e39ab792801907a3e6f2b5019440efe393bc1426987411826a118fcd952972d4`
(< 7 MB; text layer 48,664 B, byte-identical to print).
- Text: `2026-w50-en-es.text.md`, 54,456 B, 1,333 lines, sha256
`83f5770210d4a2624a4a4169392fcb498a015763bfa863c7adac2ab84bbac9cc`
(150 exercises, Answers appendix 1–150, exported from build sources).
- Cards: `cards/` P1–P8 PNG 1950×2700, 9,406,490 B total.
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes, 338 B, sha256
`697fd7475765d934fea49781cb3284e7f5b7fbb894ff1deeb8b7ffac9a47baa2`.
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
P6-main 2501/2560; P6-col3 1258/2560; P7-main 1598/2560; P7-col3
1980/2560; P8-battery 1334/1555; P8-keys 2571/2560 (11px past the
flow bottom; the last answer line sits in the gap above the footer
rule at y=2596 — occlusion audit 0 flags, card目检 confirms a clear
gap, no intrusion).
- P8 answers minimum font size: **11.25pt** (SOP §1.1 target; floor
9.75pt), measured from print-PDF spans on page 8 (answer zone,
135 spans, median 11.25pt) — same as core.
- P8 level chips vs core: A2 6 / B1 12 / B2 4 — identical.

## Production history (this round)

- Prior work (fanout-A, 2026-12-01 00:48–05:59 EST) built 8/8 SVGs with
no overflow in the run log. This round (continuation) independently
re-ran the full build under the render lock (`render_one.sh es`,
serial): `run.py` rc=0, TOTAL 150; `render.py` rc=0; `webpdf.py`
rc=0 (1,749,272 B, 48,664 text bytes). Lock acquired cleanly in
cycle 1 (08:45:22 UTC) and released with token verification.
- `.text.md` re-exported from build sources (`export_text_fanout.py
es`): 54,456 B, registry cross-check vs core keydiff only [150]
(Q150 writing key "open question" translated, legitimate).

## Gates (all independently re-run this round on the final artifacts)

- `freeze.py baseline` (core self-reproduction, shared with the de
edition this round, `freeze-baseline.log`): **8/8 SVGs
byte-identical**, shipped core SVGs unchanged.
- `freeze.py diff` core vs this edition (`gates/freeze-diff-es.json`):
added CJK characters 9, all U+3000 full-width space (SOP §1.1
separator, no CJK text); added Latin strings 272, all Spanish
explanation layer. Removed strings are the same classes as the de
edition (furniture, `Note:` gloss fragments, P8 English answer-note
lines replaced by Spanish translations); no article text removed.
`verify_maps.py`: 0 problems (204 map keys all real core literals,
all 136 registry notes translated, 0 frozen-role collisions).
- `p8.py extract` (`gates/p8-extract-es.json`): noted set **75/150**.
`p8.py compare` vs core (`gates/p8-compare-es.json`): **EXTRA_ONLY**,
missing=[] extra=[95] (adjudicated acceptance per p8.py: the edition
prints a note for Q95 that the core filters out), keydiff=[150]
(Q150 key translated).
- `occlusion_audit.py` (`gates/occlusion-es.json`): selftest OK (6
planted classes fired, clean controls silent); **0 flags**, core
0 flags, NEW vs core 0.
- Column-head / overflow sweep `sweep_en.py` (`gates/sweep-es.json`,
text right edge >1890 or y>2690): **0 flags**.
- `spill_sweep.py` (`gates/2026-w50-en-es.json`, run 2026-12-01
14:12 UTC on the final SVGs): 34 cream boxes, 152 candidates,
**1 SPILL**, 151 OBSERVE. The SPILL is core-origin, not a fan-out
defect: P1 "IN BRIEF" cream box bottom y=2290, last line "Palace.
(p. 5)" at y=2300.4 — identical in core-en and in en-de / en-fr /
en-it. Fix belongs to the core (`core-en/content12.py:131`, box
height 416 → ~444) + re-render; see the fr KIT "Known defect"
section for the full record and visual evidence.
- Print/Web text layer: 8/8 pages, token position-diff 0,
multiset-diff 0 (per page 888/959/1068/894/984/1115/982/1893
tokens); pdftotext print = web = **48,664 B, byte-identical**.
- §1.1 SVG audit: off-palette fills {}, no gold, 0 stroked rects,
VOL.7 count 11 = core 11, paper `#fbfaf6` fills 8, footer `·` 0.
- 8-card visual check (cards P1–P8, `gates/qc-es/`): **8/8 pass** —
P1 top banner / masthead / Spanish explanation line spacing clean, no
collision; P8 last answer line clear of the footer rule; no overflow,
overlap or footer intrusion on any page.

## Fix 1 — round1 唯一问题已修（2026-12-02，详见 `FIX1-LOG.md`）

- round1 唯一 DEFECT：P1 SEARCHES 框脚注西语行溢出框右缘 +5.5px。修法：
  `content12.py:85` 旧串 `Interés relativo, no cifras exactas de búsqueda.`
  → 新串 `Interés relativo, no cifras exactas.`（只改该行，冻结英文正文未动）。
  预验证：新串 advance 右缘 1752.53px，框右缘 1862.0，余量 +109.47px。
- 全量重渲染 + 重导 `.text.md`（锁 token `en-es-fix1-2026-12-02T04:10:13Z`，
  04:16:04Z 拿到锁，04:20:11Z 释放）。`run.py` rc=0，TOTAL exercises 150，
  无 overflow；`render.py` / `webpdf.py` / export 均 rc=0。
- 新产物：print PDF 16,980,151 B，
  sha256 `0ca59dc76825897f72d7392eb94e5360d7595e2360f441ccf66abe2068a60196`；
  web PDF 1,749,261 B，
  sha256 `f79f91a628e9028f9d54c3d1145dfbb7c18d774d3f913c9e8c458e0d457e1302`；
  `.text.md` 54,443 B，
  sha256 `f02a6dd6c0f128b94f2678867937d3528ba07b08296812892ef5991da2a2d1b8`。
- 门禁全绿：freeze baseline 8/8 byte-identical；freeze diff rc=0；p8
  EXTRA_ONLY extra=[95]、keydiff=[150]；occlusion 0 flags；**boxtitle
  0 DEFECT**（round1 唯一 DEFECT 已消除）；spill 唯一 1 SPILL 仍为已知
  core-en 继承 P1「Palace. (p. 5)」+10.40px；print/web 文字层逐字节一致
  （48,651 B，posdiff=0，msdiff=0）；P8 答案区最小字号 11.25pt。
- **修完 ≠ 定稿**：仍需 round2 独立全量校对（零问题）才算定稿。

## TO-FILL 4 items (core KIT, kept verbatim — fill before printing, never invent)

- T1 SPOTY: shortlist revealed Mon 2026-12-07; winner announced Sun
2026-12-13 evening. P1 box "THE WINNER — TO BE FILLED IN" (shortlist
names + winner). Spanish box: "El ganador se indicará antes de la
impresión".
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-en-es
# under the render lock (see hidden_files/w50/render.lock.d/owner.txt),
# memory available >= 500 MB, TMPDIR under workspace scratch:
TMPDIR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/tmp \
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL7-en-es.web.pdf
# text export + gates (no lock needed):
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/export_text_fanout.py es
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-A/gates_post.py es
```

Logs: `hidden_files/w50/scratch-en-fanout-A/` — `build-es-rerun.log`,
`render-driver-es.log`, `webpdf-es.log`, `gates/gates-es.json`,
`gates/freeze-diff-es.json`, `gates/p8-extract-es.json`,
`gates/p8-compare-es.json`, `gates/occlusion-es.json`,
`gates/sweep-es.json`.

## Status

- Not proofread as a standalone edition: this KIT records the fan-out
build + mechanical gates only. Standalone full proofread (one whole
round, zero findings) is still required before delivery. Fix 1
(2026-12-02) repaired the round1-only DEFECT (P1 SEARCHES footnote
overflow) and re-ran all gates green — see "Fix 1" section and
`FIX1-LOG.md`; round2 full proofread is still pending. One known
core-origin defect is open (P1 IN BRIEF spill, see Gates above) and must be
fixed in the core + re-rendered before the edition is final. No insert,
no commit, no push, no Discord in this round.
