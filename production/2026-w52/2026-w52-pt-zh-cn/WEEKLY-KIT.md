# WEEKLY-KIT — A Lucerna · 葡萄牙语周报 VOL.9 · 简体中文讲解 (pt-zh-cn)

- Target pt, reader native zh-cn, slug pt-zh-cn, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-pt (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at takeover, all match core KIT: text 9becced3…38d0 (51,695 B);
  print ee624410…6f06 (960,965 B); web 19e2a549…c1a0 (400,870 B); ABSTRACT 76ad746e…25d (407 B).
- Takeover: predecessor builder was drained after translation + gates, before render
  (cards on disk were the core copies). This builder verified its work, fixed one note
  (Q112), re-ran run/gates, rendered, compressed, viewed 8 cards, wrote KIT/SYNC/proofread.
  No re-translation.
- Only explanation layer translated (map.json 200 entries / 427 replacements, two-phase
  apply_map.py count-verified before writing; scratch-fanout-pt-zh-cn): furniture, glosses,
  captions, E VOCÊ?, bridge instructions, exercise type/instr labels, all 150 answer notes.
  Portuguese body/stems/keys frozen: registry vs core — page/level/key identical 150/150,
  only type labels and notes differ. svglib.py: SC faces (core already layered) + -kern CJK
  measurement + Chinese kinsoku + D2 trailing-space advance port.
- Exercises 150 (10/18/18/18/18/18/12/38; A2 48 B1 71 B2 31; model text 86 words).
- TO-FILL: 2 literal markers preserved verbatim (core KIT §10): P4 Copa Intercontinental
  final result (16 Dec); P4 Liga Portugal results 21/22/27 Dec. Grep: text.md 2,
  pdftotext print 2. No exercise depends on them.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# render under render.lock.d atomic mkdir + 1 ms tight poll + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # cards/ + print PDF (raw)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg 2026-w52-pt-zh-cn.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> A-Lucerna-VOL9.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> 2026-w52-pt-zh-cn.web.pdf
```
text.md exported from SVG text runs in document order; ABSTRACT.txt single line,
Simplified Chinese, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings (re-run at takeover).
  head_check on run log: PASS 0 defects.
- freeze.py baseline (predecessor): 8/8 core SVGs byte-identical, core integrity unchanged.
  freeze.py diff core→edition (re-run): added CJK 2,717 chars (Simplified Chinese
  explanation layer); removed strings are the Portuguese explanation layer only.
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra=0, keydiff=[] (note-set equal).
  P8 answer min font 10.125 pt (above 9.75 pt floor); last answers baseline 1910.6 pt,
  ink bottom 1913.5 pt, footer baseline 1968 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired; re-run at takeover, NEW vs core 0).
  boxtitle_check: 20 titles, 281 body lines, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL / 73 OBSERVE.
- pdftotext print vs web byte-identical (51,489 B plain; 107,544 B -layout), unchanged by
  JPEG passthrough and font_dedup.
- Print PDF 1,183,858 B: raw 6,735,427 B → flate q80 2,200,328 B → font_dedup 1,183,858 B;
  render mean-abs-diff vs raw worst page 0.000159. (Above 1 MB: SC font subsets, same class
  as pt-ja 1,193,321 B / pt-ru 1,226,750 B this week; recorded, not forced down in quality.)
- Web PDF 760,346 B: raw 1,823,210 B → flate q80 760,346 B; worst-page diff 0.000469
  (≤0.0005 gate, q80 kept; q85 candidate 774,652 B worst 0.000118 not needed).
- pdffonts (web): Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC embedded subsets
  (reader layer SC face, Latin in Newsreader). CJK→Latin junctions 369, min advance 1.000 em,
  0 below 0.95 em; no tofu on cards.
- 8 cards viewed at takeover: no overflow/overlap/footer intrusion; badge pairing visible
  (P1 furniture + every footer 正文葡萄牙语/讲解简体中文); images credited as core;
  section heads match core (VIDA/CULTURA/ESPORTE/JOVENS/APROFUNDAMENTO/LÍNGUA/AVALIAÇÃO).
- Render lock: atomic mkdir, 1 ms tight poll, claimed 2026-12-14 ~22:23 UTC at
  attempt 107713, available 1,574 MB; render+webpdf+flate+dedup in one claim, own lock
  released. Other builders' locks never touched.
- Dates verified date -d (America/Sao_Paulo): 21 Dec Mon, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  31 Thu, 1 Jan 2027 Fri, 4 Jan Mon.

## Files & SHA256
- 2026-w52-pt-zh-cn.text.md — 51,378 B — 71cecb705e4f118345d7cf1f6b3c1cc45623103ab7b2f8a1b0863d9b48c0eaa0
- A-Lucerna-VOL9.pdf — 1,183,858 B — 1b99a49651fff5a932da65e0c1220cb4bc22bbcdbcfb8c87ae1ff8ff8461107c
- 2026-w52-pt-zh-cn.web.pdf — 760,346 B — b72583c964d6f0058000dff712e4feb5ea05371454f2dbd1b1cf4a5bddc3224c
- ABSTRACT.txt — 427 B — 43cf72f75cce9a932213a265ff71097b32c3daa9b2a0296bd325434dfa013e1a

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
