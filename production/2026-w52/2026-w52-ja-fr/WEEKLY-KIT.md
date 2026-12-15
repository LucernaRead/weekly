# WEEKLY-KIT — W52 ja-fr (VOL.9)

## Spec

- Target: Japanese (`ja`); reader native: French (`fr`). Issue week
  2026-12-21–2026-12-27, VOL.9. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  Compléter 50, Choix multiple 51, Associer 12, Former une phrase 8,
  Vrai ou faux ? 11, Texte à trous 13, Traduire 4, Rédaction 1).
- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`
  FINAL round 4. Core four SHA re-verified 2026-12-14 at start and at
  end (unchanged): text `2350bdcd…aa81c` 38,325 B; print
  `26867896…8bf2` 916,947 B; web `74f12d2b…736d` 1,732,763 B;
  ABSTRACT `6552c768…3b87` 357 B.
- Japanese core text frozen byte-identical; explanation layer
  (Simplified Chinese in core) rewritten natively in French.
  Masthead pairing badge 日本語版 VOL.9 retained; footer
  `Lucerna　HEBDOMADAIRE JAPONAIS VOL.9　Texte en japonais　Explications en français`;
  page line `Page {n} sur 8`; gloss prefix `Note — `; P8 separators
  `— Page {N} —` (W51 ja-fr furniture pattern).
- Fonts: Japanese core → Noto Serif/Sans CJK JP face; French layer →
  Newsreader (Latin). SC face disabled in `svglib.py` reader-layer
  routing (no Simplified-Chinese glyph forms). pdffonts (print and
  web): JP faces + Newsreader + UnifrakturMaguntia only, no SC.
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and W51 ja-fr precedent (Japanese section names).
- French notes quote Japanese terms in original form where the term
  is the point (e.g. 仕事納め, りくりゅう, 稲葉浩志, grammar
  particles は/で/です/ます); deadline semantics rendered with
  `au plus tard` (までに), first-time/sequence facts kept exact
  (7 débuts au Kōhaku; 42 groupes 21+21 plus 2 numéros spéciaux;
  programme libre des femmes le 26, des hommes le 27).

## TO-FILL (printed bridges, 5, byte-identical to core)

1. P1 M-1 champion name/result — after Dec 20 final.
2. P3 紅白 song list — when NHK announces.
3. P4 figure-skating champions — after Dec 26/27.
4. P4 高校駅伝 champion schools — after Dec 20.
5. P4 天皇杯 quarter-final results — after Dec 23.

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ja-fr`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-fr`
(map.json / map_pairs.py / fr_list.py / apply_map.py / fix1.py /
render_locked.sh + gate logs).

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT WRAPS.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim, owner.txt, 2 s tight poll, claimed after 136 polls,
   MemAvailable 1,970 MB ≥ 500, released own lock only):
   `render.py` → `cards/*.png` 1950×2700 (4× supersample, D2 fix) +
   raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
3. Print: `tools/jpeg_passthrough.py <raw> <edition> <scratch>/print-jpeg.pdf`
   then `tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9-ja-fr.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL9-ja-fr.web.pdf --quality 80` (q85 not needed).
5. Text: `textmd.py . 2026-w52-ja-fr 2026-w52-ja-fr.text.md
   'Lucerna Hebdomadaire japonais VOL.9 — M-1グランプリ新王者・今年の漢字「嵐」・全日本フィギュア'`
   (exported from source literals, not PDF).

## Measurements / gates (2026-12-14)

- Print PDF 707,484 B (<1 MB); web PDF 1,353,622 B; text.md 38,949 B;
  ABSTRACT.txt 555 B (French single line, no ASCII double quotes).
- pdftotext print vs web byte-identical, 53,421 B each (>0); 8 pages
  both.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000076,
  max page 0.000213 (≤0.0005, no q85 needed). Print
  passthrough+font-dedup diff mean 0.000162, max page 0.000522
  (font-dedup hinting class; text identical, cards visually clean).
- freeze.py baseline 8/8 SVGs byte-identical; freeze diff
  --strict-cjk: added CJK = 62, all adjudicated — 7 × U+3000
  ideographic space (French furniture separators) + 55 Japanese
  kana/kanji quoted in original form inside French P8 notes
  (りくりゅう, ゆず湯, 敗者復活, 稲葉浩志, particles は/で/です,
  etc.); zero Simplified-Chinese characters added. Latin added
  431 strings (the French layer).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (P8 E-section translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (after fix1:
  P1 word-of-week note shortened, 1 LINEX cleared).
- boxtitle_check: 35 titles, 453 body lines, 0 DEFECT (after fix1:
  3 French box titles shortened).
- spill_sweep: 0 SPILL (118 OBSERVE).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=5,
  VOL.9=10, VOL.8=0.
- P8 answer max baseline y=2530.35 (SVG), answer min font 13.3 px.
- All 8 cards visually inspected + enlarged junction crops (P1 gloss,
  P7 error clinic, P8 answers): no overflow/overlap/footer
  intrusion; CJK↔Latin junctions space-separated, no glyph overlap
  or space collapse.

## SHA-256

- `2026-w52-ja-fr.text.md` 38,949 B
  `884432bc21b0da2b181427fce1c274d348741c4d424273e95396d8a2fb90ba19`
- `Lucerna-VOL9-ja-fr.pdf` 707,484 B
  `d0b53daf4bb92108237ac5a2a7b8634d6bed1d422d6fefda8d4429d4cef61204`
- `Lucerna-VOL9-ja-fr.web.pdf` 1,353,622 B
  `fcbf5fe83c77a921cc152aebe1644c85e6e0fd9c83ab513337f03b14ac6d2bab`
- `ABSTRACT.txt` 555 B
  `3cdef166bc5b3b09c108a5d2a988d871936d0c96bd975cd88724945cdece5b80`

## Proofread record

Builder self-proofread round 1 complete (full French layer + all 150
keys/notes + dates/weekdays + 8 cards + junction crops), zero
remaining issues after fix1; see `proofread-round1.md`. Not
self-certified FINAL — a fresh full independent round is required
before FINAL (SOP §8).
