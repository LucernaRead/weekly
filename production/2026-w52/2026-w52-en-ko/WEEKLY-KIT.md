# WEEKLY-KIT — 2026-w52-en-ko

English target x Korean reader, Korean explanation layer. VOL.9,
week 2026-12-21–27. Headline "Boxing Day: One Day, Four Countries".
8 pages, 150 exercises (P1 10/P2 17/P3 18/P4 18/P5 18/P6 18/P7 12/P8 39;
A2 60/B1 68/B2 22). Masthead badge 영어 본문 한국어 해설 — 한국 독자를
위한 판; footer The Lucerna 영어 주간지 VOL.9 본문은 영어 해설은 한국어,
제 {n} 면 / 총 8 면.

## Final files (own measurements)
- `2026-w52-en-ko.text.md` f281c9d02dca0941835359e7cf5789a1d5486640b2ac151df31abaaa378bbea1 — 56,910 B
  first line: `# The Lucerna — 영어 주간지 VOL.9 (2026-W52, 21–27 December 2026): Boxing Day, four countries`
- `The-Lucerna-VOL9-en-ko.pdf` (print) 21c2a5a5753ca2c0a5bdb2c15ecdf7aaf2e3e45da6f9d8d3d46cae626be43054 — 816,477 B
- `The-Lucerna-VOL9-en-ko.web.pdf` (web) b640d5874823f74c1ea77e999d6ed56495b9aac2ea42ddf4405ed12c4d83f4f8 — 651,671 B
- `ABSTRACT.txt` 75441d2327b6fe60033d332abf7c8fc75934256d54daed78a785592dc63e0b45 — 531 B
  (Korean, single line, no ASCII double quotes)

## Core identity (core-en FINAL, recomputed, match core KIT)
- `2026-w52-en.text.md` 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b — 55,236 B
- `The-Lucerna-VOL9-en.pdf` cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de — 802,322 B
- `The-Lucerna-VOL9-en.web.pdf` 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c — 352,405 B
- `ABSTRACT.txt` 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 — 439 B
- Registry vs core: keydiff=[150] (Q150 writing key translated to
  Korean, W51 en-ko precedent); page/level diff [].
- p8 compare CLEAN: noted 75 = core, missing=[], extra_count=0.
- Freeze baseline core SVGs reproduce byte-identical 8/8; freeze diff
  added CJK 2,233 chars, added Latin 117 strings (run-split fragments
  of Korean explanation lines).

## TO-FILL (7 markers verbatim, English boxes untranslated)
T1 x2 (P1/P3 Christmas Number One winner/song, announced Fri 25 Dec
13:00–15:00 GMT), T2 x2 (P1/P4 seven Boxing Day PL scores, Sat 26 Dec
evening), T3/T4 (P4 Melbourne Test first two days + Sydney–Hobart
leading yacht, 26–27 Dec), T5 (P5 Canada v Switzerland World Juniors
score, Sat 26 Dec evening local), T6 (P5 darts third-round results,
from Sun 27 Dec). No answer depends on TO-FILL.

## Translation scope
166-entry whole-literal map, count-verified two-phase apply. English
body frozen verbatim; explanation layer native Korean (furniture,
badge/footer/kicker, glosses 해설 —, bridges 참고:, captions, type
names, instructions, P7 readers' corner/example-letter frame, Q150
key). Kept English: section heads, bylines, contents, P7 teaching
paragraphs, example letter text, model text, writing prompt, TO-FILL
boxes, chart labels, match definitions, credit lines. Person: neither
당신 nor 여러분 used. svglib KR face layering + D2b/D2c/D2d junction
fixes. Q51 note lengthened (12 -> 15 chars) to keep noted set 75.

## Build / render record
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python;
run.py (TOTAL 150, zero warnings; P8 keys flow end 2512/2560) ->
dump_reg -> export text. Render lock
/home/hatch/workspace/weekly-git/tools/render.lock.d atomic mkdir +
owner.txt, tight polling, own lock only; extreme contention and
repeated VM restarts killed several own drivers. Final claim
2026-12-15T16:24:23Z avail 1023MB; render.py (8 cards, print raw
7,619,274 B) + webpdf.py (web raw 1,568,297 B, families Newsreader /
Noto Sans CJK KR / Noto Serif CJK KR / UnifrakturMaguntia) inside
lock; released own lock 16:32:52Z. flate_to_jpeg q80 both (print
4,022,435 B -> font_dedup 816,466 B; web 651,655 B; q85 not needed).

## Gates (final build, own measurements)
- occlusion_audit 0 flags (selftest OK, 6 planted classes fired).
- boxtitle_check 22 titles, 372 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
- spill_sweep 36 boxes, 167 candidates, 0 SPILL.
- pdf_edge_scan 8 pages, 0 TOUCH, 0 NEAR (right min 64.1pt P8).
- pdftotext print = web = raw byte-identical, 46,682 B (text layer).
- Render diff raw vs final mean-abs: print worst 0.000187, web worst
  0.000293 (<= 0.0005).
- pdfinfo both 8 pages, 1462.5 x 2025 pts. pdffonts: KR subsets
  embedded/subset/unicode both (print merged by font_dedup, web
  Lucerna* renamed).
- Min font: P1–P5/P7 11.62pt, P6 12.75pt, P8 11.25pt.
- All 8 cards viewed: masthead/kicker/badge fit, Korean
  captions/glosses, no overflow/overlap/footer intrusion, images
  correct, P8 keys above footer. Minor typographic observations in
  proofread-round1.md.

## Round2 fix (2026-12-15, independent proofread defects 1-5)
svglib only, no content change: wrap() kinsoku merge (closing-punct
token never starts a line, opening never ends one; fixes P2 gloss
period, P2/P5 comma line-starts, P8 closing-paren x3) + D2e seam fix
(D1 leading-space branch no longer discards D2/D2c advance; restores
space in P5 "Ally Pally". 다트는, +8.1px). Same-class line-start scan
0 (P4 ellipsis line inherited from frozen core, not counted).
Rebuilt run.py TOTAL 150 zero warnings, P8 keys end 2512/2560;
text.md re-export byte-identical. Render lock claimed
2026-12-15T17:43:35Z avail 1470MB, released own lock 17:46:48Z;
print raw 7,619,285 B, web raw 1,568,313 B, flate q80 both
(web worst diff 0.000293 <= 0.0005, q85 not needed), print
font_dedup 4,022,446 -> 816,477 B. All gates above rerun on the
final build; 8 cards viewed.

## Round3 fix (2026-12-15, independent proofread defect 1)
text.md export stub was English, now Korean: lines 3/5 (판 … 영어 본문,
한국어 해설 / 원본 내보내기 …), page headings ## 제1면–제8면, answers
heading ## 정답 (제8면, 문제 등록표에서), Q137–140 type label
Paraphrase -> 바꿔 말하기 (content8.py registry type; type is not
printed, bslib4 Flow.ex prints instr only), plus exercise prefixes
EXERCISE:/MATCH: -> 연습:/연결: (116/40). Export script
scratch-fanout-en-ko/export_text_fanout.py patched likewise; text.md
regenerated (registry 150, records 534). Diff vs pre-fix text.md:
171 line pairs, exactly the items above, nothing else. Full sweep:
Edition/Source manuscript/## Page/## Answers/Paraphrase/EXERCISE:/
MATCH: all 0; all 11 exercise-type labels Korean; TO-FILL still 7.
SVG contains none of the stub/labels (grep 0), so print/web/ABSTRACT
unchanged, SHA recomputed identical to round3 values; no re-render.
New text SHA/size in Final files above (measured).

Status: round3 defect fixed, NOT FINAL — full independent
re-proofread still required. No insert/commit/push done;
weekly-direct untouched.
