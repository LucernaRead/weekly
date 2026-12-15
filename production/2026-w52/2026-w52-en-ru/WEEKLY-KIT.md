# WEEKLY KIT — The Lucerna English Weekly, VOL.9 (2026-W52, 21–27 Dec 2026)

Fan-out edition (target=en, reader=ru). 8 pages, 150 exercises, levels A2–B2.
English body text, numbers, facts and answer keys frozen from core-en; only
the explanation layer is in Russian (glosses, notes, furniture, answer notes,
section instructions, captions), written natively. TO-FILL markers kept
verbatim (7). No insert, no commit, no push, index.json untouched,
weekly-direct untouched. Builder self-proofread only — NOT a FINAL
certification; independent proofreading is assigned separately.

## Spec
- Masthead VOL.9, week 21–27 Dec 2026. Pairing badge visible:
  "АНГЛИЙСКИЙ ТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ
  ЧИТАТЕЛЕЙ"; kicker "АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.9　BOXING DAY　HARRY
  POTTER"; footer "The Lucerna　АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.9　Английский
  текст　Пояснения на русском", "Страница {n} из 8"; gloss prefix "Прим. — ".
- Exercises 150; by page 10/17/18/18/18/18/12/39; by level A2 60/B1 68/B2 22
  (core). P8 model 90 words. P8 answers min font 11.25pt (PyMuPDF print;
  per page p1–p5/p7 11.62, p6 12.75, p8 11.25). P8 keys end y=2552/2560.
- ABSTRACT.txt Russian, single line, no ASCII double quotes, 915 B.
- No US-news lead: Boxing Day lead England/Australia/New Zealand/Canada.
  Melbourne Test Australia v New Zealand; "Ashes" only in negations
  (no Ashes series in 2026).

## Contents (frozen core)
P1 Boxing Day four countries; P2 shortest day/solstice; P3 Christmas Number
One + Harry Potter; P4 seven Premier League fixtures, Melbourne Test,
Sydney–Hobart; P5 World Juniors + darts; P6 winter here, summer there +
chart; P7 fixture/blackout, will, two tenses, passive, if+would, 8 golden
sentences, drills, error clinic, Readers' Corner, VOL.10 preview;
P8 assessment + writing + answers 1–150, 75 with Russian notes.

## TO-FILL (7 markers, verbatim)
T1 Christmas Number One winner (P1+P3); T2 seven Boxing Day scores (P1+P4);
T3/T4 Melbourne Test first two days + Sydney–Hobart leader (P4);
T5 Canada v Switzerland score (P5); T6 darts third round (P5).
No exercise answer depends on a TO-FILL result.

## Target identity / gates (takeover re-run, final SVG)
- Core four SHA recomputed, match core KIT: text
  0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b
  (55,236 B); print
  cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de
  (802,322 B); web
  90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c
  (352,405 B); ABSTRACT
  73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 (439 B).
- run.py TOTAL 150, MODEL 90, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; P1-headline 1828/1828, P8-keys 2552/2560.
- freeze baseline 8/8 byte-identical (predecessor log); freeze diff added
  CJK 10, all U+3000 (9 + restored P1 top separator, fix round); added Latin strings 125 (English terms inside Russian
  notes/furniture, adjudicated in proofread-round1).
- p8.py compare CLEAN: noted set 75/150 = core 75, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit 0 flags (selftest OK); boxtitle 22 titles/228 body lines
  0 DEFECT/0 OBSERVE/0 marginal; spill 36 boxes/154 candidates 0 SPILL.
- Dates/weekdays verified date -d Europe/London (21 Mon, 22 Tue, 25 Fri,
  26 Sat, 27 Sun, 28 Mon, 31 Thu, Jan 3 Sun, Jan 5 Tue).
- All 8 final cards visually inspected; Cyrillic word spacing checked at
  crop level (P1 caption, P5 caption, P7 Readers' Corner).

## Cyrillic spacing fixes (this edition's svglib.py)
1. Serif-layer Russian routes to Noto Serif measured with the Medium face
   fontconfig resolves at weight=100 (was falling through to Noto Serif
   CJK SC, under-measuring Cyrillic and collapsing spaces).
2. Takeover extension of the D2 unkerned-advance fix: a run followed by
   another run also advances unkerned, and the leading-space branch no
   longer resets a trailing-space run to kerned width (" Boxing Day " +
   Cyrillic had collapsed the space; яхты x 695.9 -> 698.0).

## Build reproduction
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python.
- run.py -> 8 SVG (TOTAL 150, zero warnings).
- Render under shared lock /home/hatch/workspace/weekly-git/tools/
  render.lock.d (atomic mkdir + owner.txt, available >=500MB, tight poll,
  own lock only): render.py -> cards + print raw 4,641,159 B;
  tools/webpdf.py svg/ -> web raw 1,508,457 B (text layer, families incl.
  Noto Serif).
- flate_to_jpeg q80 both: print 1,044,320 B, web 591,815 B; then
  font_dedup.py on print -> 977,267 B (<1MB).
- Render diff vs raw: print worst 0.000203, web worst 0.000294
  (both <=0.0005 at q80; q85 pre-authorised fallback not needed, per dispatch).
- pdftotext print/web byte-identical, 50,580 B, non-empty; both PDFs
  8 pages. pdffonts web: all embedded/subset/unicode.
- Fix-round render claimed under lock avail=1729MB (1s tight poll,
  waits=784), released own lock 2026-12-15T18:48:42Z after owner.txt
  re-check; no other agent's lock touched.

## Final files (SHA-256 / bytes)
- 2026-w52-en-ru.text.md — dbe9df1fb8839b5a5faa085fce4ce28acd75b0a6a88f0e1166355098bfc2ebe1 — 63,692 B
- The-Lucerna-VOL9-en-ru.pdf — 1518ddd56dbce8172b28c523dce089e84896b43c200eb2d9a8df76407799ee21 — 977,267 B
- The-Lucerna-VOL9-en-ru.web.pdf — 0a1f63790e09fc4cb531de16e07faca184967dddf8cd9f9596ee9af41c1677ee — 591,815 B
- ABSTRACT.txt — af84d915706e53a62abb046585b453e4e38ff8780d6d18ad15adc02ba5c7f41c — 915 B

## Proofread record
proofread-round1.md (builder self-proofread, full text + 150 answers +
defect-class sweep; not FINAL) plus takeover addendum there.

## Fix round (independent proofread NOT FINAL, 2026-12-15)
1. text.md stub Russified: edition line, source-manuscript line, page
   headings "Страница 1..8", answers heading "Ответы (страница 8, из
   реестра упражнений)"; sweep: no English stub left (slug/file names/
   level codes only), exercise/type labels all Russian, core frozen.
2. P1 top furniture: restored "Один выпуск в неделю" (content12.py +
   text.md line 11), three segments as core/siblings; crop-checked,
   no collision, Cyrillic spacing normal.
- run.py TOTAL 150 MODEL 90 zero warnings; occlusion 0; p8 CLEAN
  75=75 keydiff=[]; boxtitle 22 titles 0/0; spill 36 boxes 0 SPILL;
  freeze CJK 10 all U+3000, Latin 125; TO-FILL 7; P8 min 11.25pt.
  Re-rendered print+web+8 cards. Detail FIX-LOG.md. No insert/commit/push.
