FINAL

# Independent proofread round 2 — 2026-w53-pt-ko (VOL.10, pt target / ko reader)

Zero findings in a full round on the rendered product (8 cards viewed
page by page, P8 notes crop enlarged, all gates re-run by the
proofreader). No edition files changed, nothing published.

## Four SHA (recomputed, all match the dispatch and the KIT)

- text `2026-w53-pt-ko.text.md` 54,543 B
  `7a9fb86fbfb673c5b02a02ed06566bf31ec82a9d921c65501c82e848b88d26cd`
- print `A-Lucerna-VOL10.pdf` 951,545 B
  `bf0731efd5dd01c945c649efb113f8fa7d008a39e419faebc5995b3b503ca6db`
- web `2026-w53-pt-ko.web.pdf` 753,364 B
  `4c770e0eae778b7d280a5446ae4c9bfc0b06eaeafd96c530ef13bcd7e08b2d0f`
- ABSTRACT `ABSTRACT.txt` 554 B
  `42bc3db08160dbda776ee670923517293e6182002a64123a22922560e16c9d64`

## Portuguese freeze

`freeze.py diff` core-pt vs edition (own run): added CJK 3,442 chars =
Korean explanation layer only; added Latin 267 strings adjudicated
one by one — all are run fragments split at Hangul boundaries
(Portuguese gloss headwords such as `· bolão — `, `VOL.10`, quoted
forms, P8 key/note prefixes); no new Portuguese core text, no English
residue. Removed strings (P1–P7 read in full, P8 = the 150 Portuguese
answer notes) are the Portuguese explanation originals only
(furniture, bridges, glosses, captions, type/instr labels, prompts,
letter disclosure); no article, headline, stem, option, fact box,
golden sentence, example letter or model text removed. Articles,
stems and options read on the cards are the frozen core text.

## Korean explanation layer P1–P8 (close read)

- 해요체 throughout the explanation prose, bridges, captions, prompts
  and all 150 answer notes. The furniture formulas `정답은 8면에
  있습니다` / `각 문제마다 짧은 해설이 있습니다. ✓는 자유 작문 문제
  표시입니다` and the P7 disclosure `약속은 VOL.11로 넘어갑니다` are
  the W52 pt-ko furniture precedent verbatim (checked in
  2026-w52-pt-ko text), as is `당신은요?` in the E VOCÊ? prompts.
- Terminology and qualifiers preserved: `약 250만 명` (cerca de),
  `상금이 R$ 10억이 넘을 것으로 추정돼요` (prêmio estimado de mais de
  R$ 1 bilhão; 1 bilhão = 10억), `전망은 분기에 대한 것이지 31일의
  비에 대한 것이 아니에요`, search-vs-sale distinction in notes
  13/14, `이월되지 않아요` in note 91.
- Numbers keep Portuguese format inside Korean sentences:
  `R$ 6,00`, `R$ 15,80`, `R$ 1.743`, `51,79%`, `50.063.860분의 1`.
- Gloss headwords (P1 virada/réveillon/contagem regressiva/fogos
  silenciosos/bolão/desejo; P2 feriado/ponto facultativo/destino/
  busca/escala; P3 palco/gratuito/greve + repeats; P4 kit/placar/
  dérbi/janela/estreia; P5 dublagem/inscrição/aproveitar + repeats;
  P6 salário mínimo/jornada/perspectiva/probabilidade/posse) all
  occur in the Portuguese text/exercises of their page (placar as
  `placares` in the P4 TO-FILL, dublagem/aproveitar as the P5 word-box
  items, exactly as in the core). Definitions match the core glosses.
- Captions P1/P2/P3/P5/P7/P8 match their images and the core captions;
  credits unchanged (Wilfredor CC0, Dirk Stoop Domínio público,
  Historic American Buildings Survey, Instituto Moreira Salles).
- Type/instr labels consistent (문장 완성 74 / 선택 49 / 어휘 12 /
  문장 만들기 7 / 바꿔 쓰기 4 / 참/거짓 3 / 작문 1; 빈칸 채우기 /
  문장을 만드세요 / 바꿔 쓰세요 / 답하세요 / 단어와 뜻을 연결하세요).
  Ten formula notes (76–79, 105–107, 109–111) are byte-identical to
  the core, as in the core design.

## Fonts, seams, geometry

- `pdffonts` both PDFs: Newsreader + UnifrakturMaguntia + Noto
  Sans/Serif CJK **KR only** (print `NotoSansCJKkr`/`NotoSerifCJKkr`,
  web `LucernaNotoSansCJKKR`/`LucernaNotoSerifCJKKR`), every font
  emb/sub/uni = yes/yes/yes; no SC/TC/JP face. KR glyph forms correct
  on the cards.
- Junction scan (own, print PDF spans, bidirectional Hangul↔Latin/
  digit): 366 span junctions, min bbox gap −0.81 pt at P8 note 132
  (`1일`), 26 negatives. Enlarged P8 notes crop
  (`scratch-proof-pt-ko/qc/crop-p8-notes.png`) viewed: glyphs are
  visually separated everywhere (`1일 금요일`, `Réveillon이`,
  `São Silvestre처럼`, `VOL.11로`); the negative bbox gaps are
  side-bearing artefacts, confirming the builder's report. No eaten
  spaces, no overlaps.
- `occlusion_audit.py` (own run, selftest OK, 6 classes fired):
  **0 flags**, NEW vs core 0. `boxtitle_check.py`: 20 titles, 461
  body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. `spill_sweep.py`:
  31 boxes, 0 SPILL, 94 OBSERVE.
- 8 cards viewed in full: no overflow, overlap, footer intrusion or
  clipped caption; P8 answer min font 10.125 pt (own PyMuPDF measure,
  floor 9.75 pt), notes 1–150 all printed above the footer.

## Text layer, internal semantics, TO-FILL

- `pdftotext` print vs web byte-identical: plain 55,029 B each,
  `-layout` 110,666 B each. Both PDFs 8 pp, 1462.5×2025 pt.
- `.text.md` internal-semantics grep (serif/sans lines, colour codes,
  font names, SOP/proofread/lint/scratch/occlusion/freeze/registry,
  cover/placeholder/TODO/XXX/lorem, http/github/discord, core-/fan-out/
  builder): 0 hits. Sole non-content lines are the standard slug
  header `# 2026-w53-pt-ko` (same export header as the published
  pt-en `.text.md`), the 14 printed TO-FILL markers, and the printed
  VOL.9 reader-letter disclosure.
- TO-FILL: 14 markers in text.md, print text and web text; same
  items, same order as core (P1 Mega numbers; P2 ponto facultativo
  time; P3 Lisbon metro + Salvador substitute; P4 Intercontinental,
  Liga Portugal, Copinha, São Silvestre, dérbi + P4 summary note;
  P5 Angry Birds 3 date; P6 wage decree, STF acórdão, inauguration
  programme). Nothing pre-written; no exercise depends on them.

## Answers, registry, furniture, seed

- Registry dumped in scratch copies (never run in the edition dir):
  core vs edition n/page/level/key diffs = [] — **150/150**;
  A2 47 / B1 72 / B2 31; by page 10/18/18/18/18/18/12/38.
- `p8.py extract`: noted set 150/150. `p8.py compare`: **CLEAN**
  (missing=[], extra=0, uncertain=[], keydiff=[]). Printed P8 keys,
  registry keys and core keys agree three ways.
- All 150 answer notes re-checked against stems/articles/chart:
  arithmetic verified (49+32=81, 49−32=17, R$ 1.743−R$ 1.621=R$ 122,
  51,79%+48,21%=100%, 90/5/5 Mega split, comparisons 128>32, 15<42,
  55 mil>15 mil, 5<7); conjugations and matching letters correct.
- Golden sentences (8, P7), example reader letter with Korean
  disclosure, and the 90-word model text are verbatim the core's
  (model counted: 90 words, byte-identical string).
- Furniture per W52 pt-ko + de-ko precedent: `VOL. 10　제10호`,
  `매주 포르투갈어로　본문은 포르투갈어, 해설은 한국어`, badge
  `포르투갈어 본문, 한국어 해설 — 한국어 독자를 위한 판`, edition
  line `포르투갈어 주간지　VOL.10　O RÉVEILLON　A MEGA　A COPINHA`,
  footer `A Lucerna　포르투갈어 주간지 VOL.10　본문은 포르투갈어
  해설은 한국어` ×8, page line `제 {n} 면 / 총 8 면` ×8, gloss
  prefix `해설 — `.
- Insert seed: exercises=150; excerpt verbatim from the published
  donor 2026-w53-pt-en frontmatter and identical to the P1 lead's
  first two sentences: «Na quinta, 31, o Brasil vira o ano de branco,
  na areia. Em Copacabana, no Rio, são 13 palcos e mais de 70 shows
  gratuitos pela cidade.»
- ABSTRACT: Korean single line, no ASCII double quotes, VOL.10,
  2026년 12월 28일–2027년 1월 3일, real topics, frame
  `연습 150문제, A2–B2 수준으로 포르투갈어 읽기를 배우는 한국어
  독자를 위한 판, 정답은 8면`.
- Weekdays verified with `date -d` (America/Sao_Paulo): 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue,
  6 Wed, 7 Thu, 11 Mon, 18 Mon — all match print, notes and ABSTRACT.
