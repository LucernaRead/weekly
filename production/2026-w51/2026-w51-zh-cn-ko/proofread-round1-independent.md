# Proofread round 1 (independent) — 2026-w51-zh-cn-ko · Method C font fix

Verdict: FINAL — 0 issues.

- Edition: `2026-w51-zh-cn-ko` (core zh-cn / reader ko), Method C, LAST Method C edition (21/21).
- Proofreader: independent round 1, 2026-12-11 UTC. Every check below was re-run
  from scratch in `hidden_files/w51/scratch-proofread-r1-zh-cn-ko-dec11/`
  (census, gates, pixel check, eye check, rebuild). FIX5-LOG.md was read
  LAST, after all findings were formed. No edition file was edited; no
  commit, no push, weekly-direct untouched.
- Render lock claimed (`owner-proofread-r1-zh-cn-ko.txt`) before the rebuild
  and released after; memory gate AVAILABLE 1,079–2,080 MB ≥ 500 MB at each
  render step (free never used, no caches dropped). Installed SVGs/PDFs
  re-verified byte-identical after all work (sha256sum -c 8/8 OK).

## 1. SHA re-verification (installed files, all match expected values)

| file | bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-cn-ko.pdf` (print, slimmed) | 9,632,728 | `817c5be9e22b0a155abd7f1dba7170544110cd0f047e574175ec0bbaa7e91916` |
| `Lucerna-VOL8-zh-cn-ko-web.pdf` (web, slimmed) | 1,848,700 | `677d8fc8c739a9839b46c74efaef1354637c8ef959f948dd5f88be7801f6bf9a` |
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `88686a6b6fd812828e4c40685e266289f8a29b9b1626a5faff236cd1feb4a128` (unchanged from published) |
| `ABSTRACT.txt` | 328 | `dfee8aee83c3cd9d104474dfc9b426781f71c393c3a18f73ca28457e3d9627cd` (unchanged) |

Installed vs published-pristine diff: exactly the 7 fix source files
(`bslib4.py`, `svglib.py`, `content12/34/56/7/8.py`) + the 2 rebuilt PDFs
+ `FIX5-LOG.md` + p7/p8 SVGs + p7/p8 cards. SVG family counts: p7 KR
serif ×1 + sans ×2, p8 KR serif ×3; p1–p6 SVGs byte-identical to published.

## 2. Census re-run (own run, `census.py` on a fresh pristine copy)

- TOTAL 6,961 Han = published print PDF Han count exactly (independently
  counted with PyMuPDF: published print 6,961, installed print 6,961,
  installed web 6,961, proof slim web 6,961).
- CORE 6,954 occ / 744 distinct; READER 7 occ / 6 distinct
  (是×2, 句×1, 股×1, 座×1, 不×1, 而×1). Overlap 6 chars
  (不句座是而股), 150 core occ / 7 reader occ. My `census.json` is
  identical to the proof's `census.json` (key-by-key equal).
- Reader distinct in the KR–SC differing set: 座, 股 — 2 occ. Visible
  defect is only those 2 glyph instances. KR_FORM empty.
- Sweep's 7 (第 案 叫 影 版 没 售) confirmed artifacts from my own run:
  第/案/版 from `答案见第8版` (Chinese piece of Korean headers,
  `content12.py:155,245`, `content34.py:71,210` — CORE); 叫/影/没/售
  from the Chinese definition sentence
  `电影还没上映，先买票，叫预售。` (`content12.py:122` — CORE).
  Not chased. Reader locations confirmed in installed sources: P8 key
  note 103 `유행어에는 句를 쓰고, 股나 座를 쓰지 않는다。`
  (`content7.py:23`); P7 wcn `틀: 不是 … 而是 …` (`content7.py:81`).
- Probes on installed code: `probe_svglib.py` 0 failures (234 ok;
  `_sc_index` == 2, `_ko_index` == 1 on all 4 TTCs, `_IDX` serif == 2
  core SC; routing 63 differing chars, 252 checks, 0 mismatches);
  `test_helpers.py` 0 failures (32 cases; KR_FORM 0, SC_TERMS 56).

## 3. Font evidence

- `pdffonts` installed print AND web: SC + KO faces only, **0 TC, 0 JP**.
  Exactly 3 KR faces in print (`NotoSerifCJKkr-Regular` ×2,
  `NotoSansCJKkr-Regular` ×1). Published print: 0 KR faces.
- Pixel check on the installed slimmed print (own run, same 4 rows):
  座 serif core → SC (n=3, 0/3 KR wins), 座 serif reader → KR (n=1, 1/1),
  股 serif core → SC (n=1, 0/1), 股 serif reader → KR (n=1, 1/1);
  published reads SC in every row. Same char reads SC in core and KR in
  reader, same family. All 4 rows decisive.

## 4. Gate set (all re-run by me)

- Rebuild from installed sources in my scratch (OUT/BASE repointed,
  harness-only): `run.py` **TOTAL 150, 0 overflow, 0 warnings**
  (A2 60 / B1 64 / B2 26; by page 1:10, 2–6:18, 7:12, 8:38; 单选 49 /
  完形单选 11 / 完成句子 69 / 写作 1 / 词汇配对 20; writing model
  chars 132). Rebuilt SVGs byte-identical to installed 8/8; rebuilt
  cards byte-identical to installed 8/8; rebuilt FAT print
  26,589,601 B, SHA `bbc3e1cd…` — byte-identical to the proof's FAT print.
- Freeze baseline (core-zh-cn): **8/8 byte-identical**; core SVGs unchanged.
- Freeze diff (core → edition): added CJK 3,464 occ / 373 distinct —
  **all Hangul, 0 added Han** (verified per-char from the JSON).
  Added Latin 171 (unexpected 171) — reader-layer Latin + pinyin
  fragments split by re-wrap, same class as proof; `--strict-latin`
  correctly not used on a core-vs-edition diff.
- P8: extract edition 150/150, core 150/150; `p8.py compare` **CLEAN**
  (missing/extra/uncertain/keydiff all empty). Three-way: (a) registry
  vs core 150/150; (b) registry vs printed keys 150/150 (Q150 printed
  key '✓' by design); (c) noted set edition 150/150, core 150/150.
- Occlusion: **0 flags** (selftest OK). Boxtitle: 56 titles, 876 body
  lines, **0 DEFECT, 0 OBSERVE, 0 marginal**. Spill: 36 boxes,
  157 candidates, **0 SPILL** (157 OBSERVE).
- Text multiset identity (PyMuPDF, per page, all 8 pages): FAT print vs
  published, slim print vs published, slim web vs published, FAT print
  vs raw web, slim print vs slim web — **all 0 diff. PASS.**
- Render diffs (PyMuPDF, 100 DPI): FAT print vs published max 0.000004
  (p7 0.000004, p8 0.000001, p1–p6 0.000000); slim web vs published max
  0.000004; FAT print-vs-web parity **exactly equal** to the published
  build's own parity on all 8 pages (0.001090 / 0.000559 / 0.000191 /
  0.000137 / 0.000275 / 0.000002 / 0.000141 / 0.000190).
- Line scan: **1,090/1,090 lines, 0 mismatched — PASS**, zero
  adjudications needed. New families: Noto Serif CJK KR ×4, Noto Sans
  CJK KR ×2 elements.
- Kinsoku, two independent passes: (1) installed SVGs — 15 candidates;
  (2) published SVGs — the identical 15 candidates, **0 new**.
  All 15 are pre-existing published layout (13 '·' option/gloss
  separators, 1 p1 line-start '》', 1 p6 line-start '%'); the fix
  introduced no new line break. Not findings.

## 5. Independent adjudications of the known items

- (a) Line scan 1,090/1,090, 0 mismatched — confirmed from my own run;
  zero adjudications needed. Not a finding.
- (b) Kinsoku 15 candidates — verified all 15 exist verbatim in the
  published SVGs (pass 2, diff of candidate sets identical); 0 new.
  Not a finding.
- (c) Slimmed print 9,632,728 B, far over the 1,000,000 B soft target —
  size confirmed as reported; per the standing coordinator decision the
  print PDF is excluded from the commit and this is accepted as-is.
  Not a finding.
- (d) Slim print vs published max render diff 0.000570 on p1, above the
  0.0005 web gate value — I localized this myself with photo-rect
  masking (PyMuPDF image rects, 100 DPI): p1 outside-photo mean
  **0.000000**, max 0.000, 0 pixels >0.02 outside photos; p2 likewise
  0.000000 outside. The entire diff sits inside photo rects (p1
  inside-photo mean 0.005233). On p7/p8 the outside-photo diff is
  172 / 122 pixels >0.02 — and it is **byte-for-byte the same set as
  in the FAT print** (p7 FAT outside 172 px, p8 FAT outside 122 px),
  i.e. the KR face-switch glyphs themselves, present before slimming;
  slimming adds zero outside-photo difference. p6 (no photos) is
  0.000000 as control. This is JPEG q80 + A4×150 downscale effect on
  photos, not text degradation. **Not a finding** — stated from my own
  measurement. (Minor wording note: FIX5-LOG describes the p7/p8
  outside-photo pixels as photo-edge antialiasing; my measurement
  shows they are the face-switch glyph pixels, identical in FAT and
  slim. Same verdict, sharper localization.)
- (e) Web PDF SHA differs from the proof reference by 2 bytes
  (installed slim 1,848,700 vs proof slim 1,848,702; raw 3,163,217 vs
  3,163,219) — I verified content identity myself: installed slim web
  vs proof slim web — text multiset diff **0**, render diff **0.000000
  on all 8 pages**; my own third rebuild (raw 3,163,216 B, slim
  1,848,699 B) is also text- and render-identical to both. Font-level:
  all 34 CJK font buffers byte-identical; the 23 differing buffers are
  all Newsreader/Unifraktur TrueType subsets, same byte length, with
  cmap equal, glyph order equal, numGlyphs equal, and only
  `head.modified` timestamps + derived `checkSumAdjustment` differing
  (e.g. DQTKQL: modified 3879842517 vs 3879841551). Three independent
  builds → three SHAs/sizes, identical content: the SHA variance is a
  fontTools rebuild-timestamp artifact, not a content difference.
  **Not a finding** — stated from my own measurement. (Count note: I
  count 23 differing font buffers by name in both the slim-web and
  raw-web comparisons; FIX5-LOG says 24 FontFile2 streams. Same
  mechanism, same verdict; the 1-count difference is a stream-counting
  difference, not a content difference.)

## 6. Dedup eye check (pdftoppm, 200 dpi — not PyMuPDF)

- p1, p5, p7 installed slim print vs published print, viewed myself at
  full-page scale: identical glyphs, layout, and line breaks; no
  clipping, overlap, or visible degradation. Text is crisp in both;
  the installed photos are slightly softer (the known JPEG q80
  downscale), with no visible JPEG damage.
- P8 key-103 close-up (installed vs published, same crop): the note
  line `103. C — 유행어에는 句를 쓰고, 股나 座를 쓰지 않는다。` is
  intact in both, at identical coordinates, no reflow, no clipping.
  The 座/股 face switch is visible only at glyph scale (see pixel
  check §3).

## 7. Content (full text.md re-read; prior fixes intact)

- text.md SHA unchanged from published (`88686a6b…`), so the fix
  introduced no content change; the only content-adjacent change is
  the font face on 7 reader Han. No regression.
- Weekdays verified with `date` (Asia/Shanghai): 12/1 Tue, 12/14 Mon,
  12/15 Tue, 12/16 Wed, 12/17 Thu, 12/18 Fri, 12/19 Sat, 12/20 Sun,
  12/31 Thu — all match the text.
- Key facts verified against fresh external sources (search, 2026-12-11):
  复联5 Dec 16 China, 2 days before North America (Dec 18), presales
  opened Dec 4, passed ¥100M by 21:06 Dec 5; 复联4 44.06亿 cumulative
  (42.5亿 original + 1.57亿 Sept 2026 re-release), 3rd on the all-time
  chart at its 2019 run; 2027考研 347万, Dec 19–20, 教育部 Nov 13,
  广东 19.05万, series 474/438/388/343/347, +4万, 三连降合计减131万;
  中餐申遗 Dec 1 Xiamen, 21st session, official name verbatim,
  46 total (41+3+2), 82 sub-items, two prior failed attempts;
  冰雪大世界 28th, 1.25M m², 400,000 m³, >1,000 structures, ~100
  slides, ¥328, notice Dec 4, presale 09:00 Dec 6, valid Dec 24+,
  opening date still unannounced, 400 m slide, Frozen zone;
  2026十大流行语 Dec 1 《咬文嚼字》, exact order 词元/手搓/××友好型/
  新大众××/夯爆了/不烧心/中国购物开箱/大结果/一人公司/中式DNA觉醒,
  5 AI-related, 画地为牢落选; 雪橇世界杯 Dec 14–20 延庆 雪游龙 per
  the Beijing municipal announcement (FIL race days Dec 19–20 within
  that event window); 星光大赏 Dec 20 海口, 星光周 Dec 5–20 across
  杭州/北京/海口, 140+ artists, 刘诗诗 first attendance;
  PMGC Grand Finals Dec 11–13 Istanbul, $3M pool, PGC same venue.
  Arithmetic checked: 474−343=131, 474−347=127, 347−343=4, 4/343≈1.2%,
  41+3+2=46, 347−335=12.
- Not independently re-verified (pre-existing published content, out of
  fix scope, no regression possible — text.md byte-identical): CBA
  day-by-day fixtures, PGC $1.5M pool and qualifying teams, 麦芒50
  specs, Mate X8 price, 采冰节/亚布力/雪乡 dates, 短池世锦赛 dates,
  贺岁档 totals. The known TO-FILL boxes (esports results Dec 13,
  考研 reactions, 星光大赏 results) remain as published placeholders,
  to be filled by correction commits when results land — pre-existing,
  not fix-related.

## Issues

None. 0 issues.

## Scratch

`hidden_files/w51/scratch-proofread-r1-zh-cn-ko-dec11/` — census re-run
(`census-r1.log`, `census.json`), gate scripts and logs
(`line_scan-r1.log`, `kinsoku-r1.log`, `kinsoku-pub-r1.log`,
`run-r1.log`, `freeze-baseline-r1.log`, `freeze-diff-r1.json`,
`p8-*-r1.json`, `three_way_check` output, `occlusion-r1.log`,
`boxtitle-r1.log`, `spill-r1.log`, `render-r1.log`, `webpdf-r1.log`,
`text_identity-r1.log`, `render_diff-r1.log`,
`photo-localize-r1.log`, `web-sha-r1.log`, `web-font-compare-r1.log`,
`web-font-bytes-r1.log`, `pixel_check-slim-r1.log`,
`probe_svglib-r1.log`, `test_helpers-r1.log`), rebuild outputs
(`build/`, `fat-print.pdf`, `raw-web.pdf`, `slim-web-r1.pdf`,
`slim-print-r1.pdf`, `cards-r1/`), eye renders (`eye/`).
Proof scratch and fix scratch untouched.
