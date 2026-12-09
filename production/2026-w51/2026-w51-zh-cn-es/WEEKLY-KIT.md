# WEEKLY-KIT — Lucerna · Simplified Chinese Weekly VOL.8 · Spanish (es) explanations

- Target language: Simplified Chinese (zh-cn); reader native language: Spanish (es); VOL.8, Issue No. 8.
- Issue week: Monday 14 December – Sunday 20 December 2026; slug week `2026-w51`; frontmatter week `2026-W51`; weekStart `2026-12-14`, weekEnd `2026-12-20`. Press time: 7 December 2026.
- Masthead: `Lucerna`. Format: 8 pages, 1950×2700, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38), levels A2 60 · B1 64 · B2 26; types 完成句子 69 · 单选 49 · 词汇配对 20 · 完形单选 11 · 写作 1. P8 answers all generated from the registry; P8 keys flow ends 2506.4/2560; P8 minimum font 13.3 px = 9.975 pt (same as core); P8 true last-line baseline (SVG text-node max y) 2537.12, identical to the core.
- Core layer byte-identical to `core-zh-cn` (round-3 FINAL, 0 issues); only the explanation layer is Spanish (es). Translation is value-keyed literal replacement (`map.json`, 288 entries, 407 replacements) — the core has no `expl.py`; the English explanation layer is inline in `content12/34/56/7/8.py` (+ `bslib4.py` footer/notes). W50 same-pair map (`2026-w50-zh-cn-es`, 572 entries, 0 conflicts) reused for 69 entries; the rest freshly translated in W50 style.
- Furniture: badge `TEXTOS EN CHINO SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL — EDICIÓN PARA HISPANOHABLANTES` (see §7 — shortened from the canonical tables.py form, which collides with the centered butterfly emblem); footer `Lucerna　SEMANARIO CHINO SIMPLIFICADO VOL.8　TEXTO EN CHINO SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL`; page line `Página {n} de {total}`; `Notes｜` → `Notas｜`; P8 separator `— PÁGINA {n} —`. `Level` kept untranslated in band subtitles (W50 precedent); photo credits `Photo: … (Wikimedia Commons)` kept untranslated (W50 precedent); dates in box rows as `16 de diciembre, miércoles`, calendar line `14–20 dic.`.
- **Self-proofread round 1 (2026-12-08, full read of the rendered product): 1 issue found and fixed** (see `proofread-round1-self.md` and `FIX-LOG.md` §F6). This is a self-proofread and does **not** certify FINAL — an independent proofread follows.

## 1. Contents

Contents identical to the core (`core-zh-cn` WEEKLY-KIT §1): P1 lead Avengers 5 (Doomsday) opens in mainland China Wed 16 December, two days ahead of North America; presale passed ¥100 million on 5 December at 21:06;贺岁档 season; P2 Harbin Ice and Snow World opening imminent (exact date TBC — official line 预计12月中旬）, AI phones (Mate X8, 8800mAh), 12+ million AI devices in 2026; P3 Chinese cuisine UNESCO intangible-heritage inscription (1 December, Xiamen; 46 projects, most in the world), Star Awards in Haikou 20 December; P4 luge World Cup in Yanqing (14–20 December, third stop) + CBA second stage (one week, seven matchdays); P5 national postgraduate entrance exam (19–20 December, 3.47 million applicants, first rise after three falls); P6 deep read of the applicant numbers (2023 peak 4.74m → 2026 3.43m → 2027 3.47m; forecasts vs actuals); P7 language (2026 top-ten buzzwords, 词元 Token No. 1; A2 words / B1 patterns / B2 snapshot; 8 golden sentences; error clinic 4 items; readers' corner with the editor's example + disclosure; VOL.9 teaser); P8 assessment (questions 113–150 + writing model 132 characters + all 150 answers with a Spanish note on each).

Facts, sources and images: see core KIT §3–§4 — not repeated here; nothing changed. Core KIT §3 measurements are stale (noted in core round 3; internal doc only).

## 2. W50 promises honoured (as in the core)

Identical to core KIT §2: (1) 考研初试考完了 — P5 + P6 (exam 19–20 December, 3.47 million applicants); (2) 冰雪大世界开园了吗？ — P2, exact opening date still TBC; (3) 冬至快到了 — teaser only (solstice Tue 22 December is VOL.9); (4) 来信和第8版最佳作文 — no real letter arrived, P7 prints the editor's example (小林） + disclosure, promise carried to VOL.9. F-MAIL rule: only letters the user sends directly count; never invent.

## 3. Build and reproduction

Build directory: `production/2026-w51/2026-w51-zh-cn-es/` (copied from core `core-zh-cn`: `*.py` + `assets/`; only the explanation strings changed via `map.json`, `svglib.py` D2 block ported from core-ko, `render.py` BASE path repointed to the edition dir; print PDF name stays `Lucerna-VOL8.pdf` per brief §13). Build and gate interpreter: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

Reproduce:

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg (run ONLY in a scratch copy; never in the edition dir)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + Lucerna-VOL8.pdf (under the shared render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8.web.pdf
```

`.text.md` exported from the build sources with the fan-out exporter (`hidden_files/w51/scratch-fanout-zh-cn-es-dec08/export_text_fanout.py`, fr-es format, header `Lucerna　SEMANARIO CHINO SIMPLIFICADO VOL.8` / `Semana del 14 al 20 de diciembre de 2026　150 ejercicios　A2–B2　Texto en chino simplificado　Explicaciones en español`): `2026-w51-zh-cn-es.text.md`, 52,597 bytes, 7,612 lines, 150 exercises.

Deliverables (final build 6, rendered 2026-12-08 23:03–23:04 UTC, lock claimed 22:49:50Z, released 23:04:52Z; `render.py` rc=0, `webpdf.py` rc=0):
- Print PDF: `Lucerna-VOL8.pdf` — 21,604,332 bytes, SHA-256 `b900e39d7070b646f935b32ed15f0166779a9a5176bb4070591740a52f7e5f3f`, 8 pages, 1462.5 × 2025 pts.
- Web PDF: `Lucerna-VOL8.web.pdf` — 2,688,481 bytes (< 7 MB), SHA-256 `0cb2a8327af93287dbfc70fbcfb0e0f0e90c583444841f46e09169f4098937c0`, 8 pages; print/web pdftotext `-raw` byte-identical (45,857 bytes each).
- `.text.md`: `2026-w51-zh-cn-es.text.md`, 52,597 bytes, SHA-256 `1af583958d033316ee0bfc4a16510a74c891d7252490c7bb0293dbdd7927b64e` (7,612 lines, answers 1–150 present).
- `ABSTRACT.txt`: one line of Spanish, no ASCII double quotes. SHA-256 `287239067700aff2547cffe2ffdc1be4c066f539d3b775f3246ffe75691a65fb`, 530 bytes.

Core SHAs (for reference, verified 2026-12-08): print `Lucerna-VOL8.pdf` `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90` (21,614,646 B); web `Lucerna-VOL8-web.pdf` `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273` (2,698,510 B); `.text.md` `c0b80c3e19b4aeb04d1791ec073f1b947522eedc8978834dca55102ca86ee52b` (46,462 B); `ABSTRACT.txt` `87f9567f32706ba6311a7d4efaacb1d53fab42051382afb71d1b0b8e1cc9c6f1` (295 B).

## 4. Gate outputs (measured, final build 6 unless noted)

- `run.py` (build 6): exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / warnings; TOTAL 150 (by page 10/18/18/18/18/18/12/38; by level A2 60 · B1 64 · B2 26). Flow ends: P1-headline 1626/1828; P1-week 2094/2300; P1-quiz 2491/2560; P2-feature 1008/1540; P2-ex 2309/2560; P3-feature 1111/1560; P3-ex 2146/2560; P4-feature 1139/1180; P4-ex 2222/2560; P5-feature 881/1560; P5-ex 2113/2560; P6-feature 971/1180; P6-ex 2113/2560; P7-a2 1148/1560; P7-b1 1177/1560; P7-b2 1147/1560; P7 col3 ends 1598.8; image ends 1812.6; teaser ends 2498.6; P8-ex 823/1300; P8-keys 2506/2560 (flow cursor; true last-line baseline 2537.12, see §3).
- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (core reproduction, `freeze-baseline6.log`).
- Freeze-diff adjudication: **PASS** — 298 pure-content literals (len ≥ 12, not in map), 0 count mismatches; digit runs identical 1211 = 1211; CJK removed exactly the furniture set (badge 简体中文正文英语讲解， footer 简体中文周报 ×8, page line 第版共版 ×8); CJK added only U+3000 ×7 (footer separator, one per page p2–p8; p1 nets 0). `freeze-diff6.log` / `adjudicate_freeze_diff.py`.
- `tools/p8.py extract --total 150`: printed notes 150/150. `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[]`).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired, clean controls silent).
- `tools/boxtitle_check.py`: **56 titles, 585 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py`: **36 boxes, 102 candidates, 0 SPILL, 102 OBSERVE** (informational only).
- `checks.py` (edition self-checks: badge, footer 8/8, `Página N de 8` all pages, P8 separators 1–8, 9 golden Spanish sentences verbatim with expected counts, forbidden-label scan, TO-FILL count = core 6): **PASS**.
- `verify_map.py` (literal-multiset check: edition literals = core literals with exactly the map substitutions applied): **PASS** (179 remaining Latin literals are code/keys/Chinese-core acronyms, as designed).
- Registry three-way check (`three_way_check.py` in scratch, run against the final build-6 print PDF): (a) registry keys vs core 150/150; (b) printed keys from print PDF `-raw` 150/150 parsed, 149/150 match, mismatch only at 150 (printed `✓ Tarea abierta` vs registry `(开放题，范文如下)` — expected, the writing label is Chinese in both); (c) key-in-article 149 checked, missing only Q112 (see §7). **THREE_WAY PASS**.
- Print vs web text layer: byte-identical (`pdftotext -raw`, 45,857 bytes each).
- P8 minimum font size: 13.3 px = 9.975 pt (same as core, ≥ 9.75 pt).
- P8 last baseline: SVG text-node max y = 2537.12 (identical to core's 2537.12); flow cursor 2506 is not the baseline.
- D2 junction spacing: 5 junction crops inspected on the rendered cards (P1 `本周日历　Esta semana`, P1 `12月14日–12月20日　14–20 dic.`, P8 masthead `测验与答案　Test y respuestas`, P8 `答案　Respuestas`, P3 `截稿前补填　TO-FILL`) — **all clean, no eaten spaces. PASS.** D2 fix (core-ko `svglib.py` block, trailing-space run advances by unkerned width) ported verbatim; `_D5_READER` stays `latin`.
- Visual check: **all 8 cards looked at on the final render** (P1 badge fix re-verified; P2, P3, P4, P5, P6, P7, P8) — no overflow, overlap, truncation, orphans, wrong image, or footer intrusion. P7 attribution line-by-line in-column. See `proofread-round1-self.md` §6.

## 5. SVG hashes (final build 6)

- `p1-touiban.svg` `f25ff58f45133fe24da167c418fe892c38c33aed5b0830dd1012ae6ee1283700`
- `p2-shenghuo.svg` `7f84b98feccf0d6552e8f774e8cc871b220210a1f43148ef2934b319c3ac1a36`
- `p3-wenhua.svg` `420874da3d018e328d6a3234b250105c78b3a5ee347c74e1fcd0423c95261421`
- `p4-tiyu.svg` `66904a5d35ae1061f53b458994a4a77876b1d971d295ad6dc43667d51e8cc429`
- `p5-qingnian.svg` `acdd1b96cd64cdf508bb94fa44987c4248bc1bbc41584e91f900da67defcd27b`
- `p6-shendu.svg` `ec341bbbf0d4bfe66acd198b87df9190c37b41a6201bd426e6029ec6cfdfde2f`
- `p7-ciyu.svg` `0489387b7e945c9bee3f1a2ba734176bf483bcffe25b3f4bf55a87fd1191596f`
- `p8-ceyan.svg` `169743a3bf1443d081f1c6c4f297efcb7a49e52af5e01024aa4b6791835d15fa`

## 6. Fix record

- **F1 — HEAD TOO WIDE ×2 (build 1 → build 2)**: P7 heads at 24 pt: A2 `Palabras nuevas` kerned 439.2 px vs 422.5 px column; B2 `Una instantánea` kerned 466.1 px → shortened to `Palabras` (351.8 px) and `Instantánea` (414.1 px kerned, 8.3 px slack); 24 pt kept uniform (23 pt shrink rejected: 0.1 px slack too tight since CairoSVG draws unkerned). Build 2: zero warnings.
- **F2 — FLOW OVERFLOW P8-keys (build 1 → build 2)**: keys ended col 3 y=2589 vs bottom 2560 (29 px over, ~2 wrapped lines); 8 P8-note shortenings re-verified to wrap to 1 line each at 13.3 pt (key lines core 153 → es 163 → back to 153). Build 2: P8-keys ends 2506.
- **F3 — 3 untranslated f-strings (build 1 → build 2)**: Python 3.12 tokenizes f-strings as FSTRING_*, the extractor missed them: `content8.py:100` glossline, `:101` Q150 note, `:122` `— Page {pg} —` → translated (`Escritura — no hay una única respuesta correcta. Sigue un modelo de {NCHARS} caracteres.`; `Tarea abierta — modelo en la sección F, arriba ({NCHARS} caracteres)`; `— Página {pg} —`).
- **F4 — P8-note time dropped (build 2 → build 3)**: shortening dropped `21:06` from the Q3/Q9 note (adjudication caught digit runs core-only `{'06': 2, '21': 2}`); restored `La preventa superó los ¥100 millones el 5 de diciembre, 21:06.` (verified 1 line for both Q3 and Q9; stems keep 21:06).
- **F5 — P1 press-time paragraph spill (build 3 → build 4)**: spill_sweep found 1 SPILL (last line `añadirán antes del cierre. Horas de Pekín.` 6.30 px below its box bottom; core 4 lines vs mine 5 at 18.5 pt) → shortened to `Cierre: 7 de diciembre. Finales de esports el 13 de diciembre; apertura del Mundo de Hielo y Nieve por confirmar — los resultados se añadirán antes del cierre. Horas de Pekín.` (verified 4 lines, all facts kept). Build 4: 0 SPILL.
- **F6 — P1 badge overlap (build 4 → build 5)**: visual check found the tables.py badge (PIL-measured 936 px, ending x≈1024) running through the centered butterfly emblem (nested svg x=927.0), hiding `ABLA` of HISPANOHABLANTES → shortened to `TEXTOS EN CHINO SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL — EDICIÓN PARA HISPANOHABLANTES` (794.9 px, ends 882.9, 44 px clear). See §7 — furniture deviation needing adjudication.
- **F7 — Untranslated `and` in Spanish prose (build 5 → build 6, found in self-proofread full read)**: P7 B1 `Dos palabras más: 不烧心 (bù shāoxīn) and 大结果 (dà jiéguǒ). …` — the English connective survived inside a mapped literal (the map value had kept it) → `and` → `y`. Only occurrence (source-wide scan for English function words in string literals: 0 others). Build 6: zero warnings; only p7 SVG changed; full gate set re-run green; re-rendered 23:03–23:04 UTC.
- Full fix log: `FIX-LOG.md`.

## 7. Notes carried over (not defects — need coordinator adjudication where marked)

- **Badge deviation [ADJUDICATE]**: the canonical tables.py badge form (`… — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES`) does not fit this edition — it collides with the centered butterfly emblem on P1 (PIL Newsreader SemiBold 14 pt: 936 px wide, ends x≈1024; emblem starts x=927). The shortened form keeps all information (Simplified, Spanish explanations, edition for Spanish-speakers). The tables.py badge measurement does not account for the emblem.
- **Q112 core-design item [ADJUDICATE]**: key `中式DNA觉醒` is byte-identical to core, but the P7 B2 article names only five of the ten buzzwords and never names the tenth by name (stem: `十大流行语的第十个是___`); the exercise is solvable only from outside knowledge of the published top-ten list. Not a translation defect; recorded in `three_way_check.py` as `CORE_DESIGN`.
- **Render-queue / service-restart heads-up**: a service restart ~2026-12-08 19:54 UTC killed render drivers mid-flight (mine pid 50052, ko-ja's, zh-cn-ko's) and orphaned a lock held by a dead ko-ja driver (pid 47191); a second restart ~2026-12-08 22:02 UTC killed my driver 5 (pid 90876) and orphaned a lock held by a dead zh-cn-nl driver (pid 139542). Neither orphaned lock was removed by me (holders dead < 30 min by the rule); both queues drained normally afterwards. ko-ja's driver died mid-re-render — its own freeze baseline will catch any mid-write cards.
- TO-FILL: 3 items (6 visible placeholders: 3 heads + 3 notes on P3/P4/P5), carried from the core: P3 Star Awards results (evening of 20 December), P4 PMGC/PGC champions + standings (finals end 13 December), P5 post-考研初试 reactions (20 December). Harbin Ice World exact opening date still TBC (official line 预计12月中旬）. P4 TO-FILL English line omits `Do not invent.` (Chinese 不得预写 present) — pre-existing core note, carried from round 3.
- P8 printed notes 150/150 (design value; core prints the same 150).
- Exclusions (deliberately not translated): Chinese article paragraphs containing acronyms/team names (esports paragraph with `Four Angry Men`, AI-phones paragraph with `8800mAh`); Chinese MCQ stems containing `Token`/`AI`; code/docstrings/print labels; `Lucerna`, `VOL. 8　第8号`, level tags, keys A/B/C; `Harbin.` (identical in Spanish).
- D2 re-test: 5 junction crops PASS (see §4).
- W50 same-pair precedent: `2026-w50-zh-cn-es` KIT read; FINAL after 5 rounds; W50 map 572 entries, 557 unique values, 0 conflicts.

## 8. Proofread

See `proofread-round1-self.md` (self-proofread, full read of the rendered product, 2026-12-08): 1 issue found (F7, fixed and re-rendered); all 8 cards visually checked; all gates green.

**Verdict: CLEAN after fix F7 — not FINAL.** FINAL certification is by the independent proofreader (dispatched separately).
