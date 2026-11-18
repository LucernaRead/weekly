# WEEKLY-KIT — 2026-W48 ko-ja

- Slug: `2026-w48-ko-ja` (target Korean, reader Japanese)
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in Japanese.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-JA.pdf` — 64,779,412 B,
  SHA-256 `da09b3c3f99187efaf786744af78e52dfe614bc70166c3ca565f554f8be39bb1`
- Web PDF: `Lucerna-VOL5-KO-JA-web.pdf` — 4,617,033 B,
  SHA-256 `3c52ffcd7d3d05401a256d0c272216fdeb7c80366220f9d5ece904a01939e959`
- Text: `2026-w48-ko-ja.text.md` — 37,731 B, 465 items,
  SHA-256 `82c786b74771a15031961af5e4cb913f90f7bf7f8dc1367402b211555ff36d43`
  (465 vs 464 for the Latin editions is an export line-wrap artifact,
  same class as ko-ru)
- ABSTRACT.txt: one line, Japanese, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `ja-gates-fix1.log` (fan-out fix re-render 2026-11-17))

- run.py exit 0, zero overflow on the first run (run1; P8-keys ends
  2351, bottom 2540 — 189px spare, no shortening needed)
- occlusion_audit 0 flags
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to Japanese; E3/E4 keys stay Korean — the
  adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 2980 —
  reader-language CJK, expected for Japanese; eyeballed
  (freeze-diff-ja.json): all 324 added CJK strings are explained by
  the Japanese map values (exact value or substring of one); none
  equals a removed core Chinese string
- print/web text-layer word-multiset diff 0 (8/8 pages, 3090 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt; 871 spans)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: skipped for reader ja (own CJK rule); self-read
  grep for 说明/练习/答案/注意/写两句/韩语/译注 = 0 matches
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings after the
  P2 title fix below (re-rendered and re-gated).

## Layout decisions (Japanese-specific)

- Gloss prefix `解説 — ` (W47 precedent). No gloss tersening was
  needed: Japanese glosses are kanji-dense and every box holds the
  core's line counts on the first run (P6 공정성 gloss is 2 lines:
  "公正性 = 公平性 · 간주하다 = みなす · 박탈되다 = 奪われる ·
  총동원 = 総動員").
- **P2 box-title overflow — found in visual inspection, fixed.**
  The title "김장 할인 달력　キムジャン割引カレンダー" measured
  992.1px end-x against the box right edge 961.0 (31.1px over; the
  tail crossed 3.1px into the next column's gutter). The occlusion
  audit did not flag it (no text-text overlap — the nearest col-3
  text starts 14px further right). Fix at the source, not in the
  render: fresh-ja.json value shortened to "김장 할인 달력　
  割引カレンダー" (dropping the redundant キムジャン — the Korean
  head already says 김장; "割引カレンダー" keeps "discount
  calendar"), map rebuilt, applier re-run, run2 zero overflows,
  title now ends 878.2px (82.8px spare). A full 23pt-bold-olive
  head scan of all 8 pages found this as the only overflowing head
  (next-tightest: P1 numbers box, 81px spare).
- P7 letter: Japanese disclosure (editor's example + postponement
  to VOL.6 + "あなたの手紙をお待ちしています — 韓国語で2文！").
  No new letter invented; no email checked.
- Key terms (W47-consistent): 수능 = 試験, D-day → Dデー, 한능검 =
  韓国史検定, 김장 = キムジャン. The word-of-the-week gloss is
  "한능검 ＝ 韓国史検定（韓国史能力検定試験）".

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0.
- **Applier fix (tool maintenance):** `apply48ko.py`'s leftover-CJK
  guard flagged ANY CJK literal as leftover core Chinese — 450
  false positives on the first ja run, since the Japanese
  explanation layer is legitimately CJK. The guard is now
  CJK-reader-aware (ja/zh-tw): a CJK literal is a problem only if
  it is exactly a core string the map replaced, or contains a CJK
  char appearing in none of the allowed new strings (map/instr/type
  values + structural news + meta + abstract). Post-apply audit of
  the ja output: 444 CJK literals exactly equal to allowed new
  values, 6 substrings of allowed values (f-string fragments), 0
  unexplained, 0 core leftovers. The fix only changes behaviour for
  ja/zh-tw; Latin/ru runs are unaffected (same blanket guard).
- Render: first render 22:20 UTC (available 697MB at lock check,
  ≥500MB rule), render.py rc=0, webpdf.py rc=0, lock released
  cleanly. Re-render after the P2 title fix 22:29 UTC (available
  1004MB), rc=0, lock released cleanly.
- Print PDF is 64.8MB vs ~58.3MB for the Latin editions — the
  Japanese CJK JP font subsets embedded by CairoSVG; web PDF is
  4.6MB (< 7MB). Not a defect.
- Fonts (webpdf): Newsreader, Noto Sans/Serif CJK KR,
  UnifrakturMaguntia — 994 distinct chars, no tofu. Note the web
  PDF uses the KR CJK fonts (the build stack's CJK fonts are the KR
  split); Japanese glyphs render correctly — verified visually on
  all 8 cards (no tofu, correct kana/kanji forms).
- Known export quirk (family-wide, not ja-specific): the text.md
  exporter dedupes byte-identical strings, so the P7 clinic's 4th
  Japanese line ("終声があるときは「은」を使う。") — identical to
  the 2nd — is absent from the .text.md (en/nl/ru show the same 2).
  The PDF/SVG is complete: all 3 lines render on P7, verified
  visually and in the SVG. Not fixed: changing the exporter would
  change every edition's export; the printed edition is correct.

## Fan-out fix (2026-11-17, PROOF-REPORT §2)

- D-ja-1: P5 prompt 敬体 → 常体 to match P2/P3 — `あなたは？試験が終わったら何をしたいですか。韓国語で2文書いて送ってください。` → `あなたは？試験が終わったら何をしたい？韓国語で2文書いて送ってね。`
- Re-render (fix1): lock acquired 02:06:29Z (avail 823MB), render.py + webpdf.py rc=0; gates_ko.py 11/11 ALL OK (`ja-gates-fix1.log`, freeze 8/8, p8 150/150 CLEAN keydiff [137,138], P8 min font 9.975pt); freeze diff added CJK re-measured 2980 (was 2985); png_title_scan 39 groups, 0 overhanging; 8-page visual (contact sheet) clean.
