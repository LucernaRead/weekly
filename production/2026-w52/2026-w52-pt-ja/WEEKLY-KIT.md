# WEEKLY KIT — 2026-w52-pt-ja (fan-out from core-pt, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** built, rendered, all gates green; builder self-proofread round 1
done with 14 takeover fixes (`proofread-round1.md`, `FIX-LOG.md`);
**not final** — independent round 2 findings (5 items, 7 locations)
were fixed and re-rendered 2026-12-15 (see FIX-LOG.md); a fresh
independent proofreading round follows (SOP §8.4). No insert, no commit, no push, no index.json change
(per brief; parent handles those).

Fan-out of core-pt (round-3 independent FINAL; core four SHA re-verified
before work — see SYNC-LOG.md). Only the explanation layer was translated
to Japanese (map.json, 199 entries, 426 replacements, two-phase apply);
all Portuguese target content is byte-identical to the core — registry
keys 150/150 same strings, zero key changes. The first builder was
drained waiting for the render lock; the takeover builder re-verified,
fixed, re-ran gates, and rendered (2026-12-14).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin)
  + Noto Serif/Sans CJK **JP** face (`svglib.py` `_jp_index`, CJK
  `-kern` measurement fix, kinsoku wrap). Masthead: `A Lucerna`
  (Portuguese feminine article, SOP §1). Head lines:
  `VOL. 9　第9号` / `毎週ポルトガル語で　本文はポルトガル語、解説は日本語` /
  `2026年12月21日〜27日` /
  `ポルトガル語週刊　VOL.9　O VERÃO　O NATAL　A MEGA DA VIRADA`.
  Foot line: `A Lucerna　ポルトガル語週刊 VOL.9　ポルトガル語本文　日本語解説`;
  page line: `{n} ページ（全8 ページ）`.
- 8-page ladder (§4) and contents identical to core-pt: P1 capa «Natal de
  chinelo» / P2 vida (ceia, panetone) / P3 cultura (Gramado, Lisboa,
  Multishow) / P4 esporte (férias no Brasil, Liga Portugal, São
  Silvestre) / P5 jovens (cinema, férias) / P6 aprofundamento (El Niño,
  varejo, Mega) / P7 língua (datas, ir+infinitivo, futuro do subjuntivo)
  / P8 avaliação e respostas.
- 150 exercises, unified numbering, P8 answers from the registry (§5);
  Q150 key `Texto modelo abaixo` (same string as core), note
  `モデル文は下（86語）`.
- Images: same PD/CC0 files as core (credits/md5 in core KIT §7);
  captions in Japanese, credit lines as core.
- Print PDF: CairoSVG render + `flate_to_jpeg.py --quality 80` +
  `font_dedup.py`. Web PDF: `tools/webpdf.py` + flate q80 (q85 also
  measured, see Measurements); text layer byte-identical to print.

## Translation scope

- Japanese: masthead/foot/page furniture, gloss prefix `解説`, all
  glosses and bridges, exercise instructions and type names
  (文の完成 74 / 選択 49 / 語彙 12 / 文を作る 7 / 正誤 3 / 書きかえ 4 /
  作文 1), all 150 answer-key notes, photo captions, word-of-the-week
  explanation, four «あなたは？» prompts, P7 word box, reader-letter
  label/disclosure, ABSTRACT.txt. `feriado prolongado` = 長い週末.
- Portuguese (byte-identical): articles, headlines, stems, options,
  match definitions, keys, facts, box/section titles, P7 teaching
  paragraphs and error clinic, example letter, model text, next-week
  strip, both TO-FILL markers verbatim.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-ja`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ja`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(driver `render_takeover.py` in scratch: 0.02-s foreground poll, atomic
mkdir claim, ≥500 MB available gate, release only own lock).

```
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ja/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python -u /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ja/render_takeover.py
# gates (tools in /home/hatch/workspace/weekly-git/tools/)
freeze.py baseline --build ../production/2026-w52/core-pt --core-svg ../production/2026-w52/core-pt/svg
freeze.py diff --core-svg ../production/2026-w52/core-pt/svg --edition-svg ../production/2026-w52/2026-w52-pt-ja/svg
p8.py compare --core-p8 ../production/2026-w52/core-pt/svg/p8-avaliacao.svg --edition-p8 ../production/2026-w52/2026-w52-pt-ja/svg/p8-avaliacao.svg --total 150
occlusion_audit.py ../production/2026-w52/2026-w52-pt-ja/svg --core ../production/2026-w52/core-pt/svg
boxtitle_check.py ../production/2026-w52/2026-w52-pt-ja
spill_sweep.py ../production/2026-w52/2026-w52-pt-ja
```

## Measurements (2026-12-14, final build)

- Print PDF: `A-Lucerna-VOL9.pdf` · **1,194,006 B** · 8 pp ·
  1462.5×2025 pt · sha256
  `a004e39996c900c06ec6627ba85ddec35e97574e5495c64f837989727fe2565b`
  (raw 10,476,883 → flate q80 5,941,783 → font_dedup 1,194,006;
  render mean-abs-diff raw vs slim worst page 0.000160).
- Web PDF: `2026-w52-pt-ja.web.pdf` · **840,912 B** · 8 pp ·
  **55,129 bytes of text** · sha256
  `7345bc93a5ac522ac7a799758c7bace5e398aa80838a9ac6ec84d223d55a2b87`
  (raw 1,903,776 → flate q80 840,912; worst-page render diff 0.000469,
  within the 0.0005 gate at q80, so q80 shipped; q85 measured
  855,218 B, worst 0.000118, not needed).
- Text layer: print vs web pdftotext 55,129 B each, diff 0 (plain);
  113,286 B each, diff 0 (`-layout`). TO-FILL in print text: exactly 2.
- text.md: **54,823 B**, sha256
  `df9810e2a5a6f69be6d3dd7018710e927caaa981f51f9e145e350b78fa300410`
- ABSTRACT.txt: **536 B** (Japanese, single line, no ASCII double
  quotes), sha256
  `79ab5b3a9903b6c864cacda424bdadfd214f6477361db6375109fa534ded704f`
- Registry: TOTAL 150; A2 48 / B1 71 / B2 31; by page
  10/18/18/18/18/18/12/38; model words 86.
- Flow ends (final): P1 headline 1728/1828, tv 2184/2300, quiz
  2559/2560; P2 feature 1483/1540, ex 2338/2580; P3 main 1361/1560,
  ex 1765/2580; P4 main 959/1080, ex 2066/2580; P5 main 1416/1560,
  ex 1802/2580; P6 main 1431/1520, ex 2421/2580; P7 a2 1315, b1 1190,
  b2 1246 (/1560); P8 ex 910/1252, keys col 3 y=2549/2560. Zero FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 answer min font **10.125 pt** (PyMuPDF print PDF p.8; floor
  9.75 pt, = core). Lowest non-footer baseline 1913.9 pt (keys tail);
  footer line at 1947 pt.
- Junction scan (print PDF): CJK→Latin 305 junctions, min advance
  1.000 em, 0 below 0.95 em — no negative-gap overlap. Latin→CJK most
  negative bbox gaps are fullwidth punctuation ink boxes （、。＋)
  with positive advances.
- Render (round-2 fix): lock claimed 2026-12-15T06:19:34Z by the
  same-edition holder w52-pt-ja-fix-takeover2 (1,203 MB available,
  atomic mkdir claim), render.py + webpdf.py + flate q80/q85 +
  font_dedup rc 0, q80 chosen (worst 0.000469 ≤ 0.0005; q85 worst
  0.000118 recorded), lock released by owner 06:33Z. Takeover
  re-verified all gates on this render.
- SVG sha256: p1 `d2712b3f4eb9eec5f41dbe135c4cddfc997e8d8d7d55c07b98fda4be5816dd9e`
  · p2 `512e07ebf348918b86fd7add29e2d91cff3a57db9db7a87ece94324be6cf6e19`
  · p3 `17df847678d6b4f4b439f2c2c771abcebc0a25b836acb0366cbb694f3273ecd0`
  · p4 `190016d1179c017adf31575ce6ccf3956cf180b7f3ed16990e01cf1a96698dae`
  · p5 `73bfd21d9e683986a81fa2aad4ff8249825d69cfcb0f05fdafe7731126b0b922`
  · p6 `7d3b6b5be789d5b7653f4e4baf904ed47864aa2efaa05c6dac1fff6c07ab018d`
  · p7 `aa85f10a4af81aa0f8f41997a1e2b1ac15b7f64c4c0e2f95f94c8a6b2cf0f7d0`
  · p8 `be453e9d5c4fe71fcb42d01c0b7cac0a71543534d273e5ec30e9606a618cab4d`

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150 (levels/pages/types above).
- `freeze.py baseline` (core): **8/8 SVGs byte-identical**, core
  integrity re-hash unchanged.
- `freeze.py diff` (core vs edition): added CJK 3,938 chars (Japanese
  explanation layer), added Latin strings 325 (re-wrap fragments /
  furniture). Identical-to-core string audit: every remaining
  Portuguese string is core layer (article/stem/option/key/title/
  credit/TO-FILL); the one explanation leak found (`Vamos praticar`)
  was fixed.
- `p8.py compare`: **CLEAN** (core 150 noted, edition 150 noted,
  missing=[], extra=0, keydiff=[]).
- `occlusion_audit.py`: **0 flags** (selftest OK; core 0; NEW 0).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE, 0 marginal (20 titles,
  286 body lines).
- `spill_sweep.py`: **0 SPILL**, 73 OBSERVE (core class).
- kinsoku scan: **0 flags**.
- pdftotext print vs web: byte-identical (above). pdffonts print/web:
  Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK **JP** only —
  0 SC/TC/KR faces.
- Visual: all 8 cards viewed after the final render — no overflow,
  overlap, truncation or footer intrusion; Japanese glosses/captions
  fit; images and credits match; TO-FILL markers visible on P4 as in
  core; P8 answers legible to the footer.
- Leakage scan: TO-FILL exactly 2; no TODO/FIXME; `Vamos praticar` /
  長連休 absent from sources.

## TO-FILL (carried from core, verbatim)

1. **P4 Intercontinental final result** (Paris Saint-Germain × Mamelodi
   Sundowns, Wed 16 December, after the 14 December press time):
   `[TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro]`
2. **P4 Liga Portugal results 21, 22 and 27 December**:
   `[TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]`
   No exercise depends on either result. Fill at closing review from
   official sources (FIFA / Liga Portugal).

## Files

- `2026-w52-pt-ja.text.md` (54,823 B) · `A-Lucerna-VOL9.pdf` (print) ·
  `2026-w52-pt-ja.web.pdf` (web, text layer) · `ABSTRACT.txt` (536 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `FIX-LOG.md` ·
  `proofread-round1.md` (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/`, `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `gates_core.py`
  (core copy, Portuguese checks — not re-run for this fan-out)
- Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ja/`:
  map.json (199 entries), gen/apply/fix scripts, build/gate/render logs,
  freeze/p8/occlusion/boxtitle/spill outputs, junction/kinsoku scanners,
  pdf_diff.py. Fat/slim PDF intermediates removed after measurement
  (final PDFs are in the edition dir).
