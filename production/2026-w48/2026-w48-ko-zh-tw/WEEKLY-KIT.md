# WEEKLY-KIT — 2026-W48 ko-zh-tw

- Slug: `2026-w48-ko-zh-tw` (target Korean, reader Traditional Chinese)
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in Traditional Chinese.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-ZH-TW.pdf` — 59,725,381 B,
  SHA-256 `b44250cba53f86a0fed6378a893b2a5b2aa04d0768894416a1d9eca7754bae7f`
- Web PDF: `Lucerna-VOL5-KO-ZH-TW-web.pdf` — 4,565,404 B,
  SHA-256 `a0429b7d21208e7ecfb8b31bd93be40dd46d2a382529392e3faf5f63bf5e0450`
- Text: `2026-w48-ko-zh-tw.text.md` — 36,908 B, 465 items,
  SHA-256 `5c21b25340d84c47144d90f9d2697abb2b7e28b71c36afd1faa348a94beffc80`
  (465 vs 464 for the Latin editions is an export line-wrap artifact,
  same class as ko-ru / ko-ja)
- ABSTRACT.txt: one line, Traditional Chinese, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `zh-tw-gates-fix1.log` (fan-out fix re-render 2026-11-17))

- run.py exit 0, zero overflow on the first run (run1; P8-keys ends
  2351, bottom 2540 — 189px spare, no shortening needed)
- occlusion_audit 0 flags
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to Traditional Chinese; E3/E4 keys stay
  Korean — the adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 797 —
  reader-language CJK, expected for zh-tw; eyeballed
  (freeze-diff-zh-tw.json): 306 added CJK strings, all explained by
  the Traditional Chinese map values (exact value or substring of
  one). 19 strings the diff tool lists as "unexplained" are all of
  the form `譯注｜<Korean headword>` (e.g. `譯注｜푹`) — the
  gloss-box prefix `譯注｜` joined to the first Korean headword in
  one SVG text node, exactly as core-ko does (`译注｜푹`); the
  prefix character changed (译→譯) while the headword is shared, so
  the fragment matches no single map value. None equals a removed
  core Chinese string.
- print/web text-layer word-multiset diff 0 (8/8 pages, 3076 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt; 891 spans)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: skipped for reader zh-tw (own CJK rule); self-read
  grep for 说明/练习/答案/注意/写两句/韩语/译注 returned 4 hits — all
  the word 答案, written identically in Simplified and Traditional;
  no Simplified-form residue. Simplified-only character scan: none
  (after excluding 字, shared by both scripts)
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings.

## Layout decisions (Traditional-Chinese-specific)

- Gloss prefix `譯注｜` (same form as core `译注｜`). No gloss
  tersening was needed: Traditional glosses hold the core's line
  counts on the first run (P6 공정성 gloss is 2 lines:
  "공정성 = 公平性 · 간주하다 = 視為 · 박탈되다 = 被剝奪 ·
  총동원 = 全面動員").
- 23pt-bold-olive section-head scan of all 8 pages: no overflow.
  Tightest head is P5 "이번 주 청년 숫자　本週青年數字" with
  79.3px spare; the P2 discount-calendar title
  "김장 할인 달력　泡菜折扣日曆" ends 855.2px with 105.8px spare
  (contrast ko-ja, where the same title overflowed and had to be
  shortened).
- P7 letter: Traditional Chinese disclosure (editor's example +
  postponement to VOL.6 + "歡迎來信——用韓語寫兩句話寄來！").
  No new letter invented; no email checked.
- Key terms (W47-consistent): 수능 = 高考 (abstract and body agree),
  한능검 = 韓史考試（韓國史能力檢定考試）. The word-of-the-week
  gloss is "한능검 ＝ 韓史考試（韓國史能力檢定考試）".

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0.
- **OpenCC conversion + proofread:** fresh-zh-tw.json was built by
  OpenCC s2t plus per-item proofreading. OpenCC errors fixed:
  峯→峰, 爲→爲 (8 strings + 1 item, incl. 視爲→視為). Verified in
  the built SVGs: 峯 absent; 為 (U+7232, standard Traditional)
  present; 視為 present; 視爲 (variant 爲 U+7220) absent.
- **Applier:** `apply48ko.py` zh-tw rc=0 (map 210 keys) using the
  CJK-aware leftover guard (same fix as ko-ja). Post-apply audit:
  456 CJK literals exactly allowed values, 10 substrings of allowed
  values (f-string fragments), 0 unexplained, 0 core leftovers.
- Render: lock held by the zh-cn fan-out builder at first check
  (22:37 UTC); waited in the foreground polling every 2 min, lock
  freed 22:44 UTC. Acquired 22:44 UTC (available 701MB at lock
  check, 659MB at render start, ≥500MB rule), render.py rc=0 at
  22:45, webpdf.py rc=0 at 22:46, lock released cleanly (own
  owner.txt removed first, then rmdir).
- Fonts (webpdf): Newsreader, Noto Sans/Serif CJK KR,
  UnifrakturMaguntia — 1037 distinct chars, no tofu. Note the web
  PDF uses the KR CJK fonts (the build stack's CJK fonts are the KR
  split); Traditional glyphs render correctly — verified visually
  on all 8 cards (no tofu, correct Traditional forms: 視為, 峰,
  釜山, 漢字 forms throughout).
- Known export quirk (family-wide, not zh-tw-specific): the text.md
  exporter dedupes byte-identical strings, so the P7 clinic's 4th
  Chinese gloss line ("有收音用「恩」。") — identical to the 2nd —
  is absent from the .text.md (en/nl/ru/ja show the same). The
  PDF/SVG is complete: all 4 clinic items render with both lines
  on P7, verified visually and in the SVG. Not fixed: changing the
  exporter would change every edition's export; the printed edition
  is correct.

## Fan-out fix (2026-11-17, PROOF-REPORT §2)

- D-zh-tw-1: P8 note key 71 `准考證` → `準考證`.
- D-zh-tw-2: P8 notes keys 68/73/91/100/110 `公布` → `公佈` (×5). Verified in the rendered P8 SVG: `公布` 0, `公佈` ×7 (5 fixed + keys 14/147 already `公佈`), `準考證` ×1; `峰` ×11 untouched (Taiwan standard form, adjudicated non-defect in PROOF-REPORT §6).
- Re-render (fix1): lock acquired 02:27:15Z (avail 1397MB, 10 poll rounds), render.py + webpdf.py rc=0; gates_ko.py 11/11 ALL OK (`zh-tw-gates-fix1.log`, freeze 8/8, p8 150/150 CLEAN keydiff [137,138], P8 min font 9.975pt); freeze diff added CJK re-measured 797 (was 791, +6 = the six fixed characters now differing from the zh-cn core); png_title_scan 39 groups, 0 overhanging; 8-page visual (contact sheet + P8 notes zoom) clean. text.md unchanged (P8 notes are not exported) — same SHA as before the fix.
