# WEEKLY KIT — 2027-w01-ko-zh-tw (fan-out from core-ko, VOL.11), 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — independent proofreading
follows. No insert, no commit, no push, no index.json change (per brief).

Fan-out of core-ko (core four SHA recomputed before work, matched dispatch:
text 18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b
39,915 B; print 71892fa62bdf70aaf537192c34611df4fd3d0b68b05e94440dc82500ccb95a78
788,312 B; web 296d4a5d3e61314f5d37bbe055a78d2640a3fffb541400ca8ff05a881e6efec0
1,502,737 B; ABSTRACT 2ecbed0540f224ff71c6048f765aa50caf806542ba962b2329b342bb8a0eceb8
350 B). Only the explanation layer was written in Traditional Chinese
(Taiwan usage: 冰雪慶典/燈光慶典/農曆新年連假/定時申請/克漏字單選/主詞·受詞/
機器人/薪資/機率/報導), authored natively for zh-tw readers — the zh-cn
edition was not referred to or converted. Korean core (articles, headlines,
stems, keys except Q137–139 translation keys, facts, captions, TO-FILL
11 markers/10 items) unchanged; freeze diff added strings contain 0 Hangul.
Map: scratch-fanout-ko-zh-tw/map.json (count-verified two-phase apply).
Trend: core `hidden_files/w01/trend-ko.md`.

## Spec
- 1950×2700, SOP §1.1 colours; Noto Serif/Sans CJK KR (Korean) + Noto
  Serif/Sans CJK TC (Han, sans and serif layers; TC index 3, KR index 1);
  pdffonts print+web: TC+KR only, no SC face.
- Masthead badge visible P1: 韓語正文　繁體中文講解; footer every page:
  Lucerna　韓語週報 VOL.11　LUCERNA KOREAN WEEKLY　正文韓語　講解繁體中文;
  page line 第{n}版／共8版. Gloss prefix 譯註｜, every headword glossed in TC.
- 150 exercises (P1 10, P2–P6 18, P7 12, P8 38; A2 50/B1 73/B2 27),
  model 154 chars. Images: same 6 PD/CC0 as core (assets/CREDITS.md).

## Build / repro
Scratch build copy (not edition dir): scratch-fanout-ko-zh-tw/build
```
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py            # TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE
$PY dump_reg.py <scratch>/reg.json
$PY textmd.py . 2027-w01-ko-zh-tw 2027-w01-ko-zh-tw.text.md "Lucerna 韓語週報 VOL.11 — 冰雪慶典 · 小寒 · 金唱片"
sh <scratch>/render_driver.sh   # render.lock.d atomic mkdir+owner.txt, avail>=500MB; render.py + webpdf.py
$PY tools/flate_to_jpeg.py --quality 80 print-raw.pdf print-jpeg.pdf
$PY tools/font_dedup.py print-jpeg.pdf Lucerna-VOL11.pdf
$PY tools/flate_to_jpeg.py --quality 80 web-raw.pdf Lucerna-VOL11-web.pdf
# gates: freeze.py baseline+diff, p8.py extract+compare, occlusion_audit.py,
# boxtitle_check.py, spill_sweep.py, check_core.py, check_gloss.py
```

## Measurements / gates (final build)
- run.py rc 0, TOTAL 150, zero warnings.
- freeze baseline 8/8 byte-identical, core SVGs unchanged; freeze diff:
  added CJK 921 chars (TC explanation layer), added Latin 1, added
  strings contain 0 Hangul — Korean core frozen.
- p8 extract noted 150/150; compare CLEAN missing=[] extra=0
  keydiff=[137,138,139] (translation keys).
- occlusion 0 flags (selftest fired, NEW vs core 0); boxtitle 98 titles
  0 DEFECT/0 OBSERVE; spill 53 boxes 0 SPILL (440 OBSERVE).
- check_core gloss fails 0, P7 quotes 8/8 verbatim, orphan 0;
  check_gloss fails 0. Dates verified date -d Asia/Seoul (Jan 4 Mon …
  Jan 10 Sun, Jan 15 Fri, Jan 20 Wed, Jan 31 Sun, Feb 7 Sun, Feb 9 Tue).
- pdftotext print = web byte-identical, 50,033 B; raw vs slimmed print
  text identical; raster mean-abs diff raw vs slimmed 100dpi print max
  0.000029, web max 0.000269 (≤0.0005).
- P8 last answer baseline 1886.19 pt (footer 1968 pt); min font 9.975 pt.
- Leakage scan print text: 0 hits (simplified gloss prefix/VOL.10/w53/
  ko-zh-cn/TODO/SOP/proofread/core-ko); TO-FILL exactly 11.
- 8 cards viewed in full; P1 badge initially overlapped the moth, moved
  left and re-rendered/re-gated; no overflow/overlap/footer intrusion.
- SHA-256 / bytes:
  - 2027-w01-ko-zh-tw.text.md — bad0d685b47590ffffde90aa5ae7f543847d26a2757db102f01fb0479e11025d — 39,993 B (563 items)
  - Lucerna-VOL11.pdf — 2774ce4b160834c8ff08444fbc8f72f8ee58a2babcf8365231369e3d371bea63 — 865,870 B
  - Lucerna-VOL11-web.pdf — e72c0443d1a5066a62307d0fa2c17d515d2a1712cf28a5705ed3807bc620c30c — 1,583,367 B
  - ABSTRACT.txt — 6fb011e9b3d0509868f699f4d2b32a0b87b3fa83ad33f8977f63c8418d5c892b — 350 B

## TO-FILL (carried from core, 11 markers / 10 items, unchanged)
P2 Inje festival [2027-01-04]; P5 Samsung [01-05]; P5 LG [01-06];
P2 weekend forecast [01-08]; P3 Golden Disc channel + stage order [01-09];
P2+P6 Seollal train dates, P3 winners, P4 KBL, P4 V-League [01-10].
No answer depends on any TO-FILL item.

Fix round (independent round2, 1 item): Q21 answer note 複工→開工
(content12.py, explanation layer only; core unchanged, P1–P7 SVG
byte-identical, only P8 SVG differs). Full builder re-proofread +
all gates re-run green; see FIX-LOG.md. Not final — independent
re-proofread follows. TO-FILL 11/10 unchanged.
