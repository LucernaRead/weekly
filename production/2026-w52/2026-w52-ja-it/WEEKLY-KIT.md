# WEEKLY-KIT — 2026-w52-ja-it (VOL.9)

Fan-out edition: target Japanese, reader Italian. Issue dates
2026-12-21–2026-12-27. Built 2026-12-14 from core-ja (takeover of a
drained builder: translation and SVGs existed, no cards/PDFs/KIT);
Japanese target text frozen, explanation layer in Italian.
Status: builder self-proofread complete, ready for independent
proofread. Not self-certified FINAL. No insert/commit/push.

## Core (verified on disk before build, FINAL round 4)

Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`

| file | bytes | sha256 |
|---|---|---|
| 2026-w52-ja-zh-cn.text.md | 38,325 | 2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c |
| Lucerna-VOL9.pdf (print) | 916,947 | 26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2 |
| Lucerna-VOL9-ja-web.pdf | 1,732,763 | 74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d |
| ABSTRACT.txt | 357 | 6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87 |

Kōhaku 紅組21組＋白組21組 = 42 acts (Q31 key A), 2 特別企画 separate.

## This edition — four deliverables

| file | bytes | sha256 |
|---|---|---|
| 2026-w52-ja-it.text.md | 38,596 | 0d589a1992ce8b91caa521c901546f302d79bb07d0d41c203d8938752b6a8994 |
| Lucerna-VOL9-JA-IT.pdf (print) | 701,230 | 223684dd7858176184ef1cda0a2b061d5e31ae1b15ab0a97095cbe4e1633856d |
| Lucerna-VOL9-JA-IT-web.pdf | 1,344,217 | be873372ceab1690503bb56bef8815ef85c4a002b4c3d5646c2e41a7ee495e50 |
| ABSTRACT.txt | 513 | 0297ea07d85d794d2da69620438b51895b2d16c2e15fecc5222c4ec79022f11c |

ABSTRACT is one Italian line, no ASCII double quotes. Print PDF under
1 MB. Both PDFs 8 pages, 1462.5 x 2025 pts.

## Contents

Headline: M-1グランプリ、新王者が決定. 150 exercises
(P1 10 / P2–P6 18 each / P7 12 / P8 38; A2 48 / B1 75 / B2 27;
completamento 50, scelta multipla 51, abbinamento 12, formare una
frase 8, vero o falso 11, cloze 13, traduzione 4, scrittura 1).
MCQ keys A17/B17/C17; two-option cloze A7/B6. P8 writing model
152 chars. P8 answers last baseline y=2515.05 (true SVG text y),
min font 13.3 px. P8 keys flow ends y=2411 (bottom 2540).

Italian furniture follows W51 ja-it: footer `Lucerna　SETTIMANALE
GIAPPONESE VOL.9　TESTI IN GIAPPONESE　SPIEGAZIONI IN ITALIANO`
(full pairing on every page incl. P1), `Pagina {n} di 8`,
`— Pagina {n} —`, gloss prefix `Nota — `, `Vedi pag. N`.
Italian numerals in the explanation layer (45.473 voti, 20,8%,
21,0975 km, 570.000 luci; thousands dot, decimal comma) while frozen
Japanese keys/articles keep core formats. までに = `entro`
(Q19, clinic, frame `Schema: per favore fai … entro …`, note 96
`4.144 rincari entro aprile 2027` = by April, not through April).
First-time: Q36 `7 gruppi al debutto`, Q31 42 gruppi 21+21.
Articulated prepositions checked (dei voti, dei lettori, degli
errori, dell'anno, con て / con ので in the clinic).

## TO-FILL (5, preserved verbatim from core; fill only from official
sources after the events, never invent)

1. P1 M-1 champion name/result — after the Dec 20 final.
2. P3 Kōhaku song list — when NHK announces.
3. P4 figure-skating champions — after Dec 26 (women) / Dec 27 (men).
4. P4 high-school ekiden men's + women's champion schools — after Dec 20.
5. P4 Emperor Cup quarter-final results — after Dec 23.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-it/`
(map.json 250 entries, apply_map.py count-verifies before writing;
fix_takeover.py 29 count-verified takeover fixes; render_takeover.py).
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ja-it/`.

1. Copy core sources/assets into the edition dir; apply map.
2. `run.py` — TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT WRAPS.
3. `textmd.py . 2026-w52-ja-it 2026-w52-ja-it.text.md "<title>"` —
   497 items, pages 1–8.
4. Render under the shared render lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (tight poll, claimed 2026-12-14T19:26:12Z, MemAvailable 1450 MB
   ≥500 MB gate, only own lock released): `render.py` (8 cards
   1950x2700, 4x supersampled + raw print PDF 11,722,963 B) →
   `tools/jpeg_passthrough.py` (9,966,483 B) → `tools/font_dedup.py`
   → print 701,230 B; `tools/webpdf.py svg <scratch>/web-raw.pdf`
   (1,829,519 B) → `tools/flate_to_jpeg.py --quality 80` → web
   1,344,217 B. Large scratch intermediates deleted after use.

## Gates (2026-12-14, takeover re-run)

- run.py TOTAL 150, zero overflow warnings; head_check PASS 0 defects.
- freeze baseline (first builder): 8/8 SVGs byte-identical, core
  unchanged. freeze diff --strict-cjk vs core: added CJK 20,
  adjudicated — Japanese core vocabulary quoted inside Italian notes
  (敗者復活, ゆず湯, 値上げ, は/です in sentence-building notes)
  + 1 ideographic space; no new target text, no Simplified Chinese.
  Added Latin strings 406 (the Italian layer). Tool exits FAIL on
  the quoted-CJK class, as in ja-en/ja-fr.
- p8.py compare: CLEAN, 150/150 noted both sides, missing/extra
  none, keydiff [137, 138, 139, 140] (Italian translation keys).
- occlusion_audit (selftest OK): 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 443 body lines, 0 DEFECT/OBSERVE/marginal.
- spill_sweep: 35 boxes, 0 SPILL (120 OBSERVE).
- ja-core-checks: golden PHRASE 1 each x8, kinsoku [], TO-FILL 5,
  VOL.9 x10, VOL.8 x0.
- pdftotext print vs web: byte-identical, 52,110 B each (>0).
- Render diff 72 dpi mean-abs: web raw vs flate q80 overall
  0.000076 (max page 0.000213) ≤0.0005, q80 kept (no q85 needed).
  Print raw vs final overall 0.000162 (max 0.000522, P8 photo
  downscale; text identical, cards visually clean).
- pdffonts: Japanese faces only (Noto Sans/Serif CJK JP) +
  Newsreader + UnifrakturMaguntia; no Simplified Chinese face in
  either PDF. SVG font families likewise JP + Newsreader only.
- Cards: 8 x 1950x2700, all viewed full-size; enlarged junction
  crops (P1 gloss/footer, P7 clinic/schema, P8 answers) show clear
  CJK↔Latin gaps, no negative-gap overlap, no footer intrusion.
- Dates/weekdays verified `date -d` Asia/Tokyo (Dec 14 Mon, 19 Sat,
  20 Sun, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 29 Tue, 31 Thu; Jan 2 Sat, 3 Sun, 4 Mon, 10 Sun).

## Sources

Inherited from core-ja (trend-ja.md / core WEEKLY-KIT.md); no new
facts introduced in the Italian layer. Images: assets/CREDITS.md
(all CC0, carried from core).
