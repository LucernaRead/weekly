# WEEKLY KIT — 2027-w01-ko-es (fan-out from core-ko, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** builder self-proofread round 1 complete, all gates green; **not
final** — a fresh full independent proofreading round follows (SOP §8).
No insert, no commit, no push, no index.json change (per brief).

Fan-out of core-ko (FINAL; core four SHA recomputed before work and matched
the dispatch: text 39,915 B
`18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`;
print 788,312 B
`71892fa62bdf70aaf537192c34611df4fd3d0b68b05e94440dc82500ccb95a78`;
web 1,502,737 B
`296d4a5d3e61314f5d37bbe055a78d2640a3fffb541400ca8ff05a881e6efec0`;
ABSTRACT 350 B
`2ecbed0540f224ff71c6048f765aa50caf806542ba962b2329b342bb8a0eceb8`).
Only the explanation layer was translated to Spanish (native rewrite,
concise); all Korean target content is byte-identical to the core except
the sanctioned translation keys Q137–139 and the Q140 stem direction
change (ES→KO). Reference edition: 2027-w01-ko-de (Build/repro +
Measurements followed; same 255-entry map shape, Spanish values;
furniture/type names per 2026-w53-ko-es).

## Spec

- 1950×2700, SOP §1.1 colours; Noto Serif/Sans CJK KR (Korean core, KR
  face), Newsreader (Latin explanation layer, `_D5_READER = "latin"`);
  no SC face, 0 Han ideographs on reader surfaces.
- Foot line: `Lucerna　SEMANARIO COREANO VOL.11　TEXTO EN COREANO　EXPLICACIONES EN ESPAÑOL`;
  page line `Página {n} de 8`; gloss prefix `Nota — `.
- 8 pages, 150 exercises (10/18/18/18/18/18/12/38; A2 50 / B1 73 / B2 27),
  numbering 1–150, P8 answers from registry; model 154 chars.
- Images: same 6 printed PD/CC0 files as core (`assets/CREDITS.md`).
- Contents identical to core-ko (P1 ice festivals, P2 Sohan/lights/Seollal
  tickets, P3 Golden Disc Hanoi, P4 KBL/V-League, P5 jeongsi/Samsung/LG
  CES, P6 car-tax chart, P7 -에/-부터-까지/-회/-팀 + clinic + 8 verbatim
  quotes with Spanish translations, P8 exam + 150 answers).
- Trend/facts: core research `hidden_files/w01/trend-ko.md`; weekdays
  re-verified `TZ='Asia/Seoul' date -d` (Jan 4 Mon – Jan 10 Sun, Jan 15
  Fri, Jan 16 Sat, Jan 20 Wed, Jan 31 Sun, Feb 1 Mon, Feb 5 Fri, Feb 7
  Sun — all as printed). No new facts in the Spanish layer.
- Map: 255 entries / 488 literal replacements, count-verified two-phase
  (`scratch-fanout-ko-es/map.json` + `apply_map.py`).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-es`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ko-es`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB, own lock only, 1s poll).

```
python run.py                       # TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-es 2027-w01-ko-es.text.md \
  "Lucerna Semanario coreano VOL.11 — Festivales de hielo · Sohan · Golden Disc"
sh <scratch>/render_driver.sh       # render.py + webpdf.py, lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL11.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL11-web.pdf
python tools/freeze.py baseline --build <core> --core-svg <core>/svg --out <scratch>/freeze-base
python tools/freeze.py diff --core-svg <core>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python tools/p8.py extract --p8 svg/p8-siheom.svg --total 150
python tools/p8.py compare --core-p8 <core>/svg/p8-siheom.svg --edition-p8 svg/p8-siheom.svg --total 150
python tools/occlusion_audit.py svg/ --core <core>/svg
python tools/boxtitle_check.py <edition> --json-dir <scratch>
python tools/spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py
```

## Measurements (2026-12-28)

- text.md: 40,481 B, 562 items, pages 1–8,
  sha256 `12620789eec9adb595bb4fcf494e5e650389a34f423fa20da33438ff3f32c762`.
  0 Han, 0 U+FFFD, 11 TO-FILL markers.
- print PDF (slimmed): 664,125 B (<1MB),
  sha256 `dd2df50c8c2916a34e6aabc521a9c1e78d6e92616152fd5afd680e4d45ce57b0`.
  Raw 8,464,172 B → flate_to_jpeg q80 → font_dedup.
- web PDF (slimmed): 1,210,424 B (<7MB),
  sha256 `efdeb921e7de8c89b8e428fc0a0636c423e974d0996889ff449ff481e82c1a18`.
  Raw 2,209,915 B → flate_to_jpeg q80.
- ABSTRACT.txt: 503 B, Spanish single line, no ASCII double quotes,
  sha256 `7295ab34dae78609d2766618aa39f0a49a2b13864fdbbb1ee552e18eeb6905c1`.
- pdftotext print = web byte-identical, 51,330 B (>0); raw vs slimmed
  text byte-identical both. Raster mean-abs diff raw vs slimmed 100dpi:
  print max 0.000081, web max 0.000303 (≤0.0005). 8 pages, 1462.5×2025 pt.
- Registry: TOTAL 150; by type Completar 48, Opción múltiple 52,
  Emparejar 16, Texto con huecos 13, Formar frases 8, Transformar 4,
  Verdadero o falso 4, Traducir 4, Escribir 1.
- Flow ends: P1 headline 1706/1828, weekend 2212/2290, quiz 2491/2540;
  P2 feature 1196/1540, ex 2309/2580; P3 826/1560, ex 2146/2580;
  P4 1008/1180, ex 2053/2580; P5 1239/1560, ex 2255/2580;
  P6 1130/1180, ex 2165/2580; P7 a2 1023, b1 1053, b2 1056, col3 1715.32,
  teaser 2457.32; P8 ex 403/1252, keys 2428/2540. Zero warnings.
- P8 last answer baseline 1886.19 pt (footer 1968.0 pt); P8 answer min
  font 9.975 pt (floor 9.75); p1–p4/p7 min 11.625, p5–p6 12.75 (PyMuPDF).
- Fonts (pdffonts print + web): Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — no SC face. D2 boundaries intact in cards
  (`(DDP)의`, `KBL 경기`, `V리그`, `CES 2027`, `25,000원`).

## Gate results

- run.py rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- freeze baseline 8/8 byte-identical, core SVGs unchanged.
- freeze diff: added CJK = 5 chars, all P7 Korean quoted in Spanish
  clinic/pattern notes (날/에/기/팀/전) — adjudicated legitimate;
  added Latin strings 477 (map values / re-wraps / answer lines).
- p8 extract 150/150; compare CLEAN (missing=[], extra=0,
  keydiff=[137,138,139] translation keys).
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 97 titles, 1075 body lines, 0 DEFECT/OBSERVE/marginal.
- spill_sweep 53 boxes, 0 SPILL (403 OBSERVE, adjudicated non-spill).
- check_core gloss fails 0, P7 quotes 8/8 verbatim, orphan 0;
  check_gloss fails 0.
- Leakage scan 0 hits (译注/VOL.10/2026-w53/ko-zh-cn/TODO/FIXME/SOP/
  proofread/occlusion/core-ko) in text.md + ABSTRACT; TO-FILL exactly 11.
- Visual: all 8 cards viewed — no overflow, overlap, truncation, wrong
  image, or footer intrusion.

## TO-FILL (carried from core, 11 markers = 10 items, wording unchanged)

P2 Inje decision [2027-01-04]; P5 Samsung contents [2027-01-05];
P5 LG contents [2027-01-06]; P2 weekend forecast [2027-01-08];
P3 Golden Disc broadcast channel + stage order [2027-01-09 ×2];
P2+P6 Seollal ticket date, P3 winners, P4 KBL times/results,
P4 V-League schedule [2027-01-10 ×5].

## Items needing a coordinator decision

1. Q140 is ES→KO ('El festival dura de viernes a domingo. → ___', Korean
   key); Q137–139 KO→ES with Spanish keys. Parallel to ko-de; deliberate.

## Files

`2027-w01-ko-es.text.md`, `Lucerna-VOL11.pdf`, `Lucerna-VOL11-web.pdf`,
`ABSTRACT.txt`, `WEEKLY-KIT.md`, `SYNC-LOG.md`, `proofread-round1.md`,
`svg/` (8), `cards/` (8), `content*.py`, `bslib4.py`, `svglib.py`,
`run.py`, `render.py`, `dump_reg.py`, `textmd.py`, `check_core.py`,
`check_gloss.py`, `assets/`. Scratch: map.json, apply_map.py,
render_driver.sh, logs, gate outputs, raw renders, core-copies/.
