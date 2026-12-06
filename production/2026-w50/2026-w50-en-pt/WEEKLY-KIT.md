# WEEKLY KIT — The Lucerna English Weekly VOL.7 (2026-W50) · Reader Portuguese (pt)

Edition: `2026-w50-en-pt` (target English, reader Portuguese). Week 7–13 December
2026. VOL.7 (from `production/volumes.json`). 8 pages, 150 exercises, levels
A2–B2. Core `production/2026-w50/core-en/` finalized before fill-in (fix6;
print SHA `5ec73ee064e10b44126e603fe460ab62832cd6e22b6dafa3fd8b0b31dd842400`).

English body text, numbers, facts and answer keys are frozen from the core —
only the explanation layer was written in Portuguese (glosses, notes, furniture,
answer notes, section instructions). TO-FILL items are kept verbatim.

## Deliverables

- Print PDF: `The-Lucerna-VOL7-en-pt.pdf`, 16,982,278 B, 8 pages, sha256
`3bb5df7396139befb429818227433ce19fb234d4a32db506078bf7ed4bcce075`.
- Web PDF: `The-Lucerna-VOL7-en-pt.web.pdf`, 1,751,356 B, 8 pages, sha256
`e32749d693c19419c0f935abbe3e8fcd61200e3bf6ba08f077053c4cc3c44c11`
(< 7 MB; print=48553B web=48553B identical=True).
- Text: `2026-w50-en-pt.text.md`, 54,093 B, 1,333 lines, sha256
`54e1afd2df9f21beac51ccb6d70ec7da1fb41f70a7f86d825dd1c642c909ad9d`
(150 exercises, Answers appendix 1–150, exported from build sources).
- Cards: `cards/` P1–P8 PNG 1950×2700, 9,393,031 B total (8 files).
- ABSTRACT.txt: Portuguese, single line, no ASCII double quotes, 324 B, sha256
`842678a099a1fd58a0c0bc1603ddd7968057cc73c35f4a26a7d229ae348a9611`.
- Core fingerprint (verified untouched this round): print
`The-Lucerna-VOL7-en.pdf` 16,972,612 B sha256
`5ec73ee064e10b44126e603fe460ab62832cd6e22b6dafa3fd8b0b31dd842400`; web
`The-Lucerna-VOL7-en.web.pdf` 1,741,683 B sha256
`6206b79a7e62227b8c39ab20738e23afdeda01f51edecb23ebbc78893fe0f319`;
core text `2026-w50-en.text.md` 53,067 B sha256
`c3344bab92a8f30adc79287193e5bb24297c4e77c05d4f2dcdf22cba9c40ab3a`.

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
HEAD TOO WIDE / BOX TITLE TOO WIDE): P1-headline 1773/1828; P1-countries 2264/2300; P1-quiz 2487/2560; P2-feature 904/1540; P2-ex 2231/2560; P3-main 2310/2560; P3-col3 1605/2560; P4-main 1308/2560; P4-col3 1739/2560; P5-main 1599/2560; P5-col3 1658/2560; P6-main 2442/2560; P6-col3 1258/2560; P7-main 1658/2560; P7-col3 1980/2560; P8-battery 1334/1555; P8-keys 2571/2560.
- P8 answers minimum font size: **answer-zone min=11.25pt median=11.25pt spans=136** (SOP §1.1 target 11.25pt; floor
9.75pt), measured from print-PDF spans on page 8 (answer zone) — same
method as core.
- P8 level chips vs core: core={'A2': 6, 'B1': 12, 'B2': 4} edition={'A2': 6, 'B1': 12, 'B2': 4}.

## Production history (this round)

- Fan-out-B (2026-12-01, continuation of fan-out-A): explanation layer
translated from the core string inventory (`verify_maps.py`: 204 map keys
— 50 explanation strings + 154 P8 answer notes — all real core literals,
all 136 registry notes translated, 0 frozen-role collisions; key set
identical to fan-out-A). Furniture: footer `The Lucerna　SEMANÁRIO INGLÊS VOL.7　TEXTOS EM INGLÊS　EXPLICAÇÕES EM PORTUGUÊS`; gloss prefix `Nota — `; page `Página {n} de 8`; P8 separator `— Página {n} —`; kicker spacing 9.5 (measured to match the core kicker width ≈1725px).
- Fixes applied (explanation layer only, core English untouched; each fix
updated the map JSON and the built file by whole-literal replacement,
then the edition was fully rebuilt):
- P8 print-set fixes: Q59 note 'bid a' 13 chars → 'Candidatura' (11) and
  Q105 'would + verb' 13 chars → 'would+ verbo' (12), so both print like
  the core (p8 compare EXTRA_ONLY [95] only, same as es).
- P1 SEARCHES caption 'Relative interest, not exact search counts.' was
  464.8px wide at 19pt (box budget 400.5px) → 'Interesse relativo, não
  números exatos.' (339.0px); boxtitle 0 DEFECT, sweep 0 flags.
- `.text.md` exported from build sources (`export_text_fanout.py pt`):
54,078 B, registry cross-check vs core keydiff only [150]
(Q150 writing key "open question" translated, legitimate).

## Gates (all independently re-run this round on the final artifacts)

- `freeze.py baseline` (core self-reproduction, `freeze-baseline.log`):
**8/8 SVGs byte-identical**, shipped core SVGs unchanged.
- `freeze.py diff` core vs this edition (`gates/freeze-diff-pt.json`):
added CJK characters {'\u3000': 9}, added Latin strings
268 — all Portuguese explanation layer (furniture,
glosses, instructions, answer notes). No article text removed.
`verify_maps.py`: 0 problems.
- `p8.py extract` (`gates/p8-extract-pt.json`): noted set
**75/150**.
`p8.py compare` vs core (`gates/p8-compare-pt.json`):
**EXTRA_ONLY**,
missing=[] extra=[95] keydiff=[150]
(Q150 key translated, see above).
- `occlusion_audit.py` (`gates/occlusion-pt.json`): selftest OK (6
planted classes fired, clean controls silent); **0 flags**,
core 0 flags, NEW vs core 0.
- Column-head / overflow sweep `sweep_en.py` (`gates/sweep-pt.json`,
text right edge >1890 or y>2690): **0 flags**.
- Boxtitle / cream-box true-ink check `boxtitle_check.py`: **0 DEFECT**
(all 20 box titles + body lines inside their boxes; the P1 SEARCHES
captions were shortened to fit the box — see Production history).
- Cream-box spill sweep `spill_sweep.py` (`gates/spill/2026-w50-en-pt.json`):
**1 SPILL** — P1 IN BRIEF box, "Palace. (p. 5)" +10.4px below
the box bottom; identical in core-en (same box, same text, same +10.4px).
Adjudicated: not clipped, no overlap, no regression vs core — a core-inherited
cosmetic box overflow; the fan-out must not touch frozen core English.
- Print/Web text layer: pages 8/8 posdiff=0 msdiff=0 P1:888/888:pos0:ms0 P2:955/955:pos0:ms0 P3:1064/1064:pos0:ms0 P4:890/890:pos0:ms0 P5:984/984:pos0:ms0 P6:1114/1114:pos0:ms0 P7:983/983:pos0:ms0 P8:1885/1885:pos0:ms0; print=48538B web=48538B identical=True.
- §1.1 SVG audit (in `gates/gates-pt.json`): off-palette={} gold=False stroked_rects=0 VOL.7=11(core 11) paper_fills=8 footer_dot=0.
- 8-card visual check (cards P1–P8, `gates/qc-pt/`): **8/8 pass** —
P1 top banner / masthead / Portuguese explanation line spacing clean, no
collision; no overflow, overlap or footer intrusion on any page.

## TO-FILL 4 items (core KIT, kept verbatim — fill before printing, never invent)

- T1 SPOTY: shortlist revealed Mon 2026-12-07; winner announced Sun
2026-12-13 evening. P1 box "THE WINNER — TO BE FILLED IN" (shortlist
names + winner). Portuguese box: "O vencedor será preenchido antes da impressão".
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-en-pt
# under the render lock (see hidden_files/w50/render.lock.d/owner.txt),
# memory available >= 500 MB, TMPDIR under workspace scratch:
TMPDIR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-B/tmp \
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL7-en-pt.web.pdf
# text export + gates (no lock needed):
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-B/export_text_fanout.py pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-B/gates_post.py pt
```

Logs: `hidden_files/w50/scratch-en-fanout-B/` — `build-pt.log`,
`lock-wait-pt.log`, `render-pt.log`, `webpdf-pt.log`, `freeze-baseline.log`,
`gates/gates-pt.json`, `gates/freeze-diff-pt.json`,
`gates/p8-extract-pt.json`, `gates/p8-compare-pt.json`,
`gates/occlusion-pt.json`, `gates/sweep-pt.json`.

## Sync: core-en fix6 (F1) — 2026-12-05

- F1 (P8 Q126 double-correct-answer) synced from core-en fix6; source was
  already in place, verified before render (`content8.py:52`, new stem, key B,
  Portuguese gloss `a conta sobe £443` kept). Full re-render + gates this round.
- Products: print PDF 16,982,278 B (`3bb5df73…`), web PDF 1,751,356 B
  (`e32749d6…`), `.text.md` 54,093 B (`54e1afd2…`).
- Gates ALL PASS: p8 compare EXTRA_ONLY (baseline-expected), freeze repro 8/8,
  print/web text identical (48,553 B), P8 answer min 11.25pt, occlusion 0,
  boxtitle 0, spill 1 (known core-inherited P1 +10.4px `Palace. (p. 5)`,
  not fixed), F1 five-layer verify 17/17, QC cards 8/8 visual PASS.
- Detail: `SYNC-LOG.md`. Sync complete ≠ final; standalone full proofread
  still required before delivery. No re-proof assigned in this round.

## Status

- Not proofread as a standalone edition: this KIT records the fan-out
build + mechanical gates only. Standalone full proofread (one whole
round, zero findings) is still required before delivery. No insert,
no commit, no push, no Discord in this round.
