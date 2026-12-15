# WEEKLY-KIT — A Lucerna · 葡萄牙語週報 VOL.9 · 繁體中文講解 (pt-zh-tw)

- Target pt, reader native zh-tw, slug pt-zh-tw, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-pt (FINAL round 3 independent, whole round zero issues per core KIT §9).
  Core four SHA recomputed at takeover, all match core KIT: text 9becced3…138d0 (51,695 B);
  print ee624410…6f06 (960,965 B); web 19e2a549…1a0 (400,870 B); ABSTRACT 76ad746e…25d (407 B).
- Takeover: predecessor builder was drained by restart after translation + pre-render gates,
  while waiting for the render lock (print PDF on disk was still the core copy, no web PDF,
  no KIT/SYNC). This builder verified its work, re-ran run/gates, rendered, compressed,
  viewed 8 cards, wrote KIT/SYNC and appended proofread-round1. No re-translation.
- Only explanation layer translated, natively in Traditional Chinese (Taiwan usage) from the
  Portuguese core gloss; no Simplified source used or converted (map.json 199 entries /
  429 replacements incl. fix2, two-phase apply_map.py count-verified; scratch-fanout-pt-zh-tw):
  furniture, glosses, captions, E VOCÊ?, bridge instructions, exercise type/instr labels,
  all 150 answer notes. Portuguese body/stems/keys frozen: p8 keydiff=[], band heads
  byte-identical to core. svglib.py: TC faces (Noto Sans/Serif CJK TC, it-zh-tw port:
  kinsoku wrap, D2/D2b/D2c trailing-space + CJK-run advance) + kern-off CJK measurement
  (fr-zh-tw port). Simplified-only character scan over sources + ABSTRACT + text.md: 0 hits
  (哪 is shared glyph). Qualifiers kept when shortening: 約/超過/預估/許多州/平均四份/
  不累積到下一期/免費不用買票. Terms: feriado prolongado 連假, ano letivo 學年,
  gratuito 免費, aposta simples 基本單注（最小投注金額 R$ 6,00).
- Exercises 150 (10/18/18/18/18/18/12/38; A2 48 B1 71 B2 31; model text 86 words).
- TO-FILL: 2 literal markers preserved verbatim (core KIT §10): P4 Copa Intercontinental
  final result (16 Dec); P4 Liga Portugal results 21/22/27 Dec. Grep: text.md 2,
  pdftotext print 2. No exercise depends on them.
- PROOFREAD-R2 fix (2026-12-15, takeover after predecessor fixer drained waiting for the
  render lock): (1) P8 Marina reading passage restored to frozen Portuguese in full
  (first two sentences had been same-string-replaced by the Traditional Chinese notes
  129/130; notes stay Traditional Chinese); same-class scan over all map entries touching
  frozen strings: only the two Marina sentences leaked, both restored; the other hits are
  P1/P7 word-of-week gloss lines (explanation layer, legitimately translated).
  (2) text.md first line now carries masthead/VOL.9/theme instead of the bare slug;
  page headings Capa..Avaliação e respostas and box titles present.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# render under render.lock.d atomic mkdir + tight poll + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # cards/ + print PDF (raw)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg 2026-w52-pt-zh-tw.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> A-Lucerna-VOL9.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> 2026-w52-pt-zh-tw.web.pdf  # q80 first; q85 only if render diff > 0.0005
```
text.md exported from SVG text runs in document order; ABSTRACT.txt single line,
Traditional Chinese, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings (re-run at takeover).
  head_check on run log: PASS 0 defects. kinsoku scan: 0 flags.
- freeze.py baseline (predecessor): 8/8 core SVGs byte-identical, core integrity unchanged.
  freeze.py diff core→edition (re-run after R2 fix): added CJK 3,195 chars (Traditional Chinese
  explanation layer); removed strings are the Portuguese explanation layer only.
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra=0, keydiff=[] (note-set equal).
  P8 answer min font 10.125 pt (above 9.75 pt floor); last answers baseline 1914.4 pt,
  ink bottom 1917.3 pt, footer baseline 1968 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired; re-run at takeover).
  boxtitle_check: 20 titles, 278 body lines, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL / 73 OBSERVE.
- pdftotext print vs web byte-identical (52,731 B plain; 107,985 B -layout), unchanged by
  JPEG passthrough and font_dedup.
- Print PDF 1,290,412 B: raw 7,205,612 B → flate q80 → font_dedup 1,290,412 B;
  render mean-abs-diff vs raw worst page 0.000159. (Above 1 MB: TC font subsets, same class
  as pt-zh-cn 1,183,858 B this week; recorded, not forced down in quality.)
- Web PDF 891,415 B: raw 1,954,279 B → flate **q80** 891,415 B; worst-page render diff
  0.000469 (≤0.0005 gate), so q80 kept (q85 candidate 905,721 B not used).
- pdffonts (web + print): Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK **TC**
  embedded subsets (reader layer TC face, Latin in Newsreader; no SC face). CJK→Latin
  junctions 400, min advance 1.000 em, 0 below 0.95 em; no tofu on cards.
- 8 cards viewed at takeover: no overflow/overlap/footer intrusion; badge pairing visible
  (P1 furniture + every footer 葡萄牙語正文/繁體中文講解); images credited as core;
  section heads match core (VIDA/CULTURA/ESPORTE/JOVENS/APROFUNDAMENTO/LÍNGUA/AVALIAÇÃO E RESPOSTAS).
- Render lock (R2-fix re-render): atomic mkdir, tight poll, claimed at attempt 1,111,519
  after 7,825 s wait, available 1,387 MB; render+webpdf+flate+dedup in one claim, own
  lock released. Other builders' locks never touched.
- Dates verified date -d (America/Sao_Paulo): 21 Dec Mon, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  29 Tue, 31 Thu, 1 Jan 2027 Fri, 4 Jan Mon.

## Files & SHA256
- 2026-w52-pt-zh-tw.text.md — 52,519 B — ef076977bf594289cdd021b9d2d8cfe0e67b6d5fa1c6f56c138f2eb0af6bcba8
- A-Lucerna-VOL9.pdf — 1,290,412 B — e25b7b0b05b4b3157ae4d0a705272a9522a62cfc447e03ae52c9854987e0c
- 2026-w52-pt-zh-tw.web.pdf — 891,415 B — 6ac942346de0a1de7e369674671ae4aa4cdb7963091f4f36e18f89714768f81f
- ABSTRACT.txt — 428 B — 6bb0216e77824b1703be49457ad50bbb8346954a871fcfc0898364114a0b4aa7

## Proofread
proofread-round1.md: builder self-check (not FINAL). PROOFREAD-R2.md: independent round,
2 findings, both fixed 2026-12-15 (see above) and cleanly re-rendered. A fresh independent
proofread round is still required (SOP §8.4) — not FINAL.
