# WEEKLY KIT — W51 ko-nl (target ko, native nl), VOL.8, issue week 2026-12-14 – 2026-12-20

**Status:** fan-out built, rendered, all gates green; self-proofread round 1
done (see `proofread-round1-self.md`). **Not FINAL** — independent proofread
follows. No git operations, no publish (per brief; parent handles those).

Core: `production/2026-w51/core-ko/` (round-3 FINAL, 0 issues). This edition
is a fan-out: Korean core layer byte-identical, Dutch explanation layer only.
Core contents, trend sources, and image licences: see the core's
`WEEKLY-KIT.md` — not duplicated here.

## 1. 规格

- Same spec as core (SOP §1.1): 1950×2700, newsprint `#fbfaf6`,
  book-green `#37402f`, olive `#46581f`; Noto Serif CJK KR (Korean),
  Newsreader (Latin); masthead `Lucerna` (UnifrakturMaguntia).
- Masthead: `Lucerna　KOREAANS WEEKBLAD VOL.8　Teksten in het Koreaans　Uitleg
  in het Nederlands`; page line `Pagina {n} van 8`; footer `Lucerna
  KOREAANS WEEKBLAD VOL.8　Teksten in het Koreaans　Uitleg in het Nederlands`.
- Print `Lucerna-VOL8.pdf`, web `Lucerna-VOL8-web.pdf` (same names as
  core/ko-en, per brief §13).
- 8 pages, TOTAL 150 exercises: A2 50 / B1 73 / B2 27; by page
  10/18/18/18/18/18/12/38; by type invullen 48 / meerkeuze 52 / combineren 16 /
  omzetten 4 / Zinnen bouwen 8 / juist of onjuist 4 / gatentekst 13 /
  Vertalen 4 / Schrijven 1; model text 151 chars.
- D2 fix (trailing-space run advance in `svglib.py`, already in core) carried
  by the copy and re-verified after re-render: P3 `DDP, 보신각` and P5
  `'Afterglow', 김지웅의` both show the space in the rendered cards.

## 2. 翻译范围 (explanation layer only, Dutch)

232 map entries (`scratch-fanout-ko-nl-dec08/map.json`); old strings + counts
verified identical to ko-en's map (0 mismatches). Dutch conventions follow
W50 ko-nl (verified by grep): gloss prefix `Uitleg — `; REG types lowercase
(`meerkeuze/invullen/combineren/gatentekst/zinnen bouwen/omzetten/juist of
onjuist/vertaling/schrijven`); instructions `Invullen/Zinnen bouwen/
Herschrijven/Vertalen/Schrijven`; `Woorden en toelichting` / `Woord en
betekenis`; `Antwoorden op pagina 8`; `Zie pagina N`; `Modeltekst in deel H
op deze pagina (` + ` tekens)`; `Elke opgave heeft een korte Nederlandse
toelichting　✓ markeert de modeltekst`; `Antwoorden — per pagina gerangschikt;
zoek je nummer`; `De zinnen van de week (letterlijk uit de artikelen)`;
`Foutenkliniek`; `Volgende week (VOL.9)`. Dutch decimal comma (48,2; 1.000;
110,4; $121,6 miljard).

- Q137–139 registry keys are Dutch model answers (KO→NL translation
  exercise); Q140 stem Dutch, key stays Korean; Q150 key
  `(开放题，范文如下)` FROZEN (not in map), same as ko-en.
- Match-note left sides are Hangul (fix 0, see FIX-LOG.md): `'두번째 시그널'`,
  `영화 두 편`, `동지`, `FC서울`, `이동경`, `김태군`, `승강 2차전`.
- Box titles kept short (ko-en convention): P1 `Week in cijfers`, P6
  `Economiecijfers` (fix 3 — literal translations overflowed their boxes).
- P7 teaching paragraphs, example letter, model text: Korean core unchanged;
  only the Dutch glosses/translations around them are translated.
- Curation note: from the fresh core copy I removed core's
  `proofread-round1/2/3.md`, `FIX-LOG.md`, and the stale
  `2026-w51-ko-zh-cn.text.md` (zh-cn export, not this edition's). ko-en left
  its zh-cn export in place; I removed mine. No other files deleted.

## 3. TO-FILL

1. **Relegation playoff result (Dec 9 / Dec 12)** — P4 box carries the honest
   Korean placeholder line `승강 플레이오프 결과는 인쇄 시점에 채워요`
   (visible in print text; no literal `TO-FILL` marker anywhere in this
   edition — literal TO-FILL count is 0 in SVG text, print/web text layers,
   and `.text.md`). Fill the result + winner at print time.
2. **VOL.9 carry-overs** (not TO-FILL for this issue): SBS Gayo Daejeon
   results, Christmas, Dongji Dec 22, genuine reader letters / best P8 writing
   (P7 prints the editor's example letter + disclosure; promise carried to
   VOL.9, per W50 promises).

## 4. 构建命令与门禁输出 (final build = build 3, 2026-12-08)

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # SVG 生成 (~4-7 min)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 锁下串行渲染 (render_driver.sh, tools/render.lock.d)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w51-ko-nl 2026-w51-ko-nl.text.md "Lucerna Koreaans weekblad VOL.8 — LG-cyberaanval · griep · The Second Signal"
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w51/core-ko --core-svg production/2026-w51/core-ko/svg --out <scratch>/freeze-baseline --json <scratch>/freeze-baseline.json
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w51/core-ko/svg --edition-svg production/2026-w51/2026-w51-ko-nl/svg --json <scratch>/freeze-diff2.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w51/2026-w51-ko-nl/svg/p8-siheom.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w51/core-ko/svg/p8-siheom.svg --edition-p8 production/2026-w51/2026-w51-ko-nl/svg/p8-siheom.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w51/2026-w51-ko-nl/svg
tools/venv/bin/python tools/spill_sweep.py production/2026-w51/2026-w51-ko-nl
tools/venv/bin/python tools/boxtitle_check.py production/2026-w51/2026-w51-ko-nl
```

- `run.py` (build 3): **0** FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150;
  A2 50 / B1 73 / B2 27; pages 10/18/18/18/18/18/12/38; model chars 151;
  P7 col3 ends 1776.32, teaser ends 2518.32; P8-keys flow ends y=2516
  (bottom 2540). ALL DONE.
- `freeze.py baseline` (core reproduction): **8/8** SVG byte-identical;
  core SVGs unchanged by the run. Hashes: p1-pyoji `4e7d08a03c43cd75`,
  p2-saenghwal `f5cf1c3c2c1bddb9`, p3-munhwa `cbecb01837d50171`,
  p4-seupocheu `be58f05faf13ba1e`, p5-cheongnyeon `2f6c09f4b6779949`,
  p6-gipi `b9587b1add706ce9`, p7-mal `c93ea30aab69b5f3`, p8-siheom
  `383464e8d6210b96`.
- `freeze.py diff`: rc=0; **added CJK 24, all P8, all Hangul** — the 7
  match-note left sides from fix 0 (`두번째 시그널`, `영화 두 편`, `동지`,
  `FC서울`, `이동경`, `김태군`, `승강 2차전`; same 24-char count as ko-en's
  precedent). P1–P7 added CJK 0. Added Latin strings 443 (Dutch explanation
  layer; `--strict-latin` N/A for core-vs-edition). Removed strings are the
  Chinese explanation layer + layout re-splits. Core text frozen.
- `p8.py extract`: **150/150**, numbering 1–150 continuous.
- `p8.py compare`: **CLEAN** (missing=[], extra_count=0, uncertain=[],
  keydiff=[137, 138, 139] — Dutch model answers, informational per tool docs;
  Q140 key stays Korean, Q150 frozen).
- `occlusion_audit.py`: selftest OK; **0 flags** (build 2 had 8 — fixed in
  fix 3, see FIX-LOG.md).
- `spill_sweep.py`: **0 SPILL**, 407 OBSERVE (build 2 had 2 SPILL — fixed
  in fix 3).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE (build 2 had 2 DEFECT —
  fixed in fix 3).
- `checks_ko_nl.py` (own check script, adapted from ko-en): rc=0 — gloss
  fails 0; P7 phrases 8/8 verbatim; orphan issues 0; dates verified
  (12-14 Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat,
  12-20 Sun, 12-06 Sun, 12-07 Mon, 12-03 Thu, 12-02 Wed, 12-04 Fri,
  12-22 Tue, 12-24 Thu, 12-25 Fri, 12-09 Wed, 12-11 Fri, 12-31 Thu).
- `three_way_check.py`: (a) registry keys vs core: **147/150**, diff exactly
  [137, 138, 139]; (b) printed keys in PDF answers block: **149/149**
  (excl. Q150, prints `150. ✓ …` by design); (c) key-in-article: 1 miss —
  Q42 key `1000`, a check artifact: the article writes the fee as `1,000원`
  (`.text.md` lines 351/385), and the core carries the identical key +
  article text, so the core misses it identically. Not a defect.
- `check_core.py`: rc=0 (quotes Korean, unchanged).
- `check_gloss.py`: N/A for a Dutch edition (checks Chinese glosses);
  gloss coverage is via `checks_ko_nl.py` above.
- print/web PDF text layers (PyMuPDF): byte-identical, **49,914 bytes** each,
  SHA-256 `3dfdb3ce17dcf490531a2386e19ce3df01c80f039240bafb116e96ae32a64af6`;
  pdftotext `-layout` also byte-identical, 108,261 bytes each. TO-FILL
  literal 0 in both (Korean placeholder line instead, see §3).
- P8 min font **9.975pt** (floor 9.75pt, PyMuPDF on print PDF).
- P8 true last-line baseline (MEASURED, not flow cursor): PDF p8 Q150 answer
  span origin y=**1874.91pt**; SVG last key line y=**2499.88** (×0.75 =
  1874.91, matches). Flow end y=2516 is the trailing `— 제8면 —` separator
  (2516.68), not an answer line. Footer text at 1968.0pt — 93pt clear.
- Text export: `2026-w51-ko-nl.text.md`, 1,130 lines, **40,424 bytes**,
  SHA-256 `5b149cefbc8b1ade14632560f6a662148b8626395d6c0008f8797584e17e7031`;
  re-export byte-identical; 555 items, pages 1–8. CJK residue: Hangul 9,183
  (Korean core content); Han characters only `中` 1× (P7 clinic note,
  intended); U+3000 0. Old strings 0×, new strings 1× each (fix 2/3
  verification). The `.text.md` ends at the answers header by exporter
  design (same as ko-en: the answer list lives in the PDF/SVG only); the
  `Slug: 2026-w51-ko-nl` provenance line is the same ko-family export
  format as ko-en.
- ABSTRACT.txt: 431 bytes, single line, no ASCII double quotes; contains
  masthead, target language name, A2–B2, 150 exercises, real topics only.

## 5. Build history

- **build 1** (dump_reg run): TOTAL 150, counts match core; P8-keys FLOW
  OVERFLOW (2569/2540), P7 teaser 2626.88. → fix 1 (FIX-LOG.md).
- **build 2**: P7 fixed (teaser 2518.32); P8 still 2569. → fix 2 (simulator
  reproduced 2569.23 exactly, drove 16 trims to simulated 2515.8).
- **build 2 gates**: occlusion 8 flags, spill 2 SPILL, boxtitle 2 DEFECT
  (all Dutch-too-long regressions; core is 0/0/0). → fix 3.
- **build 3** (final): 0 overflow; all gates green (see §4). Rendered under
  lock 2026-12-08 21:22:48–21:32:32Z (render.py rc=0, webpdf.py rc=0; memory
  available 1032 MB at claim; waited behind ko-es then ko-zh-tw renders;
  lock released immediately after; next holder fanout-ko-en-dec08).
- Print PDF unslimmed (53.7 MB, as core/ko-en — no `jpeg_passthrough.py`
  slimming for this edition, per the ko-en procedure).

## 6. 自校记录 (builder self-check, SOP §8)

See `proofread-round1-self.md` — full read-through of the exported text
(1,130 lines), SVG text checks, visual check of all 8 rendered cards,
D2 boundary re-check, P7 attributions in-column. No findings that block;
items needing a coordinator decision are listed in §7 and in the final
report to the parent.

## 7. 需裁决的事 (for the coordinator — NOT decided here)

1. The 7 Hangul match-note left sides (fix 0) diverge from the core print —
   same choice as ko-en, flagged for the record.
2. The stale `2026-w51-ko-zh-cn.text.md` + core proofread files were removed
   from this copy (ko-en left its zh-cn export in place).
3. 16 P8 answer notes were shortened for fit (fix 2, listed in FIX-LOG.md);
   no Korean content changed, but the Dutch notes are terser than the
   first-draft translations.
4. Box titles shortened for fit (fix 3): `Week in cijfers`,
   `Economiecijfers`; calendar strip shortened (`Dongji in Unhyeongung`,
   `eindejaarsvooruitblik eindigt` without `de`).
5. Q42 three-way (c) miss is a check artifact (`1,000원` vs key `1000`),
   identical in core — no action, recorded here.

## 8. 最终文件 (2026-12-08 21:32 UTC, build 3 rendered)

- Print `Lucerna-VOL8.pdf`: 53,658,812 bytes,
  SHA-256 `549559a50fc729d2e929c47e701450f4469eeb64ef2e6543fb442aef3dd2ea6f`.
- Web `Lucerna-VOL8-web.pdf`: 2,264,743 bytes,
  SHA-256 `250a384b35635632782511cd9ea8dff8af4feeebb75d816cc7ca6b3285a356a6`.
- Text `2026-w51-ko-nl.text.md`: 40,424 bytes, 1,130 lines,
  SHA-256 `5b149cefbc8b1ade14632560f6a662148b8626395d6c0008f8797584e17e7031`.
- ABSTRACT.txt: 431 bytes, single line, no ASCII double quotes,
  SHA-256 `3d8bbba1d1dfd3efe6afe03aba34aabfb53b7ace7c39194411f1964ee0bd484e`.
- SVG hashes (build 3): p1-pyoji
  `4a86273a66aef6cd489d8a1ca35b63d6ead87dc93491d080c18ced889bc03853`,
  p2-saenghwal
  `022cbe0db009ca925fc234b3f3a4829b5bd7f570a21bad505446112bc90f8a87`,
  p3-munhwa
  `effff8f817e5cda49362aab9ac00dd4dbea64a2412722b4dba6d623093fe106d`,
  p4-seupocheu
  `3d5f50759b6794ceeb6e46c812ddb6f601cf49692364679804ac6d8f3126c971`,
  p5-cheongnyeon
  `50fcf6ae9599de6ee747a326fb217093bf37492275ab94873d0812aa9a859ef4`,
  p6-gipi
  `20cdb4ff1a2a29b33a574e4e82f0ed98f82671be09d33a56671c727802e5bab4`,
  p7-mal
  `41b930188b9aed95e224e601c199c9a6c8596864db743b07a4dcffd382877d42`,
  p8-siheom
  `0ac4092627add7a80c3921a5d622c7d8406c022355aa17f85af4b0a234bad1a6`.
- Cards (rendered PNGs, `cards/`): p1 1,494,235; p2 1,128,972; p3 1,215,418;
  p4 1,006,671; p5 1,075,926; p6 988,015; p7 1,221,831; p8 1,423,258 bytes.
- Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/
  scratch-fanout-ko-nl-dec08/` (`build_map_nl.py`, `map.json` 232 entries,
  `apply_map.py`, `dump_reg.py`, `checks_ko_nl.py`, `three_way_check.py`,
  `sim_p8.py`, `render_driver.sh`, `build.log`, `build2.log`, `build3.log`,
  `dump-reg2/3.log`, `freeze-baseline.json`, `freeze-diff.json`,
  `freeze-diff2.json`, `occlusion.log`, `occlusion2.log`, `spill.log`,
  `spill2.log`, `boxtitle2.log`, `fix2-trim.log`, `fix3-gates.log`,
  `sim1/2.log`, `verify-pdfs.log`, `print-layout.txt`, `web-layout.txt`,
  `export.log`, `export2.log`, `three-way.log`, `render.log`,
  `render-driver.log`, `registry.json`).
