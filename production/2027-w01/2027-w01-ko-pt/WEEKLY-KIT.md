# WEEKLY KIT — 2027-w01-ko-pt (fan-out from core-ko, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** builder self-proofread round 1 complete, all gates green; **not
final** — a fresh full independent proofreading round follows (SOP §8).
No insert, no commit, no push, no index.json change (per brief).

Fan-out of core-ko (core four SHA recomputed before work and matched the
dispatch: text 39,915 B
`18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`;
print 788,312 B
`71892fa62bdf70aaf537192c34611df4fd3d0b68b05e94440dc82500ccb95a78`;
web 1,502,737 B
`296d4a5d3e61314f5d37bbe055a78d2640a3fffb541400ca8ff05a881e6efec0`;
ABSTRACT 350 B
`2ecbed0540f224ff71c6048f765aa50caf806542ba962b2329b342bb8a0eceb8`).
Only the explanation layer was translated to European Portuguese (native
rewrite, concise); all Korean target content is byte-identical to the core
except the sanctioned translation keys Q137–139, the Q140 stem direction
change (PT→KO), and the masthead subtitle furniture line replaced by the
pairing badge. Reference editions: 2027-w01-ko-es (map shape, build/gates)
and 2027-w01-ja-pt + tables.json pt column (furniture/type names).

## Spec

- 1950×2700, SOP §1.1 colours; Noto Serif/Sans CJK KR (Korean core, KR
  face 1), Newsreader (Latin explanation layer, `_D5_READER = "latin"`);
  no SC face, 0 Han ideographs on reader surfaces.
- Masthead badge: `TEXTOS EM COREANO　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO
  PARA OS LEITORES PORTUGUESES`; foot line `Lucerna　SEMANÁRIO COREANO
  VOL.11　TEXTOS EM COREANO　EXPLICAÇÕES EM PORTUGUÊS`; page line
  `Página {n} de 8`; gloss prefix `Nota — `.
- 8 pages, 150 exercises (10/18/18/18/18/18/12/38; A2 50 / B1 73 / B2 27),
  numbering 1–150, P8 answers from registry; model 154 chars.
- Images: same 6 printed PD/CC0 files as core (`assets/CREDITS.md`).
- Contents identical to core-ko (P1 ice festivals, P2 Sohan/lights/Seollal
  tickets, P3 Golden Disc Hanoi, P4 KBL/V-League, P5 jeongsi/Samsung/LG
  CES, P6 car-tax chart, P7 -에/-부터-까지/-회/-팀 + clinic + 8 verbatim
  quotes with Portuguese translations, P8 exam + 150 answers).
- Trend/facts: core research `hidden_files/w01/trend-ko.md`; weekdays
  re-verified `TZ='Asia/Seoul' date -d` (Jan 4 Mon, 5 Tue, 8 Fri, 9 Sat,
  10 Sun, 15 Fri, 16 Sat, 20 Wed, 31 Sun, Feb 1 Mon, 5 Fri, 7 Sun,
  9 Tue — all as printed). No new facts in the Portuguese layer.
- Map: 256 entries / 489 literal replacements, count-verified two-phase
  (`scratch-fanout-ko-pt/map.json` + `apply_map.py`).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-pt`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ko-pt`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Build ran in scratch copy (`scratch/build`, OUT/BASE/ED repointed), never
in the edition dir; svg/cards/text.md copied back. Render lock:
`/home/hatch/workspace/weekly-git/tools/render.lock.d` (atomic mkdir +
owner.txt, MemAvailable ≥500MB, own lock only, foreground poll).

```
python run.py                       # TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-pt 2027-w01-ko-pt.text.md \
  "Lucerna Semanário Coreano VOL.11 — Festivais de gelo · Sohan · Golden Disc"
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

- text.md: 40,421 B, 562 items, pages 1–8,
  sha256 `84738bb47b4cdbf633945ff74fab6999ad3086acf6266c36d6a018a832d2670b`.
  0 Han, 0 U+FFFD, 11 TO-FILL markers.
- print PDF (slimmed): 666,970 B (<1MB),
  sha256 `20e500da03296ae6cb74cfe986a117ee6552c6b7b23a64364bdab6749a8ae186`.
  Raw 8,466,241 B → flate_to_jpeg q80 → font_dedup.
- web PDF (slimmed): 1,212,543 B (<7MB),
  sha256 `f44312aa325a10c70abf26f28cfb286f5ab91eb95177a9d7e2aa7d8d7366d065`.
  Raw 2,212,034 B → flate_to_jpeg q80.
- ABSTRACT.txt: 509 B, Portuguese single line, no ASCII double quotes,
  sha256 `e7dbcaa9d3a7b1ee3039f42b21b5ec60808d3b3e33fba06c4d098de61ffabcac`.
- pdftotext print = web byte-identical, 51,365 B (>0); raw vs slimmed
  text byte-identical both. Raster mean-abs diff raw vs slimmed 100dpi:
  print max 0.000081, web max 0.000303 (≤0.0005). 8 pages, 1462.5×2025 pt.
- Registry: TOTAL 150; by type Completar frases 48, Múltipla escolha 52,
  Emparelhar 16, Completar o texto 13, Construir frases 8, Transformar
  frases 4, Verdadeiro ou falso 4, Traduzir 4, Redação 1.
- P8 last answer baseline 1886.19 pt (footer 1968.0 pt); P8 answer min
  font 9.975 pt (floor 9.75); p1–p4/p7 min 11.625, p5–p6 12.75 (PyMuPDF).
- Fonts (pdffonts print + web): Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — no SC face. D2 boundaries intact in cards
  (`(DDP)의`, `KBL 경기`, `V리그`, `CES 2027`, `25,000원`).

## Gate results

- run.py rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- freeze baseline 8/8 byte-identical, core SVGs unchanged.
- freeze diff: added CJK = 5 chars, all P7 Korean quoted in Portuguese
  clinic/pattern notes (날/에/기/팀/전) — adjudicated legitimate;
  added Latin strings 477 (map values / re-wraps / answer lines). P1 CJK
  count drops by the replaced Korean subtitle furniture line (badge swap).
- p8 extract 150/150; compare CLEAN (missing=[], extra=0,
  keydiff=[137,138,139] translation keys).
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 97 titles, 1076 body lines, 0 DEFECT/OBSERVE/marginal
  (one initial DEFECT, P2 'Antevisão do Seollal' +10.7px, shortened to
  'Seollal em breve', rebuilt and re-rendered).
- spill_sweep 53 boxes, 0 SPILL (402 OBSERVE, adjudicated non-spill).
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

1. Q140 is PT→KO ('O festival dura de sexta a domingo. → ___', Korean
   key); Q137–139 KO→PT with Portuguese keys. Parallel to ko-es/de;
   deliberate.
2. Masthead subtitle furniture line replaced by the pt pairing badge
   (es-pt precedent); Korean core otherwise byte-identical.

## Files

`2027-w01-ko-pt.text.md`, `Lucerna-VOL11.pdf`, `Lucerna-VOL11-web.pdf`,
`ABSTRACT.txt`, `WEEKLY-KIT.md`, `SYNC-LOG.md`, `proofread-round1.md`,
`svg/` (8), `cards/` (8), `content*.py`, `bslib4.py`, `svglib.py`,
`run.py`, `render.py`, `dump_reg.py`, `textmd.py`, `check_core.py`,
`check_gloss.py`, `assets/`. Scratch: map.json, make_map.py, apply_map.py,
render_driver.sh, logs, gate outputs, raw renders, build/.
