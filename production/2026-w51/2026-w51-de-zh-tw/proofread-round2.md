# Proofread round 2 (independent) — 2026-w51-de-zh-tw

**Verdict: NOT FINAL — 3 issues.**

German core + Traditional Chinese explanations. 8 pages, 150 exercises,
刊期 2026-12-14–2026-12-20, VOL.8. Independent round-2 proofreader,
2026-12-09. Builder round 1 (FINAL, 0 issues) and the coordinator brief
were used only as a checklist of claims to re-verify; every finding
below is from my own re-reading of the rendered print PDF / web PDF /
cards and my own re-runs of the shared tools. I did **not** take the
builder's "162 NEW sides read in full" on trust: I read all 162 map
entries myself, ran my own Simplified-leftover scan (OpenCC dictionary,
3,883 Simplified-only chars), and checked Taiwan usage item by item.

## Issues (3) — all in the Taiwan derivation layer; all fixable in a fix round

### Issue 1 — P8 answer 40 note uses the mainland transliteration of Dresden
- **Location:** P8 answers, key 40; `2026-w51-de-zh-tw.text.md` line 1281;
  source `content34.py` line 118 (answer note for ex. 40).
- **Original:** `40. [A2] 選擇題 — A (紐倫堡和德累斯頓)`
- **Problem:** 德累斯頓 is the mainland (中國大陸) name for Dresden.
  Taiwan usage is 德勒斯登 — Wikipedia's regional-name table for Dresden
  lists 中國大陸 德累斯顿 / 臺灣 德勒斯登 (redirect: 德勒斯登 →
  德累斯顿). This is a glyph-only conversion of the de-zh-cn note
  (纽伦堡和德累斯顿 → 紐倫堡和德累斯頓); the wording was never switched
  to Taiwan usage. 紐倫堡 is correct Taiwan usage and stays.
- **Fix:** change the note to `紐倫堡和德勒斯登` (content34.py, re-render,
  re-export text.md). The German stem ("Welche Märkte haben bis
  Heiligabend 14 Uhr geöffnet? A. Nürnberg und Dresden …") is core text
  and does not change.

### Issue 2 — ABSTRACT.txt uses the mainland name for Sachsen-Anhalt
- **Location:** `ABSTRACT.txt` (single line; also quoted verbatim in
  `WEEKLY-KIT.md` line 203, which the fix round should update to match).
- **Original:** `…護理改革與薩克森-安哈爾特州選舉、…`
- **Problem:** 薩克森-安哈爾特州 is the mainland form (mainland:
  萨克森-安哈尔特州). Taiwan usage is 薩克森-安哈特邦 — e.g. the Taiwan
  Judicial Yuan's official translation of the German Federal
  Constitutional Court decision uses 薩克森-安哈特邦 throughout. The
  tw ABSTRACT is a straight glyph conversion of the de-zh-cn ABSTRACT
  (萨克森-安哈尔特州 → 薩克森-安哈爾特州); both the transliteration
  (安哈爾特, mainland) and the administrative term (州, mainland;
  Taiwan uses 邦 for a German Bundesland) are mainland forms. The
  ABSTRACT was converted separately from the 162-entry map, so it
  escaped the map review entirely.
- **Fix:** change to `薩克森-安哈特邦選舉`. (ABSTRACT.txt is not rendered
  into the PDFs, so only ABSTRACT.txt — and the KIT quote — change; the
  edition must be re-shipped with the corrected ABSTRACT.)

### Issue 3 — Chinese is set in the Simplified (SC) CJK fonts, not TC
- **Location:** all 8 pages; every CJK-bearing SVG text element;
  embedded in both PDFs.
- **Evidence:** `pdffonts` on the print PDF lists only
  `NotoSerifCJKsc-*` / `NotoSansCJKsc-*` (no TC font anywhere); all 8
  SVGs name `font-family="Noto Serif CJK SC"` / `"Noto Sans CJK SC"`,
  none names a TC family. Root cause in the shared build library
  (`svglib.py` lines 52, 76–77 hardcode `"Noto Serif CJK SC"` /
  `"Noto Sans CJK SC"`; `_sc_index` selects the face whose name ends
  "SC", i.e. TTC index 2; nothing switches to TC index 3 for zh-tw
  builds). The brief requires 中文須用 Noto Serif TC; SOP §1.1 font
  table says CJK fonts are chosen 按字形 (SC/TC/JP/KR).
- **Visible effect (measured, not assumed):** rendering the same
  characters with the SC (index 2) vs TC (index 3) faces of the system
  Noto Serif/Sans CJK TTCs gives different glyphs for characters that
  occur in this edition — 過 ×4, 還 ×6, 啟 ×1, 別 ×1 in the text
  (e.g. 超過半數的選票, 還是假樹, 鐵路啟用新時刻表, 級別相符). The
  edition therefore prints those characters in mainland-standard glyph
  shapes, not Taiwan-standard ones. (寫, 學, 直, 裡 render identically
  in SC/TC, so they are unaffected.)
- **Fix:** switch the zh-tw build's CJK font selection to the TC faces
  (TTC index 3, `Noto Serif CJK TC` / `Noto Sans CJK TC`) and re-render
  the whole edition. Note this is a shared-library defect, not a
  one-edition typo: the W51 en-zh-tw print PDF embeds SC fonts too
  (checked). The coordinator should decide whether the fix lands in
  this edition's `svglib.py` copy only or in the shared tool; either
  way this edition must be re-rendered with TC fonts and re-proofread
  from scratch.
- **Not counted as a separate issue:** no Chinese text is set in
  Newsreader (the brief's other font requirement holds).

## Derivation verification (the hard job — done independently)

- **SHAs re-verified:** text `2a1234c3…` 48,125 B; print `9327d1da…`
  8,554,212 B; web `e65b81e8…` 724,196 B; ABSTRACT `67235264…` 306 B —
  all as briefed. SVG hashes match the builder's
  `svg-sha256-edition.txt` after my verify.py re-run (unchanged).
- **Simplified-leftover scan (full, not the probe):** built the
  Simplified-only set from OpenCC's `STCharacters.txt` (3,883 chars)
  and scanned the whole `.text.md`, all six build sources, and
  ABSTRACT.txt: **0 Simplified-only characters**. `verify.py`'s
  SIMP_PROBE also `{}`. The one `数` in `bslib4.py` is inside a code
  comment (line 19, "P8 concession (SOP §1.1 …"), not rendered text.
- **Taiwan usage, item by item over the 162 map entries:** read every
  NEW side in `map.json` (162 entries, 244 replacements). All pass
  except Issue 1 (德累斯頓, 1 occurrence). Everything else is genuine
  Taiwan usage: 週 (not 周), 裡/為/著/啟/眾/鐘/發布/只有/想像/洩露,
  每週一期, 本週數據, 5小時20分鐘, 熱紅酒, 最高限價, 杯子退還的押金,
  強制平倉, 年度回顧, 上屆冠軍, 飛鏢, 半程冠軍, 手球歐錦賽,
  結果尚未出爐, 不去申領, 截至發稿時, 護理問題仍懸而未決,
  被動語態/可分動詞/反義詞/複數/第三人稱, 繁體中文講解. No mainland
  vocabulary (視頻/軟件/網絡/信息/質量/水平/激活/打印/鼠標/搜索/通過/
  屏幕/程序/概率, etc.) occurs anywhere in the edition. Note the 162
  map covers only the 6 build sources — ABSTRACT.txt (Issue 2) and the
  font selection (Issue 3) were outside it.
- **Diff vs de-zh-cn sibling:** CJK-stripped diff of the two `.text.md`
  files differs in **only the 2 header lines** (slug / Simplified vs
  Traditional reader-language names). No German, Latin, digit, or
  punctuation difference anywhere else. The German core layer is
  therefore identical to the FINAL sibling, which was itself verified
  against core-de.
- **Other place names checked:** 紐倫堡, 漢堡, 慕尼黑, 斯圖加特,
  法蘭克福, 科隆, 萊比錫, 多特蒙德, 沙爾克, 勒沃庫森, 弗萊堡,
  霍芬海姆, 奧格斯堡, 不萊梅, 柏林 — all correct Taiwan forms.
  (Kattowitz / Bratislava / London / Washington appear only in German
  text, so no Chinese transliteration is involved.)

## Full proofread (all green except the 3 issues above)

- **Read the full `.text.md` (1,502 lines, all 8 pages + all 150
  answers).** German spelling/agreement/conjugation/punctuation clean;
  every Chinese gloss checked against the German text (glossed words
  really occur; no fact beyond the core); all 8 Sätze der Woche quotes
  verified verbatim against the cited articles.
- **All 150 answers recomputed** against stems, articles, tables and
  charts. Spot-checks: P1 keys 1–10 (20 Dec, 18 Dec, Leipzig–Dortmund,
  5:2, 42, 1. Januar 2027); P2 arithmetic 2×25=50, 2×33=66, 2×17=34,
  2×22=44, 10+50%=15; MD12 goal sum 1+4+4+2+2+3+3+1+7=27, table sums
  to the same 27; Bitcoin 58,900→40,800 = −30.7% ≈ "rund 31 Prozent";
  P6 393−131=262, 393=3×131; AfD 39 of 83, 39+3=42; Advent 2026 =
  26 days (29.11–24.12); comparatives 56–59; passive 109–112, 139;
  cloze 113–120 and dialogue 145–149 verb forms; matching 25–28,
  52–55, 141–144. Numbering continuous 1–150 (script-checked);
  MUSTER hand/machine-counted 100 words, every dated claim in it
  matches the issue.
- **Dates/weekdays re-verified with `date -d` (Europe/Berlin):** all 21
  pairs correct (29 Nov Sun, 1 Dec Tue, 2 Dec Wed, 4 Dec Fri, 5 Dec
  Sat, 6 Dec Sun, 7 Dec Mon, 8 Dec Tue, 9 Dec Wed, 10 Dec Thu,
  11 Dec Fri, 13 Dec Sun, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu,
  18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 21 Dec Mon, 23 Dec Wed,
  24 Dec Thu; also 1 Jan 2027 Fri, 4 Jan 2027 Mon). Solstice
  re-checked externally: 20:50 UTC = 21:50 CET, Monday 21 December
  2026 (NRC Canada seasons table; USNO via multiple sources) — the
  paper's "Montag, 21. Dezember, 21:50 Uhr" is correct.
- **Cross-references:** "(Seite 3/4/6)", "詳見第3版", "詳見第3版和第7版",
  "答案見第8版", Sätze der Woche page/level tags, TOC S.2–S.8 — all
  point at the right pages.
- **Visual — all 8 cards viewed at full size:** no overflow, overlap,
  footer pressure, or struck-through/overflowed/truncated Chinese on
  any page. All 5 images present with correct captions and credits
  (Adventskranz PHILIP János CC0; Weihnachtsmarkt 1930 Wilhelm Ritter
  PD; Kopfball DVIDS PD; Lesesaal Carol M. Highsmith PD; Fußball 1905
  PD). P8 answers floor 9.75pt (verify.py).
- **ABSTRACT.txt:** Traditional Chinese, accurate (topics, VOL.8,
  A2–B2, 150 exercises, 繁體中文講解), single line, no ASCII double
  quotes — content correct except Issue 2.

## Mechanical gates (re-run independently, all green)

- `tools/p8.py compare` (core-de P8 vs edition P8, total 150):
  **CLEAN** — core 150 noted, edition 150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `tools/occlusion_audit.py` (edition svg, --core core-de svg):
  selftest OK (all 6 planted classes fired, clean controls silent);
  **0 flags**; core 0 flags; NEW vs core 0. Exit 0. (Note: `--selftest`
  means "selftest only" — the first invocation with that flag audited
  nothing; the real audit was re-run without it.)
- `tools/freeze.py diff` (core-de svg vs edition svg): added CJK
  **1,793** chars, added Latin **203** strings — exactly the builder's
  numbers. Spot-check adjudication: added-CJK set (394 distinct chars)
  contains **zero** Simplified-only characters; added Latin strings are
  German headwords quoted inside Chinese glosses ("der X: " fragments),
  "VOL.8" furniture, and re-flowed fragments of the same P8 answer keys
  (no new German article text); removed strings are German
  furniture/instructions and the core's German P8 note fragments — no
  article text, stem, or key removed. (The P8 added-CJK set contains
  累/斯/頓 — Issue 1's 德累斯頓, rendered in the answers block.)
- `verify.py` re-run in the edition dir: **rc=0**; TOTAL 150, numbering
  continuous, MUSTER 100 words (both counts), P8 floor 9.75pt, registry
  freeze vs core 150/150, chart math verified, SIMP probe `{}`.
  SVGs byte-identical after the run (hashes match the builder's
  `svg-sha256-edition.txt`).
- `pdftotext` print vs web: byte-identical in default mode AND
  `-layout` mode (45,941 / 101,556 B).
- `pdfimages -list` on the shipped web PDF: 5/5 jpeg (DCTDecode).
- Render diff web-vs-slim (pdftoppm 100 dpi, mean abs diff / 255,
  unslimmed original from the builder's scratch `web-orig-flate.pdf`
  vs shipped slim web PDF): p1 0.000261, p2 0.000000, p3 0.000098,
  p4 0.000154, p5 0.000000, p6 0.000000, p7 0.000057, p8 0.000063 —
  worst **0.000261 ≤ 0.0005 gate** (web-vs-slim, per the brief; the
  print-vs-slim gap is the webpdf downscale, not the slim step).

## Observations (not blocking, previously adjudicated — recorded, no fix)

1. **P8 "46." label orphaned at the bottom of column 1;** key text opens
   column 2 ("Nach der Wintersonnenwende werden die Tage länger.
   (werden + 形容詞…)"). Confirmed in the SVG (x=472.3, y=2545.14)
   and visually on the P8 card. All 150 keys present, correct, in
   order (`p8.py compare` CLEAN); continuation immediately adjacent.
   Same flow-break class as the donor de-en's orphaned "45." and the
   sibling's identical "46.". Shared answers-flow layout behaviour.
2. **Item 128 key splits across columns** ("128. B (2." at the bottom
   of column 3, y=2551.96 / "Dezember)" at the top of column 4).
   Confirmed in the SVG and on the P8 card; readable, continuation
   immediately adjacent. Same disposition as (1).
3. **Ex. 57/58 compare kickoff times of fixtures not printed elsewhere
   in the issue** ("Dortmund gegen Augsburg", "Hamburg gegen
   Schalke"). Confirmed: the P4 results table and the rest of the issue
   print no kickoff time for either fixture (only Leipzig–Dortmund
   18:30 on P1 and Hoffenheim–Bayern 17:30 preview on P4).
   Core-verbatim — stems and key parentheticals (57. später,
   18.30 > 15.30; 58. früher, Hamburg–Schalke vor Topspiel) are
   identical in core-de and the de-en donor, answers internally
   consistent. Not fixable in a fan-out; recorded, not blocking (same
   adjudication as the de-zh-cn round 2).
4. **P1/P7 lead wording "Deutschland ist nach zwei Siegen in der
   Hauptrunde"** vs P4 "beide Vorrundenspiele … Die Hauptrunde beginnt
   am Freitag, dem 11. Dezember". Already adjudicated in core-de
   round 5 (round 4 O1): compressed but parseable ("ist in der
   Hauptrunde nach zwei Siegen" — reached the main round after two
   group wins); P4 disambiguates; the sentence is one of the 8 Sätze
   der Woche, verbatim-checked. I agree — not manufactured into a
   defect. Core-verbatim, not a fan-out issue.

## Verdict

**Verdict: NOT FINAL — 3 issues.**

1. P8 answer 40 note: 德累斯頓 → 德勒斯登 (`content34.py`).
2. ABSTRACT.txt: 薩克森-安哈爾特州 → 薩克森-安哈特邦.
3. Chinese set in Noto CJK SC fonts instead of TC (`svglib.py`
   hardcodes SC); 過×4 / 還×6 / 啟×1 / 別×1 render in mainland
   glyph forms — switch the zh-tw build to the TC faces and re-render.

Fix round: apply the three fixes, re-render the whole edition
(new SHAs), and run a fresh full proofread round from scratch per
SOP §8. Nothing else in the edition needs changing; I modified no
file other than this report.
