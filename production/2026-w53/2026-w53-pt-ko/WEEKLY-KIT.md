# WEEKLY KIT — 2026-w53-pt-ko (fan-out from core-pt, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; builder self-proofread round 1
done (see `proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json
(per brief; parent handles those).

Fan-out of core-pt (round-6 independent FINAL per pt-en KIT). Only the
explanation layer was translated to Korean, written natively (해요체);
all Portuguese target content (articles, headlines, stems, options, keys,
facts, model text, TO-FILL placeholders) is unchanged — registry
n/page/level/key identical to core 150/150, zero key changes.
References: 2026-w53-pt-en (translation scope), 2026-w52-pt-ko (Korean
furniture/types/instr), 2026-w53-de-ko Korean-column precedent.
Insert seed: exercises=150, excerpt verbatim from pt-en frontmatter:
«Na quinta, 31, o Brasil vira o ano de branco, na areia. Em Copacabana,
no Rio, são 13 palcos e mais de 70 shows gratuitos pela cidade.»

## Core reference (recomputed read-only at start, matches core KIT)

- text `2026-w53-pt-pt.text.md` 52,161 B · sha256 `2a171e7997822e59ec742ca0adf1e23e86430944f2145cd4ff1094a517ddaa91`
- print `A-Lucerna-VOL10.pdf` 880,475 B · sha256 `e76e468194caca20554f454a088aa3859e19c84e320eac86629447c1166b5780`
- web `2026-w53-pt-pt.web.pdf` 382,043 B · sha256 `008da2f65459a74bfb7a369ba1682163b584de6a8f222e0573d8e7c93b9dbf4e`
- ABSTRACT `ABSTRACT.txt` 448 B · sha256 `244e9be1cb7442987d0c938e9ffae1dac9b8f21c18a2cbd97a76548c47eb3c40`

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin)
  + Noto Serif/Sans CJK **KR** face only (`svglib.py` from W52 pt-ko:
  `_kr_index`, `_D5_READER="cjk"`, CJK `-kern` measurement, D2c/D2d
  junction guard); UnifrakturMaguntia masthead `A Lucerna`.
- Head lines: `VOL. 10　제10호` / `매주 포르투갈어로　본문은 포르투갈어,
  해설은 한국어` / `2026년 12월 28일–2027년 1월 3일`;
  `포르투갈어 주간지　VOL.10　O RÉVEILLON　A MEGA　A COPINHA`;
  badge `포르투갈어 본문, 한국어 해설 — 한국어 독자를 위한 판`.
  Footer: `A Lucerna　포르투갈어 주간지 VOL.10　본문은 포르투갈어
  해설은 한국어`; page line `제 {n} 면 / 총 8 면`. Gloss prefix `해설 — `.
- 8-page ladder and contents identical to core-pt: P1 capa A2 ex.1–10 ·
  P2 vida 11–28 · P3 cultura 29–46 · P4 esporte 47–64 · P5 jovens
  65–82 · P6 aprofundamento 83–100 · P7 língua 101–112 · P8 avaliação
  e respostas 113–150. 150 exercises, P8 answers from registry;
  Q150 note `모범 답안은 위 (90단어)`.
- Images: same PD/CC0 files as core (licences in core KIT); captions in
  Korean, credit lines unchanged.
- Print PDF: CairoSVG render + `flate_to_jpeg.py --quality 80` +
  `font_dedup.py`. Web PDF: `tools/webpdf.py` + flate q80; text layer
  byte-identical to print.

## Translation scope

- Korean: masthead/foot/page furniture, gloss prefix and all glosses
  (25 items + P1 vocabulary bridge), bridges, type names (문장 완성 74 /
  선택 49 / 어휘 12 / 문장 만들기 7 / 참/거짓 3 / 바꿔 쓰기 4 / 작문 1),
  instr labels (빈칸 채우기 / 문장을 만드세요 / 바꿔 쓰세요 / 답하세요 /
  단어와 뜻을 연결하세요 / 작문), word-of-the-week definitions (P1+P7),
  «당신은요?» prompts (P2–P5), photo captions (P1/P2/P3/P5/P7/P8),
  reader-letter label + disclosure (P7), P8 answers head + open-question
  bridge, all 150 answer notes, ABSTRACT.txt. Numbers keep Portuguese
  format inside Korean sentences (R$ 6,00; R$ 1.743; 51,79%).
- Portuguese (unchanged): articles, headlines, section/box heads, band
  subtitles, bylines, stems and options, matching definitions (rights),
  keys (150/150), facts and fact boxes, P7 teaching paragraphs and error
  clinic, example letter, quotes, next-week preview, model text, all 14
  TO-FILL placeholders verbatim.
- Map: 196 entries, 422 replacements (`scratch-pt-ko/map.json`, pairs in
  `pairs.py` EN→KO over the pt-en explanation layer, applied by
  two-phase count-verified `apply_map.py`, longest-first; build sources
  edited only via exec Python scripts).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-pt-ko`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-pt-ko`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

```
python <scratch>/apply_map.py      # two-phase verify-then-write
sh <scratch>/render_driver.sh      # lock + run.py + export_text +
                                   # render.py + flate q80 + font_dedup +
                                   # webpdf.py + flate q80
python freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline
python freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
python p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python occlusion_audit.py <edition>/svg --core <core-pt>/svg
python boxtitle_check.py <edition>
python spill_sweep.py <edition>
python <scratch>/checks.py         # P8 font/baseline + junction scan
```

Render 2026-12-22: lock claimed atomically 06:03:56Z (owner.txt
`w53-pt-ko-builder pid=41377`, verified own; MemAvailable 1,428,380 kB
at claim, 1,384,108 kB before render; ≥500 MB gate), released own lock
only. Earlier 5s-poll driver instance was stopped before claiming and
restarted with 1s poll; foreign locks never touched.

## Measurements

- Print PDF: `A-Lucerna-VOL10.pdf` · **951,545 B** (<1 MB) · 8 pp ·
  1462.5×2025 pt · sha256 `bf0731efd5dd01c945c649efb113f8fa7d008a39e419faebc5995b3b503ca6db`
  (render diff raw→final mean 0.000045, worst page 0.000096 ≤0.0005).
- Web PDF: `2026-w53-pt-ko.web.pdf` · **753,364 B** (<7 MB) · 8 pp ·
  **55,029 text bytes** · sha256 `4c770e0eae778b7d280a5446ae4c9bfc0b06eaeafd96c530ef13bcd7e08b2d0f`
  (raw 1,692,574 → flate q80 753,364; render diff mean 0.000164,
  worst 0.000469 ≤0.0005).
- Text layer: print vs web `pdftotext` 55,029 B each, byte-identical
  (plain and `-layout`, 110,666 B each). TO-FILL 14 in each.
- text.md: `2026-w53-pt-ko.text.md` · **54,543 B** ·
  sha256 `7a9fb86fbfb673c5b02a02ed06566bf31ec82a9d921c65501c82e848b88d26cd`
- ABSTRACT.txt: **554 B**, Korean single line, no ASCII double quotes ·
  sha256 `42bc3db08160dbda776ee670923517293e6182002a64123a22922560e16c9d64`
- Registry: TOTAL 150; A2 47 / B1 72 / B2 31; by page
  10/18/18/18/18/18/12/38; model words 90.
- P8 answer min font **10.125 pt** (PyMuPDF; floor 9.75 pt). P8 keys flow
  ended y=2430 (bottom 2560); last answer span bbox bottom 1906.9 pt.
- SVG sha256: p1 `e9fbf5fe6e72ed03c7ffd615b4f47da7f430e4379de3f364eee1b030d3dee87d` ·
  p2 `a6a6029b532d4c04b554c97eb27e06478c0b318862dbaebe560bd1a20803ed4c` ·
  p3 `fd0ae3594188a1c9953cfad4be05235790b06284b4870692a3c5b1fd2dcfb3b7` ·
  p4 `acca5cb95bb61a81e10c00fe1d02bc0f14204a3b731ca0a6d0b8988920bfbcda` ·
  p5 `3261f72fb60135ee5255b745b142dbe22052957eac666d24eb807acb5ff8e96c` ·
  p6 `c704c079587cc7b264761054f8b8c9e4e21e7aaddeff87b6ea80fba4bb722407` ·
  p7 `d241ab508c12861b13236c0bf1b629f3412de5f63f8859ce2675d7d686fb7d55` ·
  p8 `3f24e708ed7e24e4218cab4d8dc52dcb885a4425ab192b59a5ef553dfb1905c2`.

## Gate results (final build)

- `run.py`: rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- `freeze.py baseline`: **8/8 SVGs byte-identical**, core integrity
  re-hash unchanged.
- `freeze.py diff` (core vs edition): added CJK 3,442 chars = Korean
  explanation layer (adjudicated; reader-language only); added Latin
  strings 267 = run fragments split at Hangul boundaries (Portuguese
  headwords, VOL.10, quoted forms) — no new Portuguese core text, no
  English residue (grep-verified); removed strings are the Portuguese
  explanation originals only, no article/stem/key text removed.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, uncertain=[], keydiff=[]) — note-set equality.
  P8 notes crop viewed (`scratch qc/p8-notes-crop.png`): notes 1–150 all
  printed, no footer intrusion.
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired;
  core 0, NEW vs core 0).
- `boxtitle_check.py`: 20 titles, 461 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 31 boxes, **0 SPILL**, 94 OBSERVE.
- Registry vs core: n/page/level/key diffs [] (150/150); TO-FILL in SVG
  = 14 = core; `.text.md` internal-semantics grep = 0 hits (no
  serif/sans lines, colour codes, font names, SOP/proofread/lint/scratch
  terms; sole VOL.9 hit is the printed reader-letter disclosure);
  pairing badge on P1 head, footer pairing ×8.
- Junction scan (print PDF spans, bidirectional): 953 Hangul↔Latin
  junctions, min bbox gap −0.81 pt (43 negatives, em-dash/particle bbox
  artefacts as W52 pt-ko −0.77 pt; advances positive, D2d guard active);
  worst junctions visually separated on cards (Réveillon은, 31일).
- Dates/weekdays verified `date -d` (America/Sao_Paulo): 28 Dec Mon,
  29 Tue, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 11 Mon,
  18 Mon — all match print + ABSTRACT.
- `pdftotext` print vs web byte-identical (plain + layout); `pdffonts`
  both PDFs: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK
  **KR only**, emb/sub/uni = yes/yes/yes; no SC/TC/JP face.
- Visual: all 8 cards viewed one by one; no overflow, overlap, footer
  intrusion or clipped caption; KR glyph forms correct.
- `gates_core.py` is the core's Portuguese checker; not applicable,
  left as inherited.

## TO-FILL (carried from core, verbatim, 14 markers / 13 items)

1. P1: Mega da Virada drawn numbers and winners (1 Jan).
2. P2: federal ponto facultativo start time, 31 Dec.
3. P3: substitute act for Jorge & Mateus in Salvador.
4. P3: Lisbon metro minimum services / transport plan, 31 Dec.
5. P4: São Silvestre champions and times, 31 Dec.
6. P4: Copinha scores, 2 and 3 Jan.
7. P4: Benfica × Sporting derby result, 29 Dec.
8. P4: VOL.9 leftovers — Intercontinental Cup final result (16 Dec) and
   Liga Portugal results (21, 22, 27 Dec) [two markers].
9. P5: exact Brazilian release date of «Angry Birds 3» (31 Dec or 1 Jan).
10. P6: minimum-wage decree in the Diário Oficial.
11. P6: STF judgment on the 42-hour week.
12. P6: official time/programme of the 5 Jan inauguration ceremony.
13. P4 note: summary of the 29/31 Dec and 2/3 Jan results (items 5–7).
No exercise depends on any of these results; nothing pre-written.

## Files

- `2026-w53-pt-ko.text.md` (54,543 B) · `A-Lucerna-VOL10.pdf` (print) ·
  `2026-w53-pt-ko.web.pdf` (web, text layer) · `ABSTRACT.txt` (554 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `proofread-round1.md`
  (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/` (same as core), `content*.py`,
  `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `dump_reg.py`,
  `gates_core.py` (inherited core checker)
- Scratch (not in edition): pairs.py, map.json (196 entries),
  apply_map.py, export_text.py, render_driver.sh, checks.py, qc/ crops,
  run/render logs, freeze diff JSON, pdftotext outputs, raw/q80 PDFs.
