FINAL — 2026-w53-pt-es (VOL.10, 2026-12-28 – 2027-01-03), independent proofread round 3 after the round-2 fix. Zero problems in a full round.

## Method

Full read of all visible text in the rendered edition (`2026-w53-pt-es.text.md`, 8 pages, against core-pt), all 150 exercises and P8 answer notes rechecked against stems/options/body/charts, all 8 cards viewed at full size plus an enlarged P1 top-strip crop (scratch qc/), dates/weekdays with `date -d` (America/Sao_Paulo), facts rechecked against fresh web sources (not the KIT), mechanical gates re-run by me. No file changed except this report; nothing published.

## Round-2 problem — fixed, verified on the rendered page

P1 top line now reads `VOL. 10　DÉCIMA EDICIÓN` · `CADA SEMANA EN PORTUGUÉS` · `28 DE DICIEMBRE DE 2026 AL 3 DE ENERO DE 2027` with clear gaps between the three segments; no text–text collision. The badge line below the masthead carries the full pairing `TEXTOS EN PORTUGUÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES`, fully legible; footer pairing `TEXTO EN PORTUGUÉS　EXPLICACIONES EN ESPAÑOL` present on all 8 pages (`EXPLICACIONES EN ESPAÑOL` ×9 = badge + 8 footers; `Página {1..8} de 8` each ×1).

## Everything else checked, no findings

- **Portuguese frozen:** articles, headlines, stems, options, matching/cloze stems and matching-definition rights, keys, model text (90 words recounted), TO-FILL placeholders unchanged from core-pt. `p8.py compare`: CLEAN, missing=[], extra=0, uncertain=[], keydiff=[]. `freeze.py diff` vs core: p1 +27/−25, p2 +30/−31, p3 +35/−35, p4 +27/−28, p5 +33/−34, p6 +24/−24, p7 +38/−39, p8 +180/−174; added CJK = 1 × U+3000 only (P1 furniture). European/Brazilian Portuguese spelling, accents, agreement, conjugations, punctuation read clean; no repeated words or truncated sentences.
- **Spanish layer native, no residue:** furniture/badge/footer, 25 glosses + P1 bridge (each glossed word occurs in the body), instruction bridges and labels (Completa / Construye / Reescribe / Escribe / Responde / Relaciona cada palabra), P7 teaching bridges incl. `futuro del subjuntivo`, ¿Y tú? prompts, captions, reader-letter disclosure, all 150 answer notes — all Spanish, accents/agreement/conjugations checked place by place. Portuguese examples inside notes kept in original form. No `billón` anywhere; PT `bilhão` rendered `1000 millones` (Q117 note, ABSTRACT). Spanish numbers: `R$ 1743` in notes/abstract (frozen body keeps `R$ 1.743`), `1 entre 50 063 860`, decimal commas (`R$ 6,00`, `51,79 %`).
- **Qualifiers kept:** P1 caption `se esperan unos 2,5 millones de personas`; `premio estimado de más de 1000 millones de reales` (Q117 + ABSTRACT); `busca — la búsqueda en internet, todavía sin reserva`; body qualifiers intact (`cerca de 2,5/2,7 milhões`, `estimativa, não resultado contado`, `são buscas, não reservas`, seasonal outlook vs 31 Dec forecast, source half-lines).
- **150 answers rechecked:** numbering continuous 1–150, page ranges 10/18/18/18/18/18/12/38, level badges and TOC page numbers Pág. 2–8 correct, cross-references correct (Páginas 4 e 6; golden quotes with source pages 1/4/1/5/2/6/3/7). Arithmetic: 49+32=81, 49−32=17, 1621+122=1743 (≈+7,5%), 51,79+48,21=100, 90+5+5=100. Matching keys (25–28 a/b/c/d, 52–55 a/b/c/d, 141–144 b/a/d/c) verified against the Portuguese rights. Q150 `✓ Texto modelo arriba (90 palabras)`.
- **Facts/dates rechecked fresh:** Copacabana 13 palcos / 70+ shows / Palco Rio 18h / 12 min fogos / 19 balsas / drones; Mega concurso 3100, estimado mais de R$ 1 bilhão, aposta R$ 6,00 até 22h 31/12, sorteio 11h 1/1 Espaço da Sorte, 1 em 50.063.860; salário R$ 1.621 → R$ 1.743 (+R$ 122, INPC 4,89% + 2,5%, R$ 1.742,77), jornada 42h desde 16/12, 40h em dez/2027; São Silvestre 101ª, 15 km, 55 mil vagas, largadas 7h25/7h40/8h05/8h08, kit 26–30/12; Copinha 57ª, 128 times, 2–25/1; dérbi Benfica × Sporting terça 29/12 20h45 Estádio da Luz, 16ª jornada; Salvador cinco noites 30/12–3/1, Fortaleza fogos silenciosos ≥11 min, Paulista 16 min; Lisboa VIVA 2027 21h30, 300 drones, 10 min fogos, metrô greve 24h 31/12, Wonderland até 3/1; BBB 27 segunda 11/1, Tadeu Schmidt, ~100 dias, Seleção 8–10/1; posse presidente terça 5/1, governadores quarta 6/1 (EC 111/2021), 51,79% × 48,21%. Weekdays by `date -d`: 16 qua, 18 sex, 24 qui, 26 sáb, 28 seg, 29 ter, 30 qua, 31 qui, 1 sex, 2 sáb, 3 dom, 4 seg, 5 ter, 6 qua, 7 qui, 8 sex, 10 dom, 11 seg, 18 seg, 19 ter, 23 sáb, 25 seg, 29 sex — all Portuguese and Spanish weekday mentions agree.
- **Cards P1–P8:** no overflow, overlap, footer intrusion, or caption/image mismatch; image credits present (Wilfredor CC0 ×3, Dirk Stoop domínio público, Historic American Buildings Survey, Instituto Moreira Salles). P7 VOL.11 preview heading on one line, body complete.
- **text.md internal-semantics grep = 0** for the full set: standalone serif/sans, hex colour values, font names (Newsreader/Unifraktur/Noto), build-log/registry fragments, `saved,` / `exercises so far` / `TOTAL exercises` / `MODEL words`, flow tags incl. `P*-col*`, `wrap` literals (0 occurrences; duplicated lines are only legitimate repeated furniture/exercise lines), SOP/proofread/lint/scratch. Cloze/dialogue stems, golden-quote sources with page, TOC page numbers all present.
- **TO-FILL 14:** 14 markers in SVG and 14 in text.md, verbatim identical to core (diff of the bracketed strings empty), unfilled, due dates correct, matching the KIT 13-item list (item 8 carries two markers).
- **ABSTRACT:** Spanish, single line (532 B, one trailing newline), no ASCII double quotes, framework `150 ejercicios hechos a partir de los temas de esta semana`, A2 a B2, answers página 8, qualifier and `R$ 1743` kept, no banned framing, no `billón`. Publish handoff excerpt matches donor 2026-w53-pt-en frontmatter verbatim; exercises = 150.

## Mechanical gates (re-run by me)

- `occlusion_audit.py`: 0 flags (selftest OK, 6 classes fired; core 0, NEW vs core 0).
- `boxtitle_check.py`: 20 titles, 224 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 31 boxes, 0 SPILL, 61 OBSERVE.
- `p8.py extract`: noted set 150/150. `p8.py compare`: CLEAN, keydiff=[].
- `freeze.py diff`: as above; added CJK = 1 × U+3000 only.
- `pdftotext` print vs web byte-identical: plain 53,344 B each, `-layout` 111,009 B each; both PDFs 8 pp, 1462.5×2025 pt, fonts embedded (emb/sub/uni = yes).

## Four SHA recomputed — match KIT/task exactly

- text `2026-w53-pt-es.text.md` 52,301 B · `2a600f75e11c545cc7bbdeab7675b1da3f82b486f2933a975145320bd24deab1`
- print `A-Lucerna-VOL10.pdf` 881,772 B · `5d42db8f30dbccd84fc6c43f37acdc5385933c84551c387adfb636c53dfe50ca`
- web `2026-w53-pt-es.web.pdf` 383,349 B · `b151411fedd920a4b6fc331390a9a6f2aa78a7382df72dbf6f0ddf511a37a7a2`
- ABSTRACT `ABSTRACT.txt` 532 B · `035cb91c82a2fa34cb1e0e59eea7dd2089d51576eb9341f0842ba52fc2cee853`

Verdict: FINAL — zero problems in this full independent round.
