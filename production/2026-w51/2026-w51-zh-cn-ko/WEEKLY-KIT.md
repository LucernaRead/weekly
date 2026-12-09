# WEEKLY-KIT — 2026-w51-zh-cn-ko

Fan-out edition: target **zh-cn** (Simplified Chinese), native **ko**
(Korean reader). Slug `2026-w51-zh-cn-ko`, VOL.8, issue week
Dec 14–20, 2026. Built 2026-12-08 by the fan-out builder.
**Not FINAL** — self-proofread round 1 done; independent proofread
still required (see §7).

## §1 Spec

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-cn/`
  (round-3 FINAL, 0 issues, 2026-12-07). Core layer byte-identical:
  every removed source line in the diff contains Latin (explanation
  layer / paths); 0 removed lines were pure-Chinese target text.
  Verified by source diff + sentence check (§6).
- Translation scope: explanation layer only, English → Korean.
  292 map entries (82 from the W50 zh-cn-ko TM, 210 fresh manual),
  417 replacements. Conventions follow W50 zh-cn-ko (same pair, last
  week), taking precedence over zh-tw-ko where they differ:
  imperatives (`채우라`, `고르라`, `맞추라`); `p. N` kept as-is;
  P8 separator `— {pg}쪽 —`; `모델 답안: `; badge
  `중국어 간체 텍스트　한국어 해설 — 한국어 독자를 위한 판`; footer
  left `Lucerna　简体中文周报 VOL.8　LUCERNA — 간체 중국어 주간지`,
  right `제{n}면／전체 {total}면`; gloss prefix `참고｜`;
  `TO-FILL:` label kept, body in Korean. Photo credits stay in
  English. Chinese stems, level tags, brand `Lucerna`, acronyms
  (AI/CBA/PMGC/PGC/WCBA/Mate X8) unchanged.
- D2 fix: ported verbatim from W51 core-ko `svglib.py` into this
  edition's `svglib.py` (trailing-space runs advance by unkerned
  per-char width sum). Render-path only. D2b NOT applied — junction
  measurement (§5) shows no collapsed space.
- `render_pdf.py` BASE in this edition points at the edition dir
  (never at the core) — the core-pointing hazard in the copied file
  is neutralized.

## §2 Contents

8 pages, 150 exercises: A2 60 / B1 64 / B2 26; by page
10/18/18/18/18/18/12/38; MCQ 49 (A16/B19/C14) + 完形单选 11,
完成句子 69, 词汇配对 20, 写作 1 (Q150, model 132 chars).
P1 复联5 (Avengers 5, Dec 16 mainland premiere) · P2 冰雪大世界
(Harbin, opening imminent) + AI手机 · P3 中餐申遗 (Dec 1, Xiamen)
+ 星光大赏 (Dec 20, Haikou) · P4 雪橇世界杯 (Yanqing) + CBA一周七赛日
+ 电竞总决赛 · P5 考研初试 (Dec 19–20, 347万人) · P6 深读：考研人数
三连降后回升 (bar chart 2023–2027) · P7 词语：十大流行语 + 易错诊所
+ 读者园地 (editor's example letter 小林 + disclosure; no real letter
arrived) + 本周金句 + 下期预告 VOL.9 · P8 本周大测验 + 全部答案
(150 keys, every key with a Korean note).

## §3 TO-FILL (inherited from the core — do NOT invent)

1. P3: Star Awards Dec 20 evening results (winners + red-carpet
   highlights). Korean: `TO-FILL: 스타 시상식 결과, 인쇄 전에 채워
   넣는다. 지어내지 말 것.`
2. P4: PMGC/PGC champions + Chinese teams' final standings (finals
   end Dec 13). Korean: `TO-FILL: PMGC/PGC 우승자, 인쇄 전에 채워
   넣는다.`
3. P5: post-考研初试 reactions (exam ends Dec 20). Korean:
   `TO-FILL: 시험 후 반응, 인쇄 전에 채워 넣는다. 지어내지 말 것.`
4. Harbin Ice and Snow World exact opening date still TBC as of
   Dec 7 (official line only: 预计12月中旬); P1/P2 wording keeps it
   as “opening imminent”.

W50 promises, zh-cn family (all honoured in the core): 考研初试考完了
(P5+P6) · 冰雪大世界开园了吗？ (P2, opening imminent, exact date
unannounced) · 冬至快到了 — teaser only (solstice Tue Dec 22 is VOL.9
week) · 你们的来信和第8版最佳作文 — no real letter arrived; P7 prints
the editor's example letter + disclosure, promise carried to VOL.9.

## §4 Build / repro commands

Tools venv: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Repo root: `/home/hatch/workspace/weekly-git`. Edition dir:
`/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko/`.
Scratch (scripts + logs):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-cn-ko-dec08/`.

```
# build SVGs (from the edition dir)
<venv>/python run.py                                   # expect TOTAL 150, 0 warnings
# registry
<venv>/python dump_reg.py                             # expect 150; by page 10/18/18/18/18/18/12/38
# gates (from repo root)
<venv>/python tools/freeze.py baseline --build . --core-svg svg --out <scratch>/freeze-baseline
<venv>/python tools/freeze.py diff --core-svg ../core-zh-cn/svg --edition-svg svg --json <scratch>/freeze-diff2.json
<venv>/python tools/p8.py extract --p8 svg/p8-ceyan.svg --total 150
<venv>/python tools/p8.py compare --core-p8 ../core-zh-cn/svg/p8-ceyan.svg --edition-p8 svg/p8-ceyan.svg --total 150
<venv>/python tools/occlusion_audit.py svg
<venv>/python tools/boxtitle_check.py . --json-dir <scratch>/boxtitle2
<venv>/python tools/spill_sweep.py . --json-dir <scratch>/spill2
# render (claim tools/render.lock.d first, atomic mkdir; release only if created)
<venv>/python render.py                                # cards + Lucerna-VOL8-zh-cn-ko.pdf
TMPDIR=<scratch> <venv>/python tools/webpdf.py svg Lucerna-VOL8-zh-cn-ko-web.pdf
<venv>/python <scratch>/export_textmd.py .             # 2026-w51-zh-cn-ko.text.md
```

## §5 Measurements (build 2, final)

- Registry: TOTAL 150; levels A2 60 / B1 64 / B2 26; by page
  10/18/18/18/18/18/12/38; model Q150 = 132 chars. Flow ends:
  P1-quiz 2491, P2-ex 2309, P3-ex 2146, P4-ex 2222, P5-ex 2113,
  P6-ex 2113, P7 col3 1598.8, P8-keys 2476 (bottom 2560). 0 warnings.
- freeze baseline: 8/8 SVGs byte-identical on rebuild; core SVGs
  unchanged (re-hashed). freeze diff rc=0 (no `--strict-cjk`):
  added CJK 3464 chars, **0 non-Hangul** (adjudicated PASS);
  added Latin strings 171 — all fragments (pinyin re-segmentation,
  acronyms CBA/PMGC/PGC/AI/DNA, brand Lucerna/LUCERNA, level tags,
  `p. N` refs, P8 key prefixes `N. X — `, `TO-FILL:`, `VOL.9`,
  `Token`, `China Haul`); no untranslated English sentence remains.
- p8 extract: 150/150 noted. p8 compare: CLEAN, missing=[] ,
  extra_count=0, keydiff=[].
- occlusion: selftest OK, **0 flags**. boxtitle: 56 titles, 876 body
  lines, **0 DEFECT**, 0 OBSERVE. spill: 36 boxes, 157 candidates,
  **0 SPILL**, 157 OBSERVE (adjudicated non-spill).
- Three-way key check: (a) registry vs core 150/150
  (page/level/type/key); notes differ on 149/150 (the 150th is the
  digits-only note `474 − 347 = 127.`, correctly unchanged);
  (b) printed keys in the PDF answers block 150/150;
  (c) key-in-article 68/69 — Q112 `中式DNA觉醒` occurs 0× in the
  core's own text (see §8.1); (d) all 784 pure-Chinese core sentences
  checked: 11 absent, all explained (1 badge furniture + 10 fragments
  of the four translated P7 mixed paras, Chinese terms preserved
  inline in the Korean text).
- PDF text layer: print vs web `pdftotext` byte-identical
  (46,199 B raw; 84,809 B layout on build 1, re-verified identical on
  build 2). 8 pages, 1462.5×2025 pts, both PDFs.
- P8 true last-line baseline (PDF span origins, NOT flow cursor):
  **1892.8 pt = 2523.7 px** (flow cursor 2475.7 px); 36.3 px above
  the 2560 px bottom. Min font: **9.98 pt** (all pages; P8 9.975 pt),
  identical to the core.
- D2 junctions: 221 measured on the rendered cards; ink gaps 4–10 px
  everywhere except 1 at 0 px — p2 band y=168 `AI → 휴대폰`, a
  measurement artifact (dark band background reads as ink); visually
  confirmed a normal space (crop in scratch). No D2b needed.
- Cards: all 8 viewed (build 1); P6 + P8 re-viewed after build 2.
  No overflow, overlap, truncation, orphan, wrong image, or footer
  intrusion. P7 attribution lines in-column, tight to quotes.
  P4 luge caption verified at zoom: `2010年温哥华冬奥会` (correct).
- Render lock: build 1 claimed 2026-12-08T19:28:18Z, released
  19:32:13Z; build 2 claimed 19:52:55Z, released 19:53:57Z.
  (Lock queue was busy — sibling builders rotating; waited, never
  touched another holder's lock.)

## §6 Files (final, build 2)

| file | bytes | sha256 |
|---|---|---|
| `Lucerna-VOL8-zh-cn-ko.pdf` (print) | 26,436,516 | `42400f71d19f146130736473d19fa98208d059754ea9079d627f000675ad9809` |
| `Lucerna-VOL8-zh-cn-ko-web.pdf` (web) | 3,137,158 | `fa41338e4a40c314a025813e88905e5f89c8d93e4b7f025b49512ef4b302a412` |
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `8d7506830d99286121efc4c5e04bc528dfca3bc965b1b078a2ead9ef870472c5` |
| `ABSTRACT.txt` (Korean, 1 line) | 328 | `ea67f0fe78c0118eb8e0c18779e6ac41aafcfde72dae3c86f98a2623c12d5460` |

Core SHAs (for reference): print `Lucerna-VOL8.pdf` 21,614,646 B
`937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90`;
web `Lucerna-VOL8-web.pdf` 2,698,510 B
`630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273`.
Build-2 SVG hashes: p1 `327bd580…`, p2 `5e1771a6…`, p3 `21b3686c…`,
p4 `2c1951a2…`, p5 `4ba6ddc9…`, p6 `ac8283e7…`, p7 `c222390e…`,
p8 `c8fde661…` (full hashes in `run-build2.log` / scratch).

## §7 Proofread record

- Core: round-3 FINAL, 0 issues (2026-12-07, independent).
- This edition: self-proofread round 1, 2026-12-08
  (`proofread-round1-self.md`). 4 fixes applied → build 2, all gates
  re-run green. **Not FINAL** — independent proofread required.
- FIX-LOG.md: D2 port + 4 round-1 fixes.

## §8 Items needing coordinator adjudication

1. **Q112 key not derivable from the printed issue** (core
   property): key `中式DNA觉醒` occurs 0× in the core's own text;
   the P7 articles name only 9 of the 10 buzzwords. A reader needs
   the external 《咬文嚼字》 list. Core round 3 FINAL; not changed
   here. Decide core-side whether to add the tenth term to a P7 para.
2. **Core P6 chart-title English gloss “(millions)” is wrong**
   (values are in 万人 units; 474 = 474만). This edition's Korean
   title uses the correct unit (만 명). The core gloss itself needs a
   core-side fix, affecting all editions that copy it.
3. TO-FILL items (§3) remain open, as in the core.

## §9 Notes

- Stale core copies moved to scratch (`core-copy-backup/`):
  core `proofread-round1/2/3.md`, core `.text.md`, core
  `Lucerna-VOL8.pdf` / `Lucerna-VOL8-web.pdf`, core `WEEKLY-KIT.md` /
  `FIX-LOG.md` / `ABSTRACT.txt` (the last three overwritten by this
  edition's own versions). Nothing deleted.
- `dump_reg.py` lives in the edition dir (registry dump helper).
- No git operations, no publishing, no Discord in this build.
