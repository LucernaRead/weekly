# WEEKLY-KIT — 2026-w53-ru-ko

Target Russian, reader native Korean. Week 2026-12-28–2027-01-03,
VOL.10, 8 pages, 150 exercises. Built 2026-12-22 by the fan-out
builder; self-check complete, ready for independent proofread.
**Not published** (no insert/commit/push; index.json untouched).

## Source

- Core: `production/2026-w53/core-ru/` FINAL
  (proofread-round4-independent, whole round zero issues), read-only.
  Core four SHA re-verified at build start, match core KIT:
  - text `2026-w53-ru-core.text.md` 74,218 B
    `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
  - print `Lucerna-VOL10.pdf` 524,991 B
    `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
  - web `Lucerna-VOL10-web.pdf` 566,176 B
    `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
  - ABSTRACT 658 B
    `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`
- Excerpt seed (verbatim, from published ru-en frontmatter;
  exercises=150): «В четверг, 31 декабря, Новый год придёт
  одиннадцать раз. Сначала полночь наступит на Камчатке. Последним
  Новый год встретит Калининград.» Headline: «Одиннадцать раз
  полночь: от Камчатки до Калининграда».
- Korean-column precedent: 2026-w53-de-ko KIT + W52 ru-ko furniture.
- Images (core PD/CC0, credits retained on page): P1
  redsquare_snow.jpg, P2 rink_bolotnaya.jpg (Retired electrician,
  CC0, Wikimedia Commons), P7+P8 morozko.jpg (Ivan Bilibin 1932, PD),
  lucerna-moth.svg.

## Build / reproduce

- Edition dir = selective copy of core `*.py` + `assets/`; Korean
  layer applied by scratch map (285 entries, 469 replacements,
  two-phase count-verified; build sources edited only via exec
  Python replace with count assertions).
- `tools/venv/bin/python run.py` → 8 SVG, TOTAL 150, no FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- text.md: `ru_textmd.py . 2026-w53-ru-ko.text.md "Lucerna 러시아어
  주간지 VOL.10 · 열한 번의 자정 · 러시아어 텍스트 · 한국어 해설"
  "작문"` (72,045 B, 150 exercises, 310 blocks).
- Render under shared render lock (atomic mkdir
  `tools/render.lock.d`, owner.txt read back, own lock only,
  memory gate ≥500 MB — MemAvailable 3,106,012 kB at claim):
  `render.py` → cards + raw print (6,625,951 B) →
  `tools/jpeg_passthrough.py` (A4 150 PPI) → `tools/font_dedup.py`
  → print final; `tools/webpdf.py svg` → `tools/flate_to_jpeg.py
  --quality 80` → web final.

## Counts (registry, verified)

- Total 150; by page 10/18/18/18/18/18/12/38; levels A2 41 / B1 84 /
  B2 25; types 문장 완성하기 54, 하나 고르기 55, 짝짓기 20,
  문장 만들기 12, 다시 쓰기 4, 바꿔 말하기 4, 작문 1.
- Model text P8 H = 89 words. P8 answer min font 13 units = 9.75 pt;
  P8 keys end col 3 y=2174.89 units (footer rule 1947 pt equiv.,
  page 2025 pt; caption + image below, no intrusion).

## Files — sizes and SHA-256

- `2026-w53-ru-ko.text.md` 72,045 B
  `625de97abf99bb57077f6777076c7dbfe91b42fc1acdaa3a5ee04702dafea9d9`
- `Lucerna-VOL10-ru-ko.pdf` (print) 629,477 B
  `9df80cf49a37161628071d033c8d360cb5feabbc7076be89128333d66bf3c118`
- `Lucerna-VOL10-ru-ko.web.pdf` (web) 915,186 B
  `a74f4ad930f537f61d9e985d7ceea4000ef6ae9517bb1f589d470aa9b5192cf3`
- `ABSTRACT.txt` 534 B
  `12b05f913e787f4a52f023e42746453356f2400ac0343a5ac9cd3f39ce6fbfbf`
- Sources: bslib4.py, svglib.py, render.py, content12/34/56/7/8.py,
  run.py, dump_reg.py, check_core.py, ru_textmd.py, assets/, svg/
  (8), cards/ (8 PNG 1950×2700), proofread-round1.md, SYNC-LOG.md.

## Gates (2026-12-22, final build)

- Registry vs core: n/page/level/key identical 150/150 (appendix key
  comparison, key diffs []); only type/instr/note translated
  (#150 writing label excepted).
- check_core: GOLDEN 8, golden BAD 0, gloss fails 0, orphan
  line-starts [], same-baseline collisions 1 (core-known p1 y=1712
  'полночь' vs '»', viewed clean).
- occlusion_audit svg: 0 flags. boxtitle_check: 90 titles, 0 DEFECT /
  0 OBSERVE / 0 marginal. spill_sweep: 0 SPILL (276 OBSERVE).
- p8 compare vs core: CLEAN, missing=[], extra_count=0, keydiff=[],
  150 noted both sides.
- freeze baseline: 8/8 SVGs byte-identical on rebuild. freeze diff
  vs core: added CJK 2,734 (Korean layer incl. U+3000); added Latin
  70, all adjudicated run-split fragments at Hangul boundaries
  (byline `Lucerna ` ×6, `KHL: 12`, `VOL.11 `, answer prefixes,
  match letters a–d ×5 each, `(Wikimedia Commons)`, `H `); removed =
  Russian explanation layer + rewraps. No article/headline/stem/
  key/match left-right/TO-FILL changed. Source diff vs core (lines
  changed): bslib4 3, svglib 5, render 2, content12 74, content34
  72, content56 85, content7 45, content8 55 — explanation layer
  only.
- Seam geometry (whole book, bidirectional, true-ink bearings):
  177 letter/digit junctions, min ink gap 0.96 units (0.72 pt) at
  P8 `20 227루블`, 0 flags <0.5 pt; 3,408 space runs, min advance
  3.11 units (= font space at 13 units; P8 #80 `письма Деду`
  narrow but spaced, core mechanism); paren-space / space-paren /
  period-glued / comma-glued source patterns 0; Hangul↔Cyrillic/
  Latin adjacency in string literals 0.
- PDFs: 8 pages each, 1462.5×2025 pt; pdftotext print vs web
  byte-identical (65,786 B); TO-FILL ×10 in each; badge/footer
  `본문은 러시아어` ×10 (8 footers + masthead badge + tagline),
  badge visible on P1 card.
- pdffonts: KR faces only for CJK (Noto Serif/Sans CJK KR; no
  SC/TC/JP), Cyrillic via Noto Serif/Sans + Newsreader; emb/sub/uni
  yes/yes/yes on every font, print and web.
- Render diff (72 dpi grey, mean-abs): web raw vs q80 max 0.000356
  (≤0.0005, q80 kept; q85 candidate max 0.000010 not needed);
  print raw vs final max 0.003501 on image pages (P1 0.003248,
  P7 0.003501, P8 0.001254, P2 0.000968; text pages ≤0.000123) —
  A4-150PPI image downscale, same route as core/ru-en; text layer
  byte-identical.
- text.md internal-semantics grep: internal-process / font-style /
  placeholder / slug-week-code classes all 0 (exporter `## Page N` /
  `## Answers` headings retained, W52 ru-ko precedent). 합니다체
  count 0. ABSTRACT single line, no ASCII double quotes.
- All 8 cards viewed in full; P8 notes 1–150 full-coverage crop
  checked. No overflow/overlap/footer intrusion; KR glyph forms
  correct.

## Translation decisions

- Same boundary as ru-en: side-box bodies, articles, contents,
  TO-FILL bodies, P7 columns, golden quotes, example letters, model
  text, match lefts/rights, stems/keys stay Russian byte-identical
  (except #150 writing label); band/box titles bilingual with
  U+3000 where ru-en did; band subtitles Russian + short Korean
  appended (W52 ru-ko precedent).
- Explanation layer native Korean, 해요체 throughout. Gloss prefix
  `해설 — `; footer `Lucerna　러시아어 주간지 VOL.10　본문은
  러시아어　해설은 한국어` + `제 {n} 면 / 총 {total} 면`; badge
  `본문은 러시아어　해설은 한국어 — 한국인 독자를 위한 판`.
- Note style: definition `X = 한국어`, verb form `X → Y`, dates
  `12월 31일`, names transliterated (캄차카, 칼리닌그라드, 볼로그다,
  야로슬라블, 노보시비르스크, 하바롭스크, 모스크바, 체부라슈카);
  match notes Korean date/headword + letter; word-match keeps
  Russian headword + letter.
- svglib minimal SC→KR only; `_D5_READER` stays `cjk` (core value).

## TO-FILL ×10 (carried over verbatim, none filled)

1. P2 Vologda 3 Jan festival place/time. 2. P2 official Moscow
transport night 31 Dec–1 Jan. 3. P2 «Ледовая Москва» final ticket
prices. 4. P3 four films' box office 1–3 Jan. 5. P3 exact TV
programme 31 Dec. 6. P4 how many ran 1 Jan. 7. P4 table
participants 1 Jan. 8. P4 table scores 30 Dec + 3 Jan. 9. P4 match
scores 30 Dec + 3 Jan. 10. P5 exact Ded Moroz train stop times.
(text.md TO-FILL list byte-identical to core's.)

## Proofread record

- proofread-round1.md: builder self-check (not FINAL). Independent
  proofread pending.
