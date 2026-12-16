# WEEKLY-KIT — 2026-w52-ru-nl

Edition: Russian target × Dutch reader, VOL.9, week 21–27 December
2026 (Mon 21 – Sun 27; weekdays verified with `date -d`,
Europe/Moscow). Slug `2026-w52-ru-nl`. 8 pages, A2–B2, 150 exercises.
Russian core text with Dutch explanations (footer
`RUSSISCH WEEKBLAD VOL.9 / TEKSTEN IN HET RUSSISCH / UITLEG IN HET
NEDERLANDS`, page line `Pagina N van 8`). Lead: New Year countdown —
main tree done 22 Dec, Kremlin children's tree 25 Dec, 28–30 Dec
still work/school days.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
  (proofread-round4-independent on record). Core four SHA from core
  KIT: text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
  (74,591 B); print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
  (596,250 B); web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
  (569,015 B); ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`
  (700 B). Core not modified by this edition.
- Takeover build (2026-12-15): predecessor left the Dutch layer, 8
  SVGs, text.md and ABSTRACT, no cards/PDFs/KIT/proofread. Takeover
  verified the layer in full, fixed `svglib.py` `_D5_READER`
  cjk->latin, rebuilt, re-ran gates, rendered. See SYNC-LOG.md.
  Scratch: `hidden_files/w52/scratch-fanout-ru-nl/` (map.json,
  gen_map_nl.py, apply_map.py, takeover5 gate/render logs, raw PDFs).
- Russian core layer unchanged: articles, headlines, exercise
  bodies/options, matching items, keys, TO-FILL markers (19,
  verbatim, list-identical to core in text.md and PDF text layer).
- Not published: no insert, commit or push; `index.json` untouched.

## Dutch explanation layer

Glosses (`Uitleg — …`), bridges, instructions, types
(Aanvullen/Meerkeuze/Koppelen/Zinnen maken/Herschrijven/Anders
zeggen/Opstel), answer notes (Dutch dates, transliterated names),
captions (credits retained: Retired electrician CC0 x2, Bilibin
1932 public domain), band/box heads (Russian head + Dutch append),
P6 chart/calendar notes keeping both methodologies and
werkdagen/vrije dagen dates, golden-phrase notes keeping
dates/places, reader-letter disclosure with VOL.10 intact, answers
head `ANTWOORDEN PER PAGINA` + right note, footer and page line.
`bslib4.py`: footer, `Pagina {n} van {total}`, gloss prefix,
NOTE_RIGHT anchor. `svglib.py`: `_D5_READER = "latin"`.
ABSTRACT.txt Dutch, single line, no ASCII double quote, 603 B.

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Aanvullen 54, Meerkeuze 55, Koppelen 20, Zinnen maken
  12, Herschrijven 4, Anders zeggen 4, Opstel 1. Model essay 84 words.
- P8 answer minimum font size: 9.75 pt. Last answer span bbox
  bottom 1903.8 pt (`116. B — 24 december`), footer at ~1959 pt.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w52/2026-w52-ru-nl
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w52-ru-nl.text.md "Lucerna VOL.9 · Russische teksten · Nederlandse uitleg · Tien dagen tot de klokslagen: de bomen staan, de vakantie nog niet"

Render under the shared render lock
(`/home/hatch/workspace/weekly-git/tools/render.lock.d`, atomic
mkdir + owner.txt, MemAvailable ≥ 500 MB at claim — claimed at
904 MB — only own lock released): render.py (8 cards 1950×2700 +
print raw 2,507,138 B) → tools/jpeg_passthrough.py (print final) →
tools/webpdf.py (web raw 1,296,778 B, real text layer) →
tools/flate_to_jpeg.py on the web PDF. Web flate quality: q80 gave
page-1 render diff 0.000533 (> 0.0005 guide; p2 0.000176, p7
0.000430, others 0), so the shipped web PDF is **q85**: p1 0.000190,
p2 0.000051, p7 0.000116, others 0, max 0.000190 (72 dpi mean abs
vs raw webpdf).

## Files — sizes and SHA-256 (takeover build, 2026-12-15)

- Text `2026-w52-ru-nl.text.md`: 69,261 B
  `c9d1e2f693470aa28855bfc3de9b50e646ea6ac81c3ce8be3f5d5fb2504770d4`
  (150 exercises, 304 blocks, 51 `###` headings = core parity;
  first line masthead + VOL.9 + Dutch theme)
- Print PDF `Lucerna-VOL9-ru-nl.pdf`: 597,687 B, 8 pages
  `899512b4732efd582ec2ad57aa0b657e8b29368461b4ed1323b935fd7b7904fb`
- Web PDF `Lucerna-VOL9-ru-nl.web.pdf`: 595,933 B, 8 pages (flate q85)
  `e90e73f71c3c078c54dffa8096322812319858748f48faa2e87be021bd66e5a8`
- ABSTRACT.txt: 603 B, Dutch, one line, no ASCII double quote
  `6c2b652e9a4116ee673748179e9f3d2c43e878a38b5b6f462ae2efe592ac71d6`
- Cards (1950×2700 PNG): p1 1,434,814 B, p2 1,379,102 B,
  p3 1,182,575 B, p4 1,013,209 B, p5 1,134,797 B, p6 943,189 B,
  p7 1,323,366 B, p8 1,085,944 B. All 8 viewed: badge pairing and
  Dutch footer visible every page, no overflow/overlap, right-edge
  text max x 1397.3 pt of 1462.5 pt page width, nothing touching
  the edge or pressing image frames.

## Gates (takeover5, 2026-12-15)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8, BAD 0, gloss fails 0, orphan [], collisions 0.
- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 80 titles, 809 body lines, 0/0/0.
- spill_sweep.py: 39 boxes, 174 candidates, **0 SPILL**, 174 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  keydiff=[]** (150 noted both sides).
- freeze.py diff core-vs-edition: added CJK 51 chars, all U+3000;
  added Latin strings 461 = Dutch explanation layer.
- pdftotext print vs web: byte-identical, 63,954 B each; TO-FILL ×19
  in the web text layer.
- Fonts embedded (web): Newsreader / Noto Sans / Noto Serif /
  UnifrakturMaguntia / NotoSansCJKSC / NotoSerifCJKSC subsets.

## TO-FILL ×19 (carried over verbatim, none filled)

As core KIT list 1–19: main-tree decoration confirmation (22 Dec);
Moscow weather 21–27 Dec; tree-market opening day; GUM-rink holiday
prices from 26 Dec; Nutcracker lowest regular price + auction
results; Navka ice show first-week reviews/box office; «Ёлки 13»
weeks 1–2 box office; «Зима в Простоквашино» opening weekend;
figure-skating nationals four champions + results table names +
all medallists; Grand Prix Final + Channel One Cup results; KHL
scores 22 & 24 Dec + standings; Dynamo–Spartak 15 Dec score;
Ded Moroz train exact stop times.
Distribution: P1 ×2, P2 ×2, P3 ×4, P4 ×10, P5 ×1.

## Proofread record

- Builder self-check (takeover): `proofread-round1.md` — full text
  read, dates verified, disclosure/VOL.10 intact; one defect found
  and fixed (svglib `_D5_READER`). Not independent, NOT FINAL.
- Independent proofread still required before insert (SOP §8).
  This KIT does not claim FINAL.
