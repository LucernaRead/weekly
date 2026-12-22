FINAL

# Proofread round 2 (independent) — 2026-w53-ko-es (VOL.10, 2026-12-28–2027-01-03)

Independent full proofread, fresh/sceptical pass. No files changed except
this report; nothing published. Whole issue read on the rendered cards
p1–p8 plus 2026-w53-ko-es.text.md in full; all 150 answers rechecked
against stems/text/chart; facts and weekdays rechecked against fresh
sources and `date -d` (Asia/Seoul); mechanical gates re-run by the
proofreader. Zero findings this round.

## Four SHA-256 / bytes (recomputed, match builder + KIT exactly)
- 2026-w53-ko-es.text.md 416c1554049caa625092f33f1dac2642a99a22b0a2535a9a8733c9241b553afa 41,087 B
- Lucerna-VOL10.pdf (print) 25d6e92e2cc0ba306bca854172ac564a282740527c791dcac940ef26c1dae790 660,120 B, 8 pages
- Lucerna-VOL10-web.pdf a33a252c5b4419e8e65c82df22f8b6e1413ba61c595af9aa554d8a5df84a8d64 1,235,568 B, 8 pages, text layer present
- ABSTRACT.txt a1f604812d3b0b96b50c144da898bf594efbc440313c5cf1b36e15a8e25a58bd 510 B
- Core-ko four SHA also recomputed and unchanged vs core KIT
  (text 6ee08fe7…ff54 40,171 B; print 6f74232f…fade 790,098 B;
  web a16e7957…5596 1,538,824 B; ABSTRACT c8322f52…f846 348 B).

## Text (Korean core + Spanish layer, full read)
- Korean headlines/articles/stems/options/matching+cloze stems/P7
  quotes/model/keys: no spelling, particle, ending, punctuation,
  repeated-word or truncated-sentence defect found; frozen vs core
  (freeze diff below).
- Spanish layer: every gloss headword occurs in its article
  (check_core.py / check_gloss.py gloss fails 0, independently re-run;
  spot-verified by eye incl. 예매 in 예매처, 영신 in 농구영신);
  explanation wholly Spanish apart from quoted Korean forms;
  accents, gender/number agreement and verb forms checked throughout
  (página, Nochevieja, previsión, Cuéntanos, ¿Y tú?, Hanói,
  pabellón, etc. all correct). No residual other-language explanation.
- Numbering continuous 1–150 (P1 10, P2–P6 18 each, P7 12, P8 38);
  TOC page numbers 2면–8면 and levels correct; cross-references
  (2면/3면/6면, Breves 4면/5면/6면, answers by page) correct;
  level badges consistent with KIT distribution A2 50 / B1 73 / B2 27.

## Answers (all 150 rechecked)
- Every key re-derived from stem/text/chart, incl. matching sets
  (25–28 b/d/c/a; 43–46 d/c/a/b; 61–64 b/d/c/a; 141–144 b/c/d/a),
  past-tense transforms 57–60, sentence-building 79–82/133–136,
  true/false 97–100, chart arithmetic Q86 210.000−115.000=95.000 and
  Q87 210.000+115.000+105.000=430.000, wage 10.320+380=10.700
  (+3,68 % ≈ 3,7 %; monthly 10.700×209=2.236.300), weather
  40+40+20=100 %. Model essay 161 non-space chars (range 150–200).
- Adjudication items: p8 compare keydiff is exactly [137,138,139]
  (KO→ES translation keys, Spanish, correct translations);
  Q140 is ES stem → KO key («De viernes a domingo hay tres días
  libres.» → 금요일부터 일요일까지 사흘 연휴예요), same direction as
  ko-en Q140 («From Friday to Sunday is a three-day break.») and
  consistent with the core design (three KO→ES + one reader→KO).
  Both stand.

## Facts, dates, qualifiers (fresh sources, not KIT)
- Weekdays by `TZ='Asia/Seoul' date -d`: 2026-12-28 Mon, 12-29 Tue,
  12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun;
  01-09 Sat, 01-10 Sun, 01-15 Fri, 01-19 Tue, 02-04 Thu, 02-07 Sun —
  all as printed.
- Fresh web checks agree: minimum wage 10,700 won (+380, +3.7 %,
  monthly 2,236,300, MOEL notice 2026-60) and national pension
  9.5 %→10 % (employee 5 %) from 2027-01-01; KDCA week 50
  (12-06–12-12) suspected patients 54.1→48.6 per 1,000 outpatients,
  65+ 19.3→20.1, hospital inpatients 1,580, death reports 84;
  MOIS crowd period 2026-12-24–2027-01-03, 17 places, Gangneung
  sunrise 210,000 / Myeongdong 115,000 / Hongdae 105,000 /
  Bosingak 30,000 peak estimates; MBC Gayo Daejejeon 2026-12-31
  20:50, subtitle 샤라웃, 37 teams, MC Minho (4th year)/Karina/
  Dohun. Remaining scheduled items are printed as 안내/보도 with
  TO-FILL, not as results.
- Limiting half-sentences all retained in Spanish, verified in
  pdftotext: «48,6 sospechosos por 1.000 pacientes ambulatorios»
  (Q90/Q95/Q127), «65+: sube a 20,1 por 1.000 pacientes
  ambulatorios» (Q91); «Entrada según lo anunciado: 59.000 wones»
  (Q72), «Entradas según lo anunciado desde 132.000 wones» (Q78);
  ««Oveja alfa» es la perspectiva de los autores» (Q69); chart title
  «Multitudes previstas, previsión del Ministerio del Interior y de
  Seguridad» and «… previstos por el Ministerio» (Q83–Q85),
  «previstos» kept Q86/Q87.

## Pages / images (8 cards inspected individually + zoom crops)
- No overflow, overlap, footer intrusion, truncation or wrong image
  on p1–p8; six printed photos match captions and credits
  (sunrise Belinda CC0, DDP lumoplank CC0, concert Hannah Rodrigo
  CC0, basket Sundance Kid PD, rink1893 William Notman & Son PD,
  ski Kalatpadai CC0; all marked 자료 사진).
- P1 masthead zoom crop: top line (VOL.10 / Un número cada semana /
  date string 2026년 12월 28일(월) ~ 2027년 1월 3일(일)) and badge
  split around the moth (TEXTOS EN COREANO EXPLICACIONES EN
  ESPAÑOL — / LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES) show
  no text–text collision; moth clear of both badge halves.
- P7 quote sources zoom crop: printed «(1 면)» … «(7 면)» with a
  visible space, no digit/면 abutment. P1 Nota box zoom crop:
  «제야 Nochevieja» correctly spaced (no CJK↔Latin space-eating).

## Mechanical gates (re-run by proofreader)
- occlusion_audit.py svg/ --core core-ko/svg: selftest fired all 6
  planted classes; edition 0 flags, NEW vs core 0.
- boxtitle_check.py: 77 titles, 1008 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- p8.py extract: noted set 150/150. p8.py compare vs core: CLEAN,
  missing=[] extra=0 uncertain=[], keydiff=[137,138,139] only.
- freeze.py diff core vs edition: added Han ideographs 0; added CJK
  exactly 5 chars on P7 (날/에/기/번/전, Korean forms quoted inside
  Spanish clinic/pattern notes — intentional, verified in place);
  no other added CJK; added Latin strings 481 (Spanish layer).
  Korean target text otherwise frozen verbatim.
- pdftotext print vs web: byte-identical, 52,809 B each; Han census
  in extracted text 0; TO-FILL occurrences 14.
- pdffonts print + web: only Newsreader + Noto Serif/Sans CJK KR +
  UnifrakturMaguntia; no SC face. No wrong-glyph or
  Korean↔Latin/digit space-eating defect found on the cards.
- check_core.py: gloss fails 0, P7 phrases 8/8 verbatim, orphan
  issues 0, dates verified. check_gloss.py: gloss fails 0.

## text.md / ABSTRACT / insert notes
- Internal-semantics grep 0 in substance: no standalone serif/sans,
  hex colours, font names, build-log/registry fragments, saved,/
  exercises so far/TOTAL exercises/MODEL words, flow tags
  (incl. P*-col*), wrap-literal repeats, or SOP/proofread/lint/
  scratch (the only substring hits are Spanish «sopa» and «modelo»,
  legitimate reader text). Cloze/dialogue stems, P7 quote sources
  with page numbers, and TOC page numbers all present in the export.
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes;
  framework «150 ejercicios hechos a partir de los temas de esta
  semana» (no learn-by-reading-the-news phrasing); qualifiers and
  facts correct; thousands separator 10.700 correct.
- TO-FILL: 14 markers, one-to-one with the KIT/core list, due dates
  correct (2026-12-24 ×1, 12-25 ×1, 12-26 ×1, 12-29 ×2, 12-30 ×1,
  12-31 ×7, 2027-01-01 ×1), none filled in as fact.
- assets/flu.jpg present but not printed, same as core (not
  referenced in build code); deletion not adjudicated here.
- Insert note verified: donor 2026-w53-ko-en frontmatter excerpt
  «12월 31일 목요일 밤, 보신각 종이 울려요. 자정에 서른세 번
  울려요. 1월 1일 금요일 아침에는 첫 해가 떠요.» matches the P1
  lead verbatim; exercises=150.

Zero findings. FINAL.
