# WEEKLY-KIT — 2026-W51 zh-cn-ru

## §1 Spec

- Slug: `2026-w51-zh-cn-ru` — target **zh-cn** (Simplified Chinese), native **ru** (Russian readers).
- VOL.8, issue **Dec 14–20, 2026**. 8 pages, 150 exercises (A2 60 / B1 64 / B2 26; by page 10/18/18/18/18/18/12/38).
- Core: `production/2026-w51/core-zh-cn/` (round-3 FINAL, 0 issues). Core print PDF SHA `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90` (21,614,646 B); core web PDF SHA `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273` (2,698,510 B); core `.text.md` SHA `c0b80c3e19b4aeb04d1791ec073f1b947522eedc8978834dca55102ca86ee52b` (46,462 B); core ABSTRACT SHA `87f9567f32706ba6311a7d4efaacb1d53fab42051382afb71d1b0b8e1cc9c6f1` (295 B).
- Build method: `map.json` ([old, new, count] whole-literal replacements, in order) + `apply_map.py` (two-phase: verify all counts on a copy first, abort without writing on any mismatch). Map reproduced the edition byte-identically from a pristine core copy (verified 3×, last after every fix round).

## §2 Contents

- P1 头条：复联5来了，预售破亿 (Avengers 5, presales past ¥100M) + 本周日历 + 本周词 预售 + 快讯 + 闪电问答 Q1–10.
- P2 生活：冰雪大世界开园在即，AI手机 (Harbin Ice and Snow World, AI phones) Q11–28.
- P3 文化：中餐申遗成功，星光大赏来了 Q29–46.
- P4 体育：雪橇世界杯，CBA一周七赛日 + CBA 赛程 Q47–64.
- P5 青年：考研初试，这个周末 Q65–82.
- P6 深读：考研人数：三连降后回升 (chart 2023–2027) Q83–100.
- P7 词语：十大流行语 (词元登顶) + 易错诊所 + 本周句式 + 读者园地 (小林示例信) + 本周金句 + 下期预告 (VOL.9) Q101–112.
- P8 测验与答案：大测验 Q113–150 + 写作范文 (132 字) + 全部答案 (per page, Russian notes).

## §3 TO-FILL (fill round — do not invent)

1. **P3 — Star Awards Dec 20 evening**: results (winners + red-carpet highlights). Fill before press time.
2. **P4 — PMGC/PGC champions + Chinese teams' final standings**: finals end Dec 13. Fill before press time.
3. **P5 — post-exam reactions Dec 20**: first reactions from outside the exam halls. Fill before press time.
4. **Harbin Ice and Snow World exact opening date**: still TBC as of Dec 7 (official line 预计12月中旬); P2 says so, do not guess.
5. **W50 promises (zh-cn)**: (1) 考研初试考完了 — covered P5+P6; (2) 冰雪大世界开园了吗？ — covered P2, opening imminent, exact date unannounced; (3) 冬至快到了 — teaser only (solstice Tue Dec 22 is VOL.9, not W51); (4) 你们的来信和第8版最佳作文 — no real letter arrived; P7 prints the editor's example letter (小林） + disclosure, promise carried to VOL.9.

## §4 Translation scope

- Translated **only the explanation layer** (English → Russian): section heads, glosslines, glosses, exercise notes, box titles, furniture, "And you?" paragraphs, P7 paragraphs, error-clinic notes, letter-disclosure tail, golden-quote glosses, P8 heads/notes, foot, ABSTRACT.
- **Core layer byte-identical**: all Chinese article text, titles, exercise stems, pinyin, photo credits (`Photo: … — CC BY…`), `Level A2→B1` labels, `TO-FILL` label, `VOL. 8`, `p. N` page refs, acronyms/brand names (CBA, PMGC, PGC, CET, AI, Disney, Maimang 50, Mate X8, Star Awards, China Haul, Token).
- Pairing badge follows the **W50 zh-cn-ru precedent** (Chinese part dropped): `КИТАЙСКИЙ　ТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ`. An earlier draft kept `简体中文正文　俄语讲解`, which added one CJK char (俄) and failed `freeze.py --strict-cjk`; the W50 form passes with added CJK = 0.
- `_D5_READER` stays `"latin"` (as in W50 zh-cn-ru and core-zh-cn; Cyrillic routes to `sans_noto` anyway). No svglib routing change.
- **D2 fix ported** from core-ko into this edition's `svglib.py` `text()` (trailing-space run advances by the sum of per-char unkerned widths). Verified by crop-checks on CJK↔Latin junctions (P1 band `VOL.8`, P2/P6 gloss boxes, P7 A2 paragraph): no eaten spaces, no gluing.
- W50 precedents adopted for short heads: `Читай, выбери` / `Читай расписание` / `Читать диаграмму` / `Дополнить` / `Читай, ответь`.
- P8 keys: 15 Russian notes shortened (one line each saved) so the keys flow ends at the core's height; total key lines 153 = core 153.

## §5 Build / repro commands

All paths absolute. Tools venv: `/home/hatch/workspace/weekly-git/tools/venv/bin/python` (never `/tmp`).

1. Build map: `build_map.py` (in scratch) → `map.json` (291 entries).
2. Count-simulate: `simulate_map.py` → 291 entries, 0 mismatches (before apply).
3. Apply: `apply_map.py` → 291 entries to 8 files (content12/34/56/7/8, bslib4, render, render_pdf).
4. Post-apply fixes: `fix_heads_notes.py` (20 fixes: 5 heads + 15 notes) — see FIX-LOG.md. Every fix also patched into `build_map.py`, so the map stays the source of truth (re-verified by re-applying the patched map to a pristine core copy and diffing: identical).
5. D2 port: core-ko `svglib.py` trailing-space block inserted after the D1 block (exec Python replace script, compile-checked).
6. Registry: `dump_reg.py` → scratch `registry.json` (150; by page 10/18/18/18/18/18/12/38; A2 60 / B1 64 / B2 26). Core registry generated the same way from a pristine core copy → `registry-core.json`.
7. Build: `run.py` (one process) → `svg/` (8 files). Render under the shared lock (`tools/render.lock.d/`, `render_driver.sh` in scratch: 5-sec foreground polling, atomic `mkdir` claim, trap release; never touches another holder's lock; one driver died in a runtime restart mid-wait and was re-started, lock re-claimed normally).
8. Web PDF: `tools/webpdf.py svg Lucerna-VOL8.web.pdf`.
9. Export text: `export_text_fanout.py <edition-dir>` (SVG `<text>`-based, never from the PDF) → `2026-w51-zh-cn-ru.text.md`.
10. Gates: `freeze.py baseline` + `diff --strict-cjk`; `p8.py extract` + `compare`; `occlusion_audit.py svg/`; `boxtitle_check.py <edition-dir>`; `spill_sweep.py <edition-dir>`; `pdftotext -layout` print vs web; `three_way_check.py` + `three_way_b.py` (SVG-based printed-key parse).

## §6 Measurements

- `run.py`: TOTAL **150**, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `BOX TITLE TOO WIDE` (final run; intermediate runs caught and fixed 9 heads + P8-keys overflow, see FIX-LOG.md).
- P8 min font **13.3 px = 9.98 pt** (same as core).
- **P8-keys true last baseline 2537.12** (max `<text>` y in the answers block of the rendered P8 SVG; the flow cursor 2506.4 is the end of the last column only and understates it; 2537.12 is inside the 2560 guide).
- Freeze baseline: **8/8 SVGs byte-identical** (core reproduced from its own build dir).
- Freeze diff core → edition: **added CJK 0**; added Latin strings 161 (all Russian explanation layer); removed strings per page p1 49 / p2 55 / p3 44 / p4 51 / p5 49 / p6 47 / p7 90 / p8 202.
- P8 extract: **150/150** noted. P8 compare vs core: **CLEAN** (missing=[], extra=0, keydiff=[]).
- Occlusion audit: **0 flags** (selftest OK).
- Boxtitle: **87 titles, 894 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal**.
- Spill sweep: **36 boxes, 175 candidates, 0 SPILL, 175 OBSERVE**.
- Print vs web PDF text layer: `pdftotext -layout` outputs **byte-identical, 102,041 B**.
- Three-way key check: (a) registry keys vs core **150/150**; (b) registry vs printed keys **150/150** (SVG-based parse; the `pdftotext -layout` parse merges the 4 columns per line and is not usable for this — same parser-limitation class as en-ru's documented 141/150; the canonical `p8.py compare` keydiff=[] independently confirms it); (c) key-in-article **149/150** — Q112 key `中式DNA觉醒` does not occur in the article text; verified identical in the core (0 occurrences in the core `.text.md` too), i.e. a pre-existing core property, not a fan-out defect.
- Visual pass: all 8 cards reviewed (final render); the 3 regions changed after the first render (P1 word-of-week para, P1 calendar note, P7 frame title) re-checked by crop on the final cards; D2 junction crops clean. No overflow, overlap, truncation, orphan, wrong image, or footer intrusion. P7 attributions checked one by one in-column, tight to their quotes.

## §7 Proofread record

- Self-check: `proofread-round1-self.md` (full read-through of all 150 Russian notes + all 286 Russian UI strings + visual pass on all 8 cards). **This is NOT an independent proofreading round and does NOT certify FINAL.**
- Independent proofreading round: **pending** — to be dispatched separately by the coordinator. Do not publish on the self-check alone.
- FIX2 (2026-12-08, after round-2 NOT FINAL): round-2 defect D1 fixed in-map (`content8.py:100–101`), edition rebuilt and all gates re-run — see `FIX2-LOG.md`. Round-2 re-proofread of the rebuilt edition is still to be dispatched by the coordinator.

## §8 Files (SHA-256, FIX2 rebuild 2026-12-08 22:37–22:38 UTC)

- Print PDF `Lucerna-VOL8.pdf` — 21,760,768 B — `acee20ce518c51502746402f3a6f7c4c4780409acebd00bb788875234f96a205`
- Web PDF `Lucerna-VOL8.web.pdf` — 2,835,391 B — `aef11395c219eae332b9716b63ba9ccb713200bfefab8b2b1d9874ff1eb94371`
- Text `2026-w51-zh-cn-ru.text.md` — 58,265 B — `a1be6a7fa6bc3dd8ee66d581e72f8ac7c51cf697b7b4f5b093a16e282e857036`
- ABSTRACT `ABSTRACT.txt` — 902 B — `ec3b2903fafc4b97ea5b68d93b56eba113575e11e8565dcfe10c3cbac87682b5`
- Build sources: `content12.py`, `content34.py`, `content56.py`, `content7.py`, `content8.py`, `bslib4.py`, `svglib.py` (D2 ported), `render.py`, `render_pdf.py`, `run.py`, `dump_reg.py`; `svg/` (8 files); `cards/` (8 PNGs, 1950×2700).
- Scratch (not in the edition dir): `hidden_files/w51/scratch-fanout-zh-cn-ru-dec08/` — `build_map.py`, `map.json`, `apply_map.py`, `fix_heads_notes.py`, `patch_map.py`, `dump_core_reg.py`, `registry.json`, `registry-core.json`, `keys_wrap.py`, `test_shorten.py`, `three_way_check.py`, `three_way_b.py`, `export_text_fanout.py`, `render_driver.sh`, gate logs, `core-pristine/` (untouched core copy), `core-test/` (map-reproduction check), `qc/` (crop-checks).

## §9 Notes for the coordinator

- **Stale files carried over by the wholesale core copy — NOT deleted, need a cleanup decision**: (1) `Lucerna-VOL8-web.pdf` (2,698,510 B, hyphen name) is the CORE's web PDF copied in at the start; the edition's web PDF is `Lucerna-VOL8.web.pdf` (dot name). (2) `proofread-round1.md`, `proofread-round2.md`, `proofread-round3.md` are the CORE's round reports, not this edition's — this edition's self-check is `proofread-round1-self.md`; the independent round report is still to come.
- **Items needing a coordinator decision**: (1) the TO-FILL fill round (dates: Star Awards Dec 20 evening, PMGC/PGC finals Dec 13, post-exam reactions Dec 20) — who fills, and when; (2) removal of the two stale files above; (3) dispatch of the independent proofreader (required before FINAL).
- Precedents: W50 `2026-w50-zh-cn-ru` (same target/native pair; badge form, head glosses, D2 note), W51 `2026-w51-en-ru` (build sequence, three-way-check parser note, P8 last-baseline lesson).
