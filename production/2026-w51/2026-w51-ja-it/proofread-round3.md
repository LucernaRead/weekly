# Proofread — 2026-w51-ja-it, round 3 (self, cascade re-check)

Cascade fix agent, 2026-12-07. This round re-proofreads the edition after
the cascade re-fan-out from the FIXED core-ja (round-7 FINAL): the P1
cinema caption fix (`映画館の客席` → `映画館の外観。`) and the Kiyomizu
watermark crop (960×720 → 960×668). Round 2 (independent) was FINAL, but
it still carried the caption defect, so this is a fresh full round on the
rebuilt artifacts — not a delta-only check.

Scope: all 8 rendered cards inspected visually; both fixes verified in
the cards, the SVGs, and both PDF text layers; exercises spot-checked
against the P8 key list; weekdays re-verified with `date -d`
(Asia/Tokyo); TO-FILL count; gate suite re-run (see `FIX-LOG.md`).

## §1 The two cascade fixes — verified

### 1. P1 cinema caption

- Card P1, under the Opéra cinema photo: 「映画館の外観。『VIVANT』は、
  全国443館で公開されました。（1面）」 — the photo is the exterior
  facade (ornate arched windows, stonework), and the caption now says
  so. `客席` occurs 0× in the edition: content12.py, p1 SVG, both PDF
  text layers, and `.text.md` (line 339 now reads `映画館の外観。『`).
- CREDITS.md: `cinema-opera.jpg` — "Cinema facade (exterior), Reims,
  France".
- The caption sits under the photo with the credit line
  「写真：Renhour48 – CC0 (Wikimedia Commons)」; no overlap, no reflow
  (the caption is one line shorter than before by one character — the
  layout is otherwise byte-identical: only p1 and p3 SVGs changed).

### 2. Kiyomizu watermark

- Placed asset `assets/kiyomizu-red-house.jpg` is the cropped version:
  960×668, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  (was 960×720, `651cb3de…`). Embedded JPEG in the rebuilt
  `p3-bunka.svg` hashes to the same `4c0b0ace…`; placement unchanged
  (x=1439.5 y=200 w=422.5 h=290).
- Viewed the rendered P3 photo at 2× (full photo + bottom strip where
  the watermark was): clean red temple gate, pillars, trees, roof —
  no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no text of any kind
  in the image. The crop removed exactly the watermark band; nothing
  else is cut (roof, pillars, and the gate interior all intact).
- P3 caption unchanged: 「清水寺の朝の風景。今年の漢字の発表は、
  12月14日です。」 + credit HAGAT hOMSZE – CC0.

## §2 Cards — all 8 inspected

- **P1**: masthead, dates 12月14日（月）〜12月20日（日）, VIVANT lead,
  trend box (1–4), contents box (2面–8面), word box, quiz 7–10.
  Clean; the P1-geminids flow ends 8 px past its nominal bottom in the
  core too (adjudicated in round 1, not a defect).
- **P2**: year-end money/lottery article, notes, word boxes, 「あなたは？」
  prompt, exercises 11–28. Clean.
- **P3**: kanji/Kōhaku article, culture calendar, 「あなたは？」,
  exercises 29–46. TO-FILL ×2 (kanji, Kōhaku songs), both boxed.
  Clean.
- **P4**: ekiden/J1/table-tennis, TO-FILL ×1 (ekiden winner), exercises
  47–64. Clean. Q50 key C (1–8) matches the article
  (日本は中国に1-8で敗れ); Q63/Q64 vero/falso consistent with the
  article (China 4連覇; Japan lost the final).
- **P5**: M-1 final, microphone photo + caption, TO-FILL ×1 (M-1
  winner), exercises 65–82. Clean. Q66 A (12,663組), Q68 C
  (2027年3月19日), Q70 key 3 (12月3日準決勝), Q74 key 100 (100万
  インプレッション) all match the article.
- **P6**: BOJ deep read, VIVANT/鬼滅 chart (bars 58億円 / 55.2億円,
  labels clear of bars — bandscan ok), TO-FILL ×1 (BOJ decision),
  exercises 83–100. Clean. Q83 B (17日・18日), Q87 C (原油高と円安に
  よる物価の上振れリスク) match the article. The P6 『VIVANT』
  mid-word break fixed in core r3 is intact (paragraph now 4 lines).
- **P7**: three level columns, error clinic, kanji box, 8 golden
  sentences + Italian translations, reader letter, next-week box.
  Clean. The い-adjective clinic note reads "Unisci gli aggettivi in
  い con て." on ONE line (Fix 2 of the original build, intact).
  Col3 ends 1793.94, teaser 2553.94 — the core values.
- **P8**: test 113–150 + all 150 keys. Last printed key baseline
  y=2514.92 (SVG `<text y>` and PDF span origins agree to 0.00 px;
  guide 2560; the gate's bbox-bottom figure is 2518.4). Keys end well
  above the footer rule. Spot-checks: Q113 A （月）, Q115 A （木）,
  Q137–140 all "Vedi pag. N" (1/3/4/7, unified form — Fix 3 intact),
  Q149 A (Prego), Q150 model text 166 characters. Tokyo Tower night
  photo + caption clean.
- **TO-FILL total: 5**, all boxed and unfilled (P3 kanji, P3 Kōhaku
  songs, P4 ekiden winner, P5 M-1 winner, P6 BOJ decision).

## §3 Facts and weekdays

- Weekdays re-verified with `date -d` (Asia/Tokyo): 12月14日 Monday,
  12月17日 Thursday, 12月18日 Friday, 12月20日 Sunday, 12月23日
  Wednesday, 12月24日 Thursday, 12月31日 Thursday — all match the
  printed weekdays (月/木/金/日/水/木/木), including the P8 weekday
  keys 113–120.
- Facts were re-checked against fresh sources in round 1 (VIVANT,
  M-1, BOJ, Chiikawa — all confirmed); the cascade changed no facts,
  only the caption wording and one photo crop. The Japanese target
  content is byte-identical to the fixed core except for the caption
  line, which is itself the core's fixed line (see `FIX-LOG.md`:
  re-fan-out diff).
- Italian layer: spot-checked glosses, notes, and P8 answer notes
  (shortened forms from the original Fix 1 intact, e.g. #19 "Primo
  premio + anteriore e posteriore: 1 miliardo di yen", #21
  "Regolazione di fine anno: 30.000–60.000 yen"). No Italian text
  changed in this cascade; the freeze diff is byte-identical to the
  original build's (added CJK 23, added Latin 420).

## §4 Gates (re-run on the rebuilt edition)

Full gate suite `gates_w51_it.py`: OVERALL ALL PASS (15/15).
run.py TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 BOX TITLE TOO
WIDE; freeze repro 8/8; p8 extract 150/150, compare CLEAN,
keydiff=[137,138,139,140] (E-section stems, as before); key
distribution 64 single-letter A24/B23/C17; print/web text
byte-identical (pdftotext 52,557 B both, posdiff 0, msdiff 0); P8
answer-zone min font 9.98 pt (floor 9.75); P8 level chips A2 9 / B1 24
/ B2 2 = core; §1.1 SVG audit off-palette {}, VOL.8=10; spill 0;
occlusion 0 flags (core 0, NEW vs core 0); boxtitle 41 titles, 478
lines, 0 DEFECT; ja-core-checks PASS, KINSOKU []; bandscan
collisions ok ok.

## §5 Issues

None.

**Verdict: FINAL — 0 issues.**
