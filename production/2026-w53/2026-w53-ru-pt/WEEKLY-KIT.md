# WEEKLY-KIT — 2026-w53-ru-pt

Edition: Russian target × Portuguese reader (European Portuguese), VOL.10,
week 28 December 2026 – 3 January 2027. Slug `2026-w53-ru-pt`.
Builder self-proofread only (proofread-round1.md) — NOT FINAL; an
independent proofread round is still required before insert.
Not published: no insert/commit/push, index.json untouched.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified at start, all match core KIT:
  text `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
  (74,218 B); print `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
  (524,991 B); web `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
  (566,176 B); ABSTRACT `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`
  (658 B).
- Reference editions: published W53 `2026-w53-de-pt` (Portuguese
  furniture/ABSTRACT frame), published W53 `2026-w53-ru-en` and
  `2026-w53-ru-it` (explanation-layer scope), W52 `2026-w52-ru-pt`
  (same-slug furniture, VOL.9→10: footer `SEMANÁRIO RUSSO VOL.10`,
  gloss prefix `Nota — `, type labels, formal imperative).
- Excerpt for insert: copy verbatim from published donor ru-en/ru-it
  frontmatter (exercises 150): "В четверг, 31 декабря, Новый год придёт
  одиннадцать раз. Сначала полночь наступит на Камчатке. Последним
  Новый год встретит Калининград."
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ru-pt/`
  (gen_map.py, map.json 331 entries/338 replacements, apply_map.py
  two-phase count-verified, gate/render logs, qc/ crops; stale core
  artefacts moved to scratch `stale-core/`, not deleted).

## Translation conventions (explanation layer only)

Frozen byte-identical: Russian articles, headlines, stems, options,
matching lefts/rights, keys, model text, box bodies/titles not listed
below, TO-FILL markers (10, 1:1), source line
«По российским СМИ, декабрь 2026 г.» verbatim. Source diff vs core:
340 changed lines, all explanation-layer/furniture (content12 70,
content34 72, content56 85, content7 45, content8 55, bslib4 6,
svglib 1 [_D5_READER cjk→latin], render 2, ru_textmd 4;
run.py/dump_reg.py/check_core.py identical).

Translated into native European Portuguese (formal imperative
Leia/Complete/Escolha/Forme/Ligue/Olhe/Responda/Transforme/Reformule/
Escreva, as W52): bridges/glosses (Russian headword kept, `Nota — `
prefix), vocab lists, queries, sports words, clinic notes, reader-letter
disclosure, golden-sentence glosses (`Página N`), captions + credits,
bylines (`Redação da Lucerna　Nível: …`, P4 `Redação desportiva…`),
bilingual band/box heads with U+3000, badge
`TEXTO EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS`, footer
`Lucerna　SEMANÁRIO RUSSO VOL.10　TEXTO EM RUSSO　EXPLICAÇÕES EM
PORTUGUÊS` + `Página {n} de 8`, answers head/note, `— PÁGINA {pg} —`,
text.md headings `Página`/`Respostas`/`Diagrama (rublos por mês)`.

- Type labels: Completar 54 / Escolha 55 / Associação 20 / Frases 12 /
  Transformar 4 / Reformular 4 / Redação 1 (W52 ru-pt labels).
- Qualifiers preserved: `cerca de 5,2 milhões` (Q65),
  `a partir dos seis anos` (Q30), `até 27 de junho` / `até 10 de
  janeiro` (Q33/Q146), `mais tarde do que o habitual` (P2 caption),
  `um dia de descanso transferido`, `ainda não é um facto`
  (запланировано gloss), `Valores federais definidos por lei; as
  pensões não mudam em janeiro`, `Sem cartas verdadeiras: exemplos da
  redação. Promessa: VOL.11.`, ABSTRACT `mais de cinco milhões`.
- Transliteration in Portuguese notes only: Kamchatka, Caliningrado,
  Iaroslavl, Novosibirsk, Vologda, Masha, Cheburashka, Pai Gelo.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ru-pt
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY dump_reg.py                 # registry
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w53-ru-pt.text.md "VOL.10 · Russian text · Portuguese explanations"
    # render only under shared render lock + MemAvailable >= 500 MB:
    $PY render.py                   # cards + raw print PDF
    $PY ../../../tools/jpeg_passthrough.py <raw-print> . <slim>
    $PY ../../../tools/font_dedup.py <slim> Lucerna-VOL10-ru-pt.pdf
    $PY ../../../tools/webpdf.py svg <web-raw>
    $PY ../../../tools/flate_to_jpeg.py --quality 80 <web-raw> Lucerna-VOL10-ru-pt.web.pdf

Render lock claimed atomically (mkdir + owner.txt read back, only own
lock released; MemAvailable 612,684 kB at first claim, 741,692 kB at
final render claim). One render chain was killed by a service restart
during webpdf; its own stale lock (owner marker ours, pid dead) was
released and the web step re-run under a fresh claim. Foreign locks
never touched.

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  By page 10/18/18/18/18/18/12/38; A2 41 / B1 84 / B2 25; model 89 words.
- check_core.py: golden 8 ×2, BAD 0, gloss fails 0, orphan [], one
  same-baseline collision p1 y=1712 'полночь' vs '»' (as core; card clean).
- occlusion_audit.py svg: selftest OK (6 planted classes fired), 0 flags
  (after shortening P7 disclosure line that crossed a rule, and P2
  обещание definition that overflowed its word box — both found on
  cards, fixed, re-rendered).
- boxtitle_check.py: 77 titles, 856 body lines, 0 DEFECT / 0 OBSERVE
  (P1 `NESTE NÚMERO` head reduced 24→21 after 1 DEFECT).
- spill_sweep.py: 37 boxes, 188 candidates, 0 SPILL.
- p8.py compare vs core: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (P8 note-set equal to core,
  full coverage). P8 answer min font 9.75 pt; last small-text baseline
  1907.96 pt (footer rule 1947 pt, page height 2025 pt).
- Answers three-way: registry keys/page/level vs core identical 150/150
  except #150 writing label translated; P8 printed keys = core
  (p8.py keydiff=[]); text.md answers appendix 150 lines.
- freeze.py baseline: 8/8 SVGs byte-identical on re-run, core unchanged.
- freeze.py diff core→edition: rc 0; added CJK only U+3000 ×47
  (furniture separators); added Latin 457 strings = Portuguese layer;
  added strings containing Cyrillic: 4 match headwords only
  (забег/дистанция/финиш/перерыв, already core words). Removed strings
  are Russian explanation layer / re-wrapped lines; source diff proves
  no article/headline/stem/key/TO-FILL line changed (zero drift).
- Cyrillic seam scan, both directions, on rendered PDFs: pattern scan
  of pdftotext + text.md (space-before-punct / glued Latin↔Cyrillic /
  period-swallowed / comma-glued / digit-glued) all 0 except 2 frozen
  core `___ .` fill-blank stems (identical in core); geometry scan
  (PyMuPDF chars, baseline-grouped): 49 Cyrillic↔Latin space seams,
  width/size min 0.240 median 0.243 max 0.313, 0 collapsed/glued/
  overlap flags, print and web identical. Zoom crops in scratch qc/
  (P1 top strip, P2 word box before/after, P8 answer 80 — space present).
- .text.md internal-semantics grep: word-boundary serif/sans, colour
  codes, font names (Newsreader/Noto/Unifraktur/CJK), `saved,`,
  `exercises so far`, `TOTAL exercises`, `MODEL words`, flow tag,
  SOP/proofread/lint/scratch/occlusion/freeze: 0 hits. Adjacent
  duplicate (wrap) lines 0; repeated heads/bridges are by design.
  TO-FILL ×10; `Пояснение` 0.
- pdftotext print vs web: byte-identical, 64,856 B each (cmp clean);
  TO-FILL ×10, footer `Página N de 8` ×8, `SEMANÁRIO RUSSO VOL.10` ×8.
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF: raw 3,240,151 → jpeg_passthrough (A4 150 PPI) 622,225 →
  font_dedup 575,882 B. Render diff raw vs final (72 dpi grey mean
  abs) max page p1 0.001359, mean 0.000474 (passthrough downscale,
  same as ru-en; text layer byte-identical).
- Web PDF: webpdf raw 1,382,985 → flate_to_jpeg q80 601,592 B; render
  diff max page 0.000363, mean 0.000124 (≤0.0005 gate).
- pdffonts: print 53 subsets, web 58 subsets (Newsreader / Noto Sans /
  Noto Serif / UnifrakturMaguntia / CJK SC subsets for U+3000 only),
  all embedded; Cyrillic in Noto Serif/Sans, Latin reader layer in
  Newsreader/Noto Sans. No font-subset explosion.
- 8 cards viewed in full: no overflow/overlap/footer intrusion after
  fixes; images/credits as core (P1 Red Square snow CC0, P2 rink
  pavilion CC0, P7/P8 Bilibin Morozko public domain).
- Weekdays re-verified (`date -d`, Europe/Moscow): 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu,
  9 Sat, 10 Sun, 11 Mon, 14 Thu — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w53-ru-pt.text.md` — 69,750 B —
  `9065d9b015eb6d60a8eeb7106502501413acfad4a2345895522f2bedd9706602`
- `Lucerna-VOL10-ru-pt.pdf` (print) — 575,882 B —
  `c932411d8e093287c3fe3fa55eb303941dd817cd9541ba304ca70dac7551781c`
- `Lucerna-VOL10-ru-pt.web.pdf` (web, q80) — 601,592 B —
  `a0d83dce82962fbcce4ae148c9fa5d1c9d46a8487781802d9e08e92c6e662634`
- `ABSTRACT.txt` (Portuguese, one line, no ASCII double quotes) — 609 B —
  `01f6fdf4ba8ac8dfb36e416335af42e755756259d2ede59162943f83a1b92496`

## TO-FILL (10 markers, carried verbatim from core, none filled)

As core KIT list 1–10: P2 Vologda 3 Jan festival place/time; P2
official Moscow transport schedule night 31 Dec–1 Jan; P2 «Ледовая
Москва» final ticket prices; P3 four films' box office 1–3 Jan; P3
exact TV programme 31 Dec; P4 how many people ran 1 Jan; P4 table
number of participants 1 Jan; P4 table scores 30 Dec and 3 Jan; P4
scores of matches 30 Dec and 3 Jan; P5 exact Ded Moroz train stop
times this week. Grep-verified ×10 in text.md and pdftotext.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Fresh full
independent round still required before FINAL/insert (SOP §8.4).
