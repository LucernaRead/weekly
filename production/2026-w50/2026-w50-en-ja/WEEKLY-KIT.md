# WEEKLY KIT — The Lucerna English Weekly VOL.7 (2026-W50) · Reader Japanese (ja)

Edition: `2026-w50-en-ja` (target English, reader Japanese). Week 7–13 December
2026. VOL.7 (from `production/volumes.json`). 8 pages, 150 exercises, levels
A2–B2. Core `production/2026-w50/core-en/` finalized before fill-in (fix5;
print SHA `d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`).

English body text, numbers, facts and answer keys are frozen from the core —
only the explanation layer was written in Japanese (glosses, notes, furniture,
answer notes, section instructions). TO-FILL items are kept verbatim.

## Deliverables

- Print PDF: `The-Lucerna-VOL7-en-ja.pdf`, 22,865,964 B, 8 pages, sha256
`098f8ad5e0af5968ae0670f4de7fe0924f46c2a75a2a9a393f79d560ee9520da`
(2026-12-05 補記：舊值 22,865,945 B，sha256
`5a41d2a2906ef8c9525173f38608a8d729e346d2fb9264c235b9984260525a21`).
- Web PDF: `The-Lucerna-VOL7-en-ja.web.pdf`, 2,049,378 B, 8 pages, sha256
`0162be818b0b2e5ae7aaaa5e27cc4c280f52afcae0e1cc8894579530247462bd`
(2026-12-05 補記：舊值 2,049,361 B，sha256
`60339ee6f5cd305a8743333014ec3c89148b9bd3632f9d81703724af80e3525b`)
(< 7 MB; print=49810B web=49810B identical=True).
- Text: `2026-w50-en-ja.text.md`, 54,582 B, 1,333 lines, sha256
`0e4fa12ed72b6e3fac5f92f69a234495354e7c9057d4e71291c26b99e88dd002`
(2026-12-05 補記：舊值 54,567 B，sha256
`fb4f6f3a253599ea47da1bb28d9e915820e4795fd6d885848db1be1ce43260c2`)
(150 exercises, Answers appendix 1–150, exported from build sources).
- Cards: `cards/` P1–P8 PNG 1950×2700, 9,794,118 B total (8 files).
- ABSTRACT.txt: Japanese, single line, no ASCII double quotes, 322 B, sha256
`e89bad4201dd76cbdc7542b924b67e5b631e78678582406807e8dfe8f6dcabff`.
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
HEAD TOO WIDE / BOX TITLE TOO WIDE): P1-headline 1773/1828; P1-countries 2264/2300; P1-quiz 2487/2560; P2-feature 875/1540; P2-ex 2231/2560; P3-main 2310/2560; P3-col3 1605/2560; P4-main 1308/2560; P4-col3 1739/2560; P5-main 1599/2560; P5-col3 1658/2560; P6-main 2472/2560; P6-col3 1258/2560; P7-main 1598/2560; P7-col3 1947/2560; P8-battery 1334/1555; P8-keys 2552/2560.
- P8 answers minimum font size: **answer-zone min=11.25pt median=11.25pt spans=378** (SOP §1.1 target 11.25pt; floor
9.75pt), measured from print-PDF spans on page 8 (answer zone) — same
method as core.
- P8 level chips vs core: core={'A2': 6, 'B1': 12, 'B2': 4} edition={'A2': 6, 'B1': 12, 'B2': 4}.

## Production history (this round)

- Fan-out-B (2026-12-01, continuation of fan-out-A): explanation layer
translated from the core string inventory (`verify_maps.py`: 204 map keys
— 50 explanation strings + 154 P8 answer notes — all real core literals,
all 136 registry notes translated, 0 frozen-role collisions; key set
identical to fan-out-A). Furniture: footer `The Lucerna　英語週刊 VOL.7　英語テキスト　日本語解説` (precedent: W50 de-ja / fr-ja furniture); gloss prefix `注 — `; page `{n} / 8 ページ`; P8 separator `— {n} ページ —`; kicker spacing 18.0 (measured to match the core kicker width ≈1725px). No established `tables.py` furniture column for native `ja`; strings follow the shipped W50 ×JA editions.
- Fixes applied (explanation layer only, core English untouched; each fix
updated the map JSON and the built file by whole-literal replacement,
then the edition was fully rebuilt):
- P8-keys ended y=2625 (65px over): 24 long P8 notes shortened
  (2035 World Cup ×2, Zootropolis 2, schools break-up, counting week,
  Poundland, Strictly semi-final, shortlist, Tom's class, disadvantaged
  pupils, energy bill, bill ×2, Poundland shops, change = 現在形,
  Household payment, 'say it…' ×4, arrive, last posting day, open
  question, SPOTY, tomorrow, watches/writes/starts = 3人称); re-run
  P8-keys 2552/2560. P8 compare EXTRA_ONLY (18 short Japanese notes print
  where the longer English ones are filtered out — adjudicated acceptance).
- P1 SEARCHES caption 'Relative interest…' ran past the page edge
  (occlusion EDGE ×1, ink to x=1965) → '相対的な関心度であり、回数は目安です。'
  (358.1px); occlusion re-run 0 flags, boxtitle 0 DEFECT, sweep 0 flags.
- `.text.md` exported from build sources (`export_text_fanout.py ja`):
54,567 B, registry cross-check vs core keydiff only [150]
(Q150 writing key "open question" translated, legitimate).

## Gates (all independently re-run this round on the final artifacts)

- `freeze.py baseline` (core self-reproduction, `freeze-baseline.log`):
**8/8 SVGs byte-identical**, shipped core SVGs unchanged.
- `freeze.py diff` core vs this edition (`gates/freeze-diff-ja.json`):
added CJK characters {'\u3000': 8, '週': 12, 'に': 60, '回': 5, '本': 14, '物': 4, 'の': 57, '生': 6, '活': 1, 'を': 43, '、': 28, '英': 21, '語': 32, 'で': 39, '刊': 9, 'テ': 10, 'キ': 9, 'ス': 22, 'ト': 25, '・': 2, '日': 41, '解': 11, '説': 9, '話': 1, '者': 4, '向': 1, 'け': 5, 'エ': 1, 'デ': 2, 'ィ': 2, 'シ': 3, 'ョ': 2, 'ン': 15, '月': 17, '（': 14, '）': 14, '優': 1, '勝': 9, 'は': 42, '印': 1, '刷': 1, '前': 3, '記': 10, '入': 39, 'さ': 10, 'れ': 46, 'ま': 45, 'す': 23, '見': 2, '出': 1, 'し': 41, '注': 18, '：': 27, '選': 11, 'ぶ': 3, 'こ': 21, 'と': 20, '；': 16, '最': 10, '終': 8, '候': 6, '補': 6, '名': 3, '。': 50, '世': 1, '界': 1, 'が': 13, '検': 3, '索': 3, 'て': 21, 'い': 32, 'る': 74, 'ナ': 2, 'ッ': 5, 'プ': 3, '下': 2, '旬': 1, 'へ': 2, '関': 2, '心': 2, 'う': 25, 'ち': 1, '変': 1, 'わ': 8, 'り': 8, '相': 1, '対': 1, '的': 1, 'な': 16, '度': 2, 'あ': 8, '正': 7, '確': 1, '数': 5, 'せ': 15, 'ん': 13, 'ペ': 25, 'ー': 43, 'ジ': 26, '読': 10, '答': 11, 'え': 32, 'び': 7, 'ょ': 21, '電': 1, '車': 1, '時': 5, '刻': 5, '表': 7, '座': 1, '場': 4, '所': 2, '朝': 1, '地': 1, '面': 1, '氷': 1, '学': 4, '期': 1, '後': 3, '何': 2, 'か': 35, '？': 2, '市': 1, '行': 2, 'き': 33, 'ダ': 4, 'ツ': 4, 'ク': 7, 'リ': 6, 'マ': 3, 'カ': 1, 'ド': 9, '送': 2, 'た': 18, 'め': 3, '文': 12, '書': 24, 'く': 4, 'だ': 6, '付': 1, '言': 15, '方': 2, 'つ': 6, '問': 2, '題': 1, '番': 2, '号': 1, '探': 1, '曜': 11, '完': 5, '成': 5, '空': 32, '欄': 33, '動': 5, '詞': 6, '約': 4, '束': 3, 'や': 1, 'ら': 7, '起': 6, '事': 9, '葉': 14, '合': 7, '売': 3, '曲': 3, '販': 1, 'イ': 5, 'タ': 2, 'ネ': 1, '再': 3, '過': 6, '去': 6, '形': 8, '誰': 2, 'ど': 1, '驚': 1, '結': 1, '末': 1, 'ラ': 10, 'グ': 5, 'ビ': 3, '点': 5, '小': 2, 'ミ': 1, 'レ': 2, '開': 6, '法': 1, '大': 3, '会': 2, 'っ': 4, '試': 1, '短': 2, 'も': 7, '一': 2, '倍': 1, 'ゲ': 1, 'ム': 6, '現': 3, '在': 3, '進': 1, '今': 3, 'パ': 3, 'フ': 2, 'ェ': 3, '社': 1, '請': 4, '求': 4, '高': 1, '価': 2, '格': 2, '払': 2, 'ば': 2, 'お': 1, '金': 6, 'ル': 3, '差': 1, '上': 5, '冬': 1, '字': 1, '限': 3, '額': 4, '票': 3, '投': 3, '人': 7, 'バ': 1, 'ワ': 1, '映': 2, '画': 2, '組': 1, '使': 3, '未': 1, '来': 1, '切': 3, '分': 7, '想': 2, '像': 2, '新': 1, '聞': 1, '自': 6, '身': 1, '覚': 1, 'ふ': 1, '次': 1, '直': 4, '手': 8, '紙': 8, '締': 1, '届': 2, '続': 1, 'ュ': 1, '編': 2, '集': 3, '部': 2, '載': 1, '街': 2, '教': 1, 'み': 3, '示': 1, '択': 1, '肢': 1, '全': 1, '発': 2, '準': 4, '決': 6, '土': 4, '般': 1, '校': 3, '休': 2, '質': 1, '先': 2, '席': 1, '霜': 1, '包': 1, 'チ': 4, 'ャ': 1, 'コ': 1, 'ア': 2, '催': 1, '立': 1, '守': 1, '光': 1, '熱': 1, '費': 1, '～': 1, 'ポ': 4, '目': 1, '標': 1, '不': 2, '利': 1, '環': 1, '境': 1, '徒': 1, 'ウ': 2, '店': 2, '舗': 1, '年': 2, 'ろ': 1, '達': 1, '受': 1, '態': 1, '称': 4, '複': 2, '杯': 1, '『': 1, 'ズ': 1, 'ピ': 1, '』': 1, '公': 1, '計': 1, '管': 1, '理': 1, '持': 1, '規': 1, '則': 1, '比': 1, '較': 1, '級': 1, '到': 1, '着': 1, '函': 1, '用': 1, '明': 1, '由': 1, 'モ': 1, '参': 1, '照': 1, '内': 1, '容': 1, '採': 1}, added Latin strings
172 — all Japanese explanation layer (furniture,
glosses, instructions, answer notes). No article text removed.
`verify_maps.py`: 0 problems.
- `p8.py extract` (`gates/p8-extract-ja.json`): noted set
**92/150**.
`p8.py compare` vs core (`gates/p8-compare-ja.json`):
**EXTRA_ONLY**,
missing=[] extra=[1, 3, 4, 6, 7, 9, 11, 14, 15, 19, 46, 47, 71, 90, 92, 95, 97, 100] keydiff=[150]
(Q150 key translated, see above).
- `occlusion_audit.py` (`gates/occlusion-ja.json`): selftest OK (6
planted classes fired, clean controls silent); **0 flags**,
core 0 flags, NEW vs core 0.
- Column-head / overflow sweep `sweep_en.py` (`gates/sweep-ja.json`,
text right edge >1890 or y>2690): **0 flags**.
- Boxtitle / cream-box true-ink check `boxtitle_check.py`: **0 DEFECT**
(all 20 box titles + body lines inside their boxes; the P1 SEARCHES
captions were shortened to fit the box — see Production history).
- Cream-box spill sweep `spill_sweep.py` (`gates/spill/2026-w50-en-ja.json`):
**1 SPILL** — P1 IN BRIEF box, "Palace. (p. 5)" +10.4px below
the box bottom; identical in core-en (same box, same text, same +10.4px).
Adjudicated: not clipped, no overlap, no regression vs core — a core-inherited
cosmetic box overflow; the fan-out must not touch frozen core English.
- Print/Web text layer: pages 8/8 posdiff=0 msdiff=0 P1:804/804:pos0:ms0 P2:870/870:pos0:ms0 P3:1013/1013:pos0:ms0 P4:834/834:pos0:ms0 P5:932/932:pos0:ms0 P6:1047/1047:pos0:ms0 P7:828/828:pos0:ms0 P8:1692/1692:pos0:ms0; print=49810B web=49810B identical=True.
- §1.1 SVG audit (in `gates/gates-ja.json`): off-palette={} gold=False stroked_rects=0 VOL.7=11(core 11) paper_fills=8 footer_dot=0.
- 8-card visual check (cards P1–P8, `gates/qc-ja/`): **8/8 pass** —
P1 top banner / masthead / Japanese explanation line spacing clean, no
collision; no overflow, overlap or footer intrusion on any page.

## TO-FILL 4 items (core KIT, kept verbatim — fill before printing, never invent)

- T1 SPOTY: shortlist revealed Mon 2026-12-07; winner announced Sun
2026-12-13 evening. P1 box "THE WINNER — TO BE FILLED IN" (shortlist
names + winner). Japanese box: "優勝者は印刷前に記入されます".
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-en-ja
# under the render lock (see hidden_files/w50/render.lock.d/owner.txt),
# memory available >= 500 MB, TMPDIR under workspace scratch:
TMPDIR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-B/tmp \
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL7-en-ja.web.pdf
# text export + gates (no lock needed):
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-B/export_text_fanout.py ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-B/gates_post.py ja
```

Logs: `hidden_files/w50/scratch-en-fanout-B/` — `build-ja.log`,
`lock-wait-ja.log`, `render-ja.log`, `webpdf-ja.log`, `freeze-baseline.log`,
`gates/gates-ja.json`, `gates/freeze-diff-ja.json`,
`gates/p8-extract-ja.json`, `gates/p8-compare-ja.json`,
`gates/occlusion-ja.json`, `gates/sweep-ja.json`.

## Sync: core-en fix6 (F1) — 2026-12-05

- F1 (P8 Q126 double-correct-answer) synced from core-en fix6; source was
  already in place, verified before render (`content8.py:52`, new stem, key B,
  Japanese gloss `請求額：+443ポンド` kept). Full re-render + gates this round.
  Render lock held 07:11:55–07:13:02 UTC only (goals lock; tools lock never
  taken); memory ≥500 MB throughout.
- Products: print PDF 22,865,964 B (`098f8ad5…`), web PDF 2,049,378 B
  (`0162be81…`), `.text.md` 54,582 B, 1,333 lines (`0e4fa12e…`).
  Cards 9,795,691 B total. ABSTRACT.txt unchanged.
- Gates NOT all-pass — two checker artifacts, content verified correct in
  all layers (see `SYNC-LOG.md` for the full diagnosis):
  (a) `p8_compare` SHORT, missing=[150] only — the Q150 answer note is
  present in source/SVG/print/web/`.text.md`; `tools/p8.py` `_tail()` does
  not recognise the JA footer line, so the footer is swallowed into the
  last keys entry and `detect_note()` misses the trailing paren. Dec 1
  build was EXTRA_ONLY (92 noted) on the same note text. Tool fix
  (`FOOTER_RE` for the JA footer format) + re-run, or adjudication in
  the proofread round, is still open — the shared tool was not edited
  in this round.
  (b) `verify_f1` 15/17 — L3/L4 new-stem FAIL only because the stem wraps
  across two lines with the `選択肢：` label between the halves in PDF
  text extraction (offsets 1869 → 1917, in order, print and web
  identical); L1/L2/L5 pass, old stem 0× everywhere.
  Everything else green: freeze repro 8/8, print/web text identical
  (49,825 B, 8/8 pages posdiff=0 msdiff=0), P8 answer min 11.25pt,
  occlusion 0, boxtitle 0, spill 1 (known core-inherited P1 +10.4px
  `Palace. (p. 5)`, not fixed), QC cards 8/8 visual PASS.
- Detail: `SYNC-LOG.md`. Sync complete ≠ final; standalone full proofread
  still required before delivery. No re-proof assigned in this round.

## Status

- Not proofread as a standalone edition: this KIT records the fan-out
build + mechanical gates only. Standalone full proofread (one whole
round, zero findings) is still required before delivery. No insert,
no commit, no push, no Discord in this round.
