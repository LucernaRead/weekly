# WEEKLY-KIT — 2026-W52 ko-pt (VOL.9)

Fan-out of core-ko (independent round 3 FINAL, 2026-12-14) for Portuguese
readers. Built by the first builder, taken over after a restart drain
killed that agent mid-webpdf; the takeover verified the partial work,
fixed 41 explanation-layer strings (see proofread-round1.md), rebuilt,
re-rendered and re-ran every gate. Self-proofread round 1 done; NOT
FINAL — independent proofread still required. No insert/commit/push.

## Spec

- Target ko, reader pt, VOL.9, issue 2026-12-21 (Mon) – 2026-12-27
  (Sun), 8 pages, 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38;
  A2 50 / B1 73 / B2 27), model 158 chars.
- Korean core frozen byte-for-byte; only the explanation layer is
  Portuguese (glosses, box tails, reader prompts, P7 clinic/frame/
  quotes/disclosure, all 150 P8 notes, Q137–139 translation keys,
  Q140 prompt, badge, footer). Korean instruction glosslines kept in
  Korean (ko-family precedent).
- Badge (P1, split around the moth, verified on card): TEXTOS EM
  COREANO　EXPLICAÇÕES EM PORTUGUÊS — / A EDIÇÃO PARA LEITORES DE
  PORTUGUÊS. Footer: Lucerna　SEMANÁRIO COREANO VOL.9　TEXTO EM
  COREANO　EXPLICAÇÕES EM PORTUGUÊS; page line "Página {n} de 8";
  P8 separators "— PÁGINA {pg} —".
- Font layering: svglib `_D5_READER = "latin"`; Hangul in Noto
  Serif/Sans CJK KR faces, Latin in Newsreader, masthead
  UnifrakturMaguntia. pdffonts print+web: KR faces only, no SC face.
- Portuguese number format in the pt layer: 1.738 / 1.000 / 54,1 /
  68,4% / 21h20 / 1h00 da madrugada. Korean core numbers unchanged.
- 연휴 = "fim de semana prolongado" throughout (never feriado;
  공휴일 = feriado oficial). 마감 = prazo final; waitlist note says
  the 25 Dec list "fecha a 23 dez.". 의사환자 분율 notes name the
  rate and denominator: "Taxa de casos suspeitos: 54,1/1.000 doentes
  em ambulatório" (Q89/Q95/Q127), 125,9/1.000 at Q90; 접종률 =
  taxa de vacinação in gloss and notes. Jisoo notes keep the scope
  "gala musical de fim de ano" (Q74/Q112); An Yu-jin note keeps
  Gayo Daejeon + "pelo quinto ano".
- Images: 6 core photos reused byte-identical (assets/ diff -rq vs
  core clean), all PD/CC0 per assets/CREDITS.md; credits printed.
- Han River market hour kept at core value 오후 1시 (13:00) on P2/P3.

## Core (read-only, four SHA re-verified at start and end, unchanged)

- text 2026-w52-ko-zh-cn.text.md cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef 39,888 B
- print Lucerna-VOL9.pdf 13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958 725,160 B
- web Lucerna-VOL9-web.pdf ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6 1,494,217 B
- ABSTRACT.txt 491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1 320 B

## Edition four SHA-256 / bytes

- text 2026-w52-ko-pt.text.md 29a122a6daaef8466f11093fb3433bd50c481a07ceac99b0e1c13eb4ea879fa1 40,755 B (560 items, pages 1–8, 0 Han, 7 TO-FILL)
- print Lucerna-VOL9.pdf 6e280880f3f2c516513accdbd5ce5cdbf2d4000cd0876957a694ca865bd1390d 598,777 B, 8 pages
- web Lucerna-VOL9-web.pdf 0d3aeea37c1e910affd36278cecfc2b1c976e70ae44ef64b81399c9935af7ea6 1,203,521 B, 8 pages, text layer
- ABSTRACT.txt c9bd70684f0f4dd706b4ce5fa410ceadb45c6365884a50186707d2564162a94e 541 B, Portuguese single line, no ASCII double quotes

## Build / reproduce

Python: /home/hatch/workspace/weekly-git/tools/venv/bin/python
(render steps under tools/render.lock.d claim + available ≥500MB;
this render: lock claimed after 28 half-second waits, available
927 MB, own lock released).

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-pt
    python run.py            # content*.py -> svg/, TOTAL 150
    python dump_reg.py       # reg.json 150
    python textmd.py . 2026-w52-ko-pt 2026-w52-ko-pt.text.md "Lucerna Semanário coreano VOL.9 — 크리스마스 · 가요대전 · 동지"
    python render.py         # cards/ + Lucerna-VOL9.pdf (raw)
    python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
    python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
    python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9.pdf
    python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> Lucerna-VOL9-web.pdf

Translation map: scratch map.json (240 rows / 466 quoted-literal
occurrences) + apply_map.py two-phase count-verified apply + specials
(badge, footer, page line, Nota prefix, PÁGINA separator, OUT paths,
_D5_READER, render/check repoints) + takeover fix1.py (41 strings,
count-verified). Scratch:
goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ko-pt/

## Gates (final artifacts)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE; P8 keys flow col 3/3 y=2531 (bottom 2540).
- freeze.py baseline (core): 8/8 SVGs byte-identical, core integrity
  re-hash clean. freeze.py diff core vs edition: added Han 0; added
  CJK 59, all Hangul quoted in the pt layer (P7 15: clinic subjects
  사흘/연휴/동안/은/을/받침/~는 게 좋아요; P8 44: work titles
  천천히 강렬하게/에밀리, 파리에 가다/기프트 and match headwords);
  added Latin strings 478 (Portuguese layer).
- p8.py compare vs core: CLEAN, 150 noted = 150 noted, missing=[],
  extra=0, uncertain=[], keydiff=[137,138,139] (pt translation keys;
  Q140 key Korean unchanged).
- occlusion_audit.py svg: selftest fired all 6 planted classes,
  0 flags (round-2 TEXTX fixed).
- boxtitle_check.py: 102 titles, 975 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- spill_sweep.py: 52 boxes, 377 candidates, 0 SPILL, 377 OBSERVE
  (neighbouring-column candidates). One SPILL appeared when the P2
  date box read "27 dez., último dia do fim de semana prolongado";
  reverted to "27 dez., fim do fim de semana prolongado", 0 SPILL.
- check_core.py: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0,
  dates verified. check_gloss.py: 11 misses, all false positives
  (8 Korean instruction glosslines kept by design +
  -부터/-까지/-이래 attached in prose), same class as ko-fr.
- Hangul↔Latin letter-junction scan (PyMuPDF char boxes, gap<1pt):
  101 junctions, 14 hits, all legitimate no-space compounds
  (KBS홀, CL와, KBS의, 광주FC, FC가, K리그), negatives ≤0.39pt;
  no eaten space at any gloss junction.
- pdftotext print = web byte-identical, 53,014 B each (>0); 7
  TO-FILL markers present (2 wrap across lines). pdfinfo: 8 pages,
  1462.5×2025 pt both.
- Raster mean-abs diff at 100 dpi, raw vs final: print max 0.000083,
  web q80 max 0.000278 — both ≤0.0005, q85 not needed.
- P8 answer min font 9.975 pt; last answer bottom y=1899.3 pt of
  2025 (footer clear).
- Dates verified with date -d (2026-12-21 Mon … 2026-12-27 Sun;
  12-09 Wed, 12-12 Sat, 12-11 Fri, 12-18 Fri, 12-31 Thu,
  2027-01-01 Fri). Arithmetic: 1,738−441=1,297; 1,188/1,738=68.4%;
  1,738>2×708; 86≈2×47.
- Cards p1–p8 visually inspected individually: no overflow,
  overlap, truncation, footer intrusion or wrong image; P1 badge
  clear of the moth; chart bars 441/460/930/1,361/1,738 correct.

## TO-FILL (7 markers, 6 items, verbatim from core)

1. P3 Gayo Daejeon stage results + broadcast times [TO-FILL 2026-12-25]
2. P6 KDCA week-50 flu figures [TO-FILL 2026-12-18]
3. P4 Christmas-day V리그/KBL matchups and times [TO-FILL 2026-12-25]
4. P4 ski temporary-closure reopening dates [TO-FILL 2026-12-20]
5. P3 KBS 연예대상 MCs [TO-FILL 2026-12-26]
6. P3 film releases [TO-FILL 2026-12-25] + P5 OTT dates [TO-FILL 2026-12-25]

## Observations for independent proofread

- P6 banner title keeps the core claim "Gripe: máximo em 7 anos"
  (faithful to 독감, 7년 만의 최다); P8 notes and ABSTRACT use the
  precise "máximo desde o pico de jan. de 2020".
- Work titles stay in Korean in P8 notes («천천히 강렬하게»,
  «에밀리, 파리에 가다», «기프트»); person/place names romanized
  (An Yu-jin, Jisoo, Ha-eun, Gwangju, Seoul E-Land, Muju Deogyusan,
  Idail). Match headwords stay Korean by design.
- P8 F-section instruction shortened to "Una a palavra ao sentido"
  (round-2 fix; was "Ligue a palavra ao significado", TEXTX overlap
  into H column); occlusion 0 flags, no overlap on card.
- Portuguese mixes pt-PT vocabulary (desporto, golo, secção,
  prémios) with você address, per W51 ko-pt precedent.

## Round-2 proofread fixes (2026-12-14, takeover after drain)

Independent round 2 NOT FINAL, 5 items, all fixed + same-class sweep
(tense / em direto / denominator / P8 overlap / 연휴 / host scope):
1. P8 F instr "Ligue a palavra ao significado" -> "Una a palavra ao
   sentido" (221.2px < 226.5px column avail); occlusion 0.
2. P3 box "Contaremos as duas noites do SBS Gayo Daejeon depois do
   espetáculo." (future + two-nights object; height calc + para).
3. Q32 note estreiam -> estrearam (16 Dec, before issue week).
4. Q30/Q44 notes direto -> em direto a 26 dez., 21h20.
5. Q90 note + "doentes em ambulatório" denominator.
Sweep: no other Contamos/estreiam/bare direto; feriado only
공휴일 feriado oficial; all /1.000 notes carry denominator;
Jisoo gala musical de fim de ano, An Yu-jin Gayo Daejeon quinto ano.
Rebuilt + re-rendered (lock claimed after 2870 waits, available
1754 MB, own lock released). Gates: run TOTAL 150 zero warnings;
occlusion 0; boxtitle 102/975 0/0/0; spill 52/377 0 SPILL;
p8 CLEAN 150=150 keydiff=[137,138,139]; freeze added CJK 59,
Latin 479; check_core gloss 0, quotes 8/8, orphan 0; pdftotext
print=web 53,014 B; pdfinfo 8pp both; pdffonts KR faces only;
cards p1-p8 visually inspected, P8 F/H clear. NOT FINAL — fresh
full independent proofread required. No insert/commit/push.
