# WEEKLY-KIT — 2027-w01 ru-zh-cn (VOL.11)

Status: builder self-check only. NOT FINAL — independent proofread still required.
Not published: no insert, commit, push, or index.json change by this builder.

## Spec
- Target Russian (ru) × reader Simplified Chinese (zh-cn). Week 2027-01-04–01-10, 8 pages, 150 exercises (P1 10/P2 18/P3 18/P4 18/P5 18/P6 18/P7 12/P8 38; A2 41/B1 84/B2 25; 填空54/选择55/配对20/造句12/改写4/换一种说法4/写作1; model 81 words).
- Lead: «Рождество в четверг: тихая неделя каникул». Russian core frozen verbatim; explanation layer native Simplified Chinese throughout (glosses all carry Chinese definitions, word boxes, instructions, answer notes, captions, furniture), written natively, zh-tw never consulted.
- Masthead badge visible P1 top: 俄语正文　简体中文讲解 — 给简体中文读者的版本; footer every page: Lucerna　俄语周报 VOL.11　俄语正文　简体中文讲解 / 第{n}版／共8版.
- Fonts: _D5_READER="cjk" kept from core, SC faces only; pdffonts print/web CJK = Noto Serif/Sans CJK SC (sc) only, no TC/JP/KR.
- ABSTRACT.txt single Simplified Chinese line, no ASCII double quotes, frame 150道以本周话题为素材的练习.

## Core (read-only, FINAL)
Core `../core-ru/`, proofread-round2-independent.md FINAL zero findings. Four SHA recomputed, matched dispatch/core KIT, core unmodified:
- text 71,519 B `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
- print 523,744 B `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
- web 564,865 B `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
- ABSTRACT 591 B `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`
Contents/sources/images: core KIT + `hidden_files/w01/trend-ru.md` (reused). Assets identical to core (`diff -rq` clean). Weekdays `date -d` Europe/Moscow: 2027-01-04 Mon, 01-07 Thu, 01-10 Sun, 01-11 Mon, 01-14 Thu.

## Build / reproduce
Scratch `hidden_files/w01/scratch-fanout-ru-zh-cn/` (gen_map.py -> map.json 273 entries/458 replacements, count-asserted -> apply_map.py two-phase verify-then-write; .py sources never edited with write/edit tools; 3 orphan-punctuation shortenings via exec script). Build in scratch `build/` copy (run.py never run in edition dir):
    tools/venv/bin/python run.py            # TOTAL 150, zero warnings
    tools/venv/bin/python ru_textmd.py . <edition>/2027-w01-ru-zh-cn.text.md "VOL.11 · 俄语正文 · 简体中文讲解"
    # render under atomic lock tools/render.lock.d (owner.txt self-verified, avail>=500MB, 5s foreground poll, own lock only):
    # render.py -> jpeg_passthrough.py -> font_dedup.py (print); webpdf.py svg -> flate_to_jpeg.py (web)
Render lock claimed avail=1650MB, chain rc 0, own lock released. Web flate q80 render diff max 0.000533 (>0.0005), re-flated q88 under lock (avail=1398MB): max 0.000274, text layer byte-identical.

## Gates (final SVG / final PDFs)
- run.py rc 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- check_core.py: GOLDEN 8 all ×2, BAD 0, gloss fails 0, same-baseline collisions 0, P8 svg text chars 7390; orphan line-starts 6 = same-line punctuation runs (）/，不是/： verified by x position, false positives; 3 true 。-orphans fixed and re-run.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity OK. freeze.py diff: added CJK 2,231 chars = Simplified Chinese explanation layer; added Latin 76 strings = rewrap/key fragments (P8 62), keys unchanged per registry.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[] (150/150). P8 min answer font 9.75pt.
- occlusion_audit.py svg: selftest OK, 0 flags. boxtitle_check: 76 titles, 818 body lines, 0 DEFECT/0 OBSERVE/0 marginal. spill_sweep: 34 boxes, 186 candidates, 0 SPILL.
- Registry vs core (dump_reg both): 150/150 n/page/level/key identical except Q150 writing key label translated.
- .text.md: 150 exercises, 310 blocks, TO-FILL 6. PDFs both 8 pages 1462.5×2025pt; pdftotext print=web byte-identical 60,710 B, TO-FILL ×6, badge/footer ×9.
- pdffonts: print 53 subsets, web 74 subsets; CJK SC only, no TC/JP/KR; emb=yes.
- All 8 cards viewed full-page: clean, badge/footer fit, glosses carry definitions, no overflow/overlap/footer intrusion/tofu.

## Final files (four SHA)
- `2027-w01-ru-zh-cn.text.md` 65,645 B `7458bd2207cf542fa82c4b2429810a771bba7f343de050d2b93f5fb6e830ed3b`
- `Lucerna-VOL11-ru-zh-cn.pdf` 743,382 B `17364e334d1921f43e649fd7d513584e81f169b280b4e641062f9f677171083a`
- `Lucerna-VOL11-ru-zh-cn.web.pdf` 919,507 B `66cf2b342d6ab3d930206bdf3e5659e52ec9b9750d764d982e6d763a98520135`
- `ABSTRACT.txt` 396 B `5aeaa67b362d128146f35421e98a7659e09499e6c49b13dbe4da593492f414ea`

## TO-FILL: 6, carried verbatim from core, no answer depends on them
1. P2 official Moscow transport schedule night 6–7 Jan. 2. P3 four films' box office 1–10 Jan. 3. P4 scores 4–10 Jan (article). 4. P4 table weather/ice 9–10 Jan. 5. P4 table scores 4–10 Jan. 6. P4 note scores 4–10 Jan.

## Proofread record
Builder self-check only (proofread-round1.md). NOT FINAL; independent proofread required before publish. No insert/commit/push, index.json untouched.
