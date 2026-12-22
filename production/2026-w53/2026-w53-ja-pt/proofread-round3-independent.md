FINAL

# Proofread round 3 (independent) — 2026-w53-ja-pt

Independent full-round proofread (sceptical pass) of the rendered
edition after the round-2 fix: Japanese target frozen, European
Portuguese explanation layer, VOL.10, 2026-12-28–2027-01-03.
Zero findings this round. No edition files changed; nothing
published. Gate logs refreshed in `qc/` (crop
`qc/p1-trendbox-r3.png`, no `f`-prefixed frames); scratch rebuild
in `hidden_files/w53/scratch-proof-ja-pt-r3/` (run.py never run in
the edition dir).

## Round-2 finding — closed

- P1 trend-box source line now reads in full
  `Fontes e datas nos artigos; valores não exatos`
  (`content12.py:85`), restoring the core's 非精确统计 qualifier
  alongside 来源与日期见各篇文章. Present once each in source,
  P1 SVG, print pdftotext and web pdftotext; not in `.text.md`
  (the line is not exported, as before).
- Old string `Fontes e datas: ver cada artigo.` occurs 0 times
  across the edition (source, SVGs, both PDFs' text, `.text.md`,
  refreshed `qc/` logs); it survives only in the historical
  round-2 report and the KIT FIX log quoting it.
- P1 card + trend-box crop viewed: the new line is visible inside
  the trend box on one line, no overflow, no overlap with the
  出典 line above it or the box border.

## Four SHA recomputed (all match dispatch/KIT verbatim)

- text `2026-w53-ja-pt.text.md` — 37,524 B —
  `2ffa8789cbba3031e07dd7bd046aa52be94b43f41f2be240e4136dcde2889285`
  (unchanged from before the fix, as dispatched)
- print `Lucerna-VOL10-JA-PT.pdf` — 736,412 B —
  `8dc89a6bf06d6059a9b12f4613f457a6a3f65e9b5e24508d15c32fe78f9a86a5`
- web `Lucerna-VOL10-JA-PT-web.pdf` — 1,368,222 B —
  `f857978e61d1b0b8a35bd313c9e085cd69264d594f602ff8fcb9a65381bde50a`
- ABSTRACT `ABSTRACT.txt` — 390 B —
  `0691da559656cb4622a022550b1d97438bd228e45eb5d9d013856f752041c6e5`

Both PDFs 8 pages, 1462.5 x 2025 pts, print under 1 MB.
ABSTRACT one Portuguese line, no ASCII double quotes, facts all
in-issue, tu imperative (`aprende japonês`).

## Freeze / explanation layer

- `freeze.py diff --strict-cjk` vs core-ja: PASS, added CJK = 0
  on every page (P1–P8), total 0; added Latin strings 407
  (Portuguese layer). Japanese target layer zero drift.
- Source diff core → edition read in full (content12/34/56/7/8,
  bslib4, svglib; `qc/source-diff.txt`): every changed string is
  explanation-layer Portuguese or furniture; no residual Chinese
  explanation, no Japanese term repeated where the core glossed
  in Chinese (note 109 `previsão = estimativa do futuro`).
  Scratch rebuild of the edition sources reproduced all 8 shipped
  SVGs byte-identical (core copy likewise 8/8), run TOTAL 150,
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE /
  OPTION TOO WIDE / MATCH RIGHT WRAPS.
- Qualifiers intact throughout: P1 source line (above), Meiji
  visitors `cerca de 3 milhões` (21), sunrise `cerca das 6h50`
  (14/124/138/148), `Diz-se que há 108…` (38),
  `sobretudo 2.001 a 3.000` (66), JTB `previsão, não resultados`
  (83/85/98/99), deadline `prazo incluído` (P7 frame),
  reader-letter example disclosure + best writing not received +
  VOL.11 + theme kept (P7).
- European Portuguese throughout: tu forms (`E tu?`, `Fala de ti`,
  `Escreve`, `envia-as`, `fazes`, `receberes`, `gastas`,
  `procura o teu número`, `Lê… e escolhe`, `completa`,
  `constrói`, `traduz`), `equipas`, `râguebi`, `desporto`,
  `secção`, clitics (`realiza-se`, `estreiam-se`); `você` 0,
  Brazilian lexicon sweep (ônibus/celular/banheiro/geladeira/
  equipe/tela/rugby) 0. Furniture: `Nota — `, `Página N de 8`,
  `— Página N —`, footer `SEMANÁRIO JAPONÊS VOL.10　Texto em
  japonês — explicações em português`. Numerals in the Portuguese
  layer in Portuguese format (24.039 / 2.001–3.000 /
  38,89 milhões / 69,9% / 100,0 km); frozen keys/article figures
  unchanged. Gloss heads all occur in the same page's article
  text; `「…」` around Japanese, `«…»` only around Latin text.
- `pdffonts` print and web: Noto Sans/Serif CJK **JP** faces +
  Newsreader + UnifrakturMaguntia only; no SC/TC/KR face in
  either PDF (SC reader routing disabled in svglib.py).

## Answers (three-way, 150/150)

- Registry rebuilt in scratch copies for core and edition:
  150 rows each, numbering continuous 1–150, page/level identical
  per number (P1 10 / P2–P6 18 each / P7 12 / P8 38;
  A2 48 / B1 75 / B2 27), keys identical except 137–140
  (Portuguese translation keys, expected) and 150 (open-writing
  label translated). All 150 Portuguese notes re-read against the
  core notes via the full source diff: scope, denominators
  (3,808万→38,08 milhões, 81万→810 mil), modality and forecast
  labelling retained; arithmetic re-verified (21+21=42,
  16×21=336, 3,808+81=3,889, chart 69.9/64.7/61.7/49.5/39.9,
  68.5 in 1998).
- `p8.py compare --total 150`: CLEAN, 150/150 noted both sides,
  missing/extra none, keydiff [137, 138, 139, 140].
  P8 note-set equality holds; printed P8 keys match registry.

## Mechanical gates (self-run, logs in `qc/`)

- occlusion_audit (selftest OK): 0 flags, 0 new vs core.
- boxtitle_check: 35 titles, 476 body lines, 0 DEFECT/OBSERVE/
  marginal.
- spill_sweep: 35 boxes, 0 SPILL (110 OBSERVE).
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- style_check: paper present, badges 141, mismatches none,
  badge text Latin-only, P8 min font 9.98 pt.
- head_check on scratch run log: PASS, 0 defects.
- ja-core-checks (scratch): golden PHRASE 1 each x8, kinsoku [],
  TO-FILL 6, VOL.10 present (10), VOL.9 0.
- pdftotext print vs web: byte-identical, 52,019 B each, new P1
  source line present in both.

## TO-FILL, text.md, excerpt, dates, cards

- TO-FILL 6, byte-identical to core, same order (P1 Hakone
  winners; P3 Kohaku order/result; P3 Record Taisho; P4 Hakone
  overall/seed; P4 New Year Ekiden; P4 university rugby semis),
  none pre-written — by design pending the post-event fill
  sweep, as in the published ja-de sibling.
- `.text.md` internal-semantics grep (`saved,`,
  `exercises so far`, `wrap` literals, FLOW/HEAD/scratch/
  proofread/freeze/occlusion/boxtitle/spill/TOO WIDE/VOL.9/
  placeholder): 0. No adjacent duplicate lines; the one repeated
  long line is the same question legitimately set on P1 (quiz)
  and P8 (general). Slug header line matches the published ja-de
  precedent.
- Excerpt donor verified against published ja-de frontmatter,
  verbatim: `箱根駅伝の往路は、1月2日に行われます。朝8時に東京の
  大手町を出て、箱根の芦ノ湖まで走ります。`; exercises=150.
- Dates/weekdays re-verified with `date -d` (Asia/Tokyo):
  Dec 25 Fri, 28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri,
  2 Sat, 3 Sun, 4 Mon, 5 Tue, 10 Sun, 11 Mon — printed Japanese
  weekdays and Portuguese weekday names in cloze notes 113–120
  all match. No new facts in the Portuguese layer (full diff);
  core facts inherited from core-ja/trend-ja.
- 8 cards (1950x2700) viewed page by page: no overflow,
  overlap, footer intrusion, missing image or credit
  (Kelly Sikkema / Ocdp / HAGAT hOMSZE / Syced, CC0);
  Portuguese diacritics (á é í ó ú ã õ ç) render correctly;
  CJK↔Latin junctions show positive gaps, no eaten spaces.

## Verdict

FINAL — zero findings in this full round; the round-2 P1
qualifier finding is closed. The 6 TO-FILL bridges remain by
design pending the post-event fill sweep.
