FINAL

# Proofread round 2 (independent) — 2026-w53-ko-it, VOL.10

Date: 2026-12-21. Fresh full independent round, suspicion-first, on the
rendered product (8 cards + print/web PDFs + text.md read line by line).
Zero findings. No source changed, no git, no publish.

## Four SHA (recomputed at start and at close, identical both times)

- text `2026-w53-ko-it.text.md` 40,599 B
  `0cb4ff39eba69917b3f261d19e27df1c82a297235ed8cab5f1205ce17ace22ae`
- print `Lucerna-VOL10.pdf` 652,204 B
  `ad88ea9bdbcd59c99e327123f4f771ed07b4db73e3d073f52affa4b3539b7109`
- web `Lucerna-VOL10-web.pdf` 1,227,012 B
  `400d4a479ff861e8f4f2a0cc1813a2b90d7be41df72e28607eb6cd1efad9a28e`
- `ABSTRACT.txt` 477 B
  `4eefbcf65a3e42f3b98e242b83f9b75b5edafeeb7b51e9e16aa12ae8909ccac6`

All four match the dispatch values exactly.

## Mechanical gates (self-run, scratch-proof-ko-it-ind/)

- `freeze.py baseline` (core-ko): 8/8 SVGs byte-identical, shipped core
  SVGs unchanged.
- `freeze.py diff`: added CJK = 12, each adjudicated — 7 U+3000 in the
  masthead badge gap (P1), 5 Korean chars quoted inside Italian P7
  clinic/pattern notes (날/에/기/번/전). Han ideographs in text.md: 0.
  Korean core frozen otherwise; removed CJK is the Chinese explanation
  layer; 468 added Latin strings are the Italian layer.
- `p8.py extract`: noted set 150/150. `p8.py compare`: CLEAN,
  missing=[], extra_count=0, keydiff=[137, 138, 139] (translation keys,
  verified one by one below).
- `occlusion_audit.py`: selftest fired, 0 flags, NEW vs core 0.
- `boxtitle_check.py`: 77 titles, 1000 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. `spill_sweep.py`: 53 boxes, 0 SPILL (388 OBSERVE,
  adjacent-column candidates, non-spill on inspection).
- `style_check.py`: rc 0, 8 pages, badge mismatches none, P8 min font
  9.98pt (floor 9.75pt), P1 min 11.25pt (badge).
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: byte-identical, 51,387 B each (>0).
- pdffonts print + web: Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — no SC face; every font embedded + subset.
  Both PDFs 8 pages, 1462.5×2025 pt.
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  `check_gloss.py`: gloss fails 0 (every gloss headword occurs in its
  article).

## Builder-flagged items, independently verified

1. Q137–139 KO→IT Italian keys, Q140 IT→KO (ko-de/ko-en precedent):
   - 137 「12월 31일 목요일 밤, 보신각 종이 울려요」 → "Giovedì sera,
     31 dicembre, suona la campana di Bosingak." Correct.
   - 138 「떡국의 본자리는 설날이에요」 → "Il tteokguk è del Capodanno
     lunare." Correct.
   - 139 「농구장에서 새해를 맞아요」 → "Accogliere l'anno nuovo al
     palazzetto." Correct.
   - 140 stem "Da venerdì a domenica sono tre giorni liberi." → key
     「금요일부터 일요일까지 사흘 연휴예요」. Correct Korean, matches
     the P1 wording. Direction change is deliberate and consistent.
2. Masthead badge `TESTI IN COREANO　SPIEGAZIONI IN ITALIANO`: crop
   checked at magnification (qc/masthead-crop.png) — the moth sits in
   the wide gap below the text baseline, no strike-through of either
   phrase. Footer carries the same pairing; page line `Pagina n di 8`.
3. P5 띠 gloss: 3 entries (`띠 segno zodiacale · 입춘 inizio primavera ·
   전망 previsioni`), core's 제시하다 entry dropped as flagged; the
   remaining glosses are accurate — 입춘 = "inizio primavera" is the
   exact sense (start of spring, Feb 4), 띠 as zodiac sign and 전망 as
   outlook/forecast both correct in context. Gloss packs cleanly in
   2 lines, no cascade damage (P5 card + crop checked).
4. P7 `Struttura settimanale`: fits its box with margin (crop checked,
   boxtitle 0 DEFECT); the longer `Struttura della settimana` is gone
   from text.md (0 hits).

## Content, full round

- text.md read line by line (1,145 lines): Korean layer correct and
  frozen vs core; explanation layer fully Italian (glosses, box/band
  titles, furniture, exercise type labels, And-you prompts, P7 quote
  translations, clinic/pattern notes, letter disclosure, answer notes);
  no residual Chinese or other-language explanation, no internal
  semantics on reader surfaces (leakage scan 0 hits for 译注 / VOL.9 /
  2026-w52 / ko-zh-cn / TODO / FIXME / SOP / proofread / occlusion /
  core-ko; 0 U+FFFD).
- 150 exercises checked one by one against stems/articles/chart:
  numbering continuous 1–150 (P1 10, P2–P6 18 each, P7 12, P8 38),
  levels and badges consistent, all keys correct, including matching
  sets, past-tense rewrites (57–60), sentence-building (79–82,
  133–136), dialogue (145–149) and writing Q150 (model 161 non-space
  chars, inside the printed 150–200 range). Italian answer notes use
  Italian number formats (10.700, 48,6, 210.000) consistently.
- Arithmetic rechecked: chart 21−11.5=9.5만, 21+11.5+10.5=43만; wage
  10,700−10,320=380, 380/10,320≈3.7%, 10,700×209=2,236,300; weather
  40/40/20 sums to 100; crowd-management Dec 24–Jan 3 = 11 days.
- Dates/weekdays `TZ='Asia/Seoul' date -d`: Dec 24 Thu, 25 Fri, 26 Sat,
  28 Mon, 29 Tue, 30 Wed, 31 Thu; Jan 1 Fri, 2 Sat, 3 Sun, 9 Sat,
  10 Sun, 15 Fri; Feb 4 Thu (입춘), Feb 7 Sun (설날) — all as printed.
- TO-FILL: exactly 14 occurrences, same dates in the same order as the
  core text.md, wording unchanged, no results pre-written (award
  winners, basketball result, flu week 51 etc. all still open markers).
- P7 quotes 8/8 verbatim from this issue's articles (check_core +
  manual), Italian translations accurate.
- ABSTRACT.txt: Italian, single line, no ASCII double quotes; names
  Bosingak/Ganjeolgot/Gayo Daejejeon, 37 gruppi, salario minimo
  10.700 won, pensione 10%, 150 esercizi A2–B2 — all true to content.
- 8 cards viewed in full: no overflow, overlap, truncation, footer
  intrusion or wrong image. Captions match images and credits: P1
  Donghae sunrise (Belinda, CC0), P2 DDP at night (lumoplank, CC0),
  P3 concert crowd (Hannah Rodrigo, CC0), P4 Siena arena (Sundance
  Kid, PD — caption says Siena, Italy, honestly labelled 자료 사진),
  P7 1893 Montreal Victoria Rink (Notman, PD), P8 Yongpyong ski slope
  (Kalatpadai, CC0). P6 bar chart bars/labels match the official
  estimates (21/11.5/10.5/3만) with source line.

## Findings

None. Zero problems in this full independent round.

Verdict: FINAL.
