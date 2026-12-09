# FIX6-LOG — 2026-w51-pt-ko (Maria Rita out of the «Natal das Estrelas» lineup, P3)

Date: 2026-12-09. Fix agent: scratch-fix-pt-ko-r4-dec08.
Status: In-map fix of the one defect found by R4 (round-4 independent,
NOT FINAL, 1 issue). Core-pt NOT touched. The edition is FINAL but
UNPUBLISHED — fix before push; no correction commit needed. Next round:
R5 (fresh full proofread).

## Defect — P3 article wrongly puts Maria Rita in the «Natal das Estrelas» lineup

Location: `text.md:319` (P3 article, second column); source
`content34.py:19`. No exercise mentions Maria Rita (grep confirms only
`content34.py:19` + `text.md:319`); the P1 "A SEMANA, DIA A DIA" line
("Sáb 19 — Lionel Richie no Nubank Parque; o Natal das Estrelas em
Salvador.") names no artist and needs no change.

Printed (pre-fix): "E em Salvador, o «Natal das Estrelas», no Teatro
Castro Alves, reúne Ivete Sangalo, Zeca Baleiro e Maria Rita num
concerto beneficente."

## Independent web verification (before any change; own searches, not R4's word)

Weekdays confirmed with `date -d` (America/Sao_Paulo): Fri 11 Dec 2026,
Sat 19 Dec 2026, Sun 20 Dec 2026.

**«Natal das Estrelas» 2026 — two nights, Sala Principal do Teatro
Castro Alves (TCA), Salvador; OSBA benefit for Hospital Martagão
Gesteira. Maria Rita is NOT in it:**

- aloalobahia, 2026-12-02 ("Guilherme Arantes é confirmado em concerto
  beneficente da OSBA no TCA"):
  https://aloalobahia.com/noticias/2026/12/02/guilherme-arantes-e-confirmado-em-concerto-beneficente-da-osba-no-tca/
  — "O artista se apresenta no dia 20 de dezembro, ao lado de Zeca
  Baleiro"; "A abertura acontece em 19 de dezembro, às 20h, com Ivete
  Sangalo como atração principal."
- anotabahia ("Guilherme Arantes, Zeca Baleiro e OSBA se unem em
  concerto em prol do Martagão Gesteira"):
  https://anotabahia.com/guilherme-arantes-zeca-baleiro-e-osba-se-unem-em-concerto-em-prol-do-martagao-gesteira/
  — second night Dec 20 with Zeca Baleiro; first night Dec 19 Ivete.
- bahiasocialvip:
  https://bahiasocialvip.com.br/2026/12/guilherme-arantes-se-junta-a-osba-e-zeca-baleiro-no-natal-das-estrelas-2026/
  — "19 de dezembro (sábado), às 20h, com Ivete Sangalo; 20 de dezembro
  (domingo), às 19h, com Guilherme Arantes e Zeca Baleiro".
- mundoba (2026-11-20):
  https://mundoba.com.br/entretenimento/natal-das-estrelas-reune-ivete-e-zeca-baleiro-em-salvador/
  — Dec 20 = "Zeca Baleiro … acompanhado de uma atração surpresa" (the
  surprise guest, revealed Dec 2 as Guilherme Arantes).
- Sympla listing: https://bileto.sympla.com.br/event/130445 — "19/12 –
  Ivete Sangalo; 20/12 – Zeca Baleiro e atração extra a ser anunciada."
- aloalobahia, 2026-11-24 (ticket sales):
  https://aloalobahia.com/noticias/2026/11/24/osba-abre-venda-de-ingressos-para-concerto-beneficente-com-ivete-sangalo-e-zeca-baleiro-saiba-valores/
  — Dec 19 Ivete, Dec 20 Zeca + surprise guest.
- brumadoverdade:
  https://brumadoverdade.com.br/osba-anuncia-guilherme-arantes-em-concerto-pelo-martagao-gesteira/
  — Guilherme Arantes Dec 20 with Zeca Baleiro.
- nv.inf.br, 2026-12-03 (TCA December programme):
  https://nv.inf.br/2026/12/03/tca-anuncia-shows-de-ivete-sangalo-e-maria-rita-em-dezembro/
  — the Natal das Estrelas paragraph lists Ivete Sangalo, Zeca Baleiro
  and Coral Vozes da Vida; Maria Rita appears only as a separate
  December show (see below). Likely mechanism (as R4 noted): the TCA
  programme announcement lists Ivete, Zeca, Maria Rita and Jau together;
  the edition grouped Maria Rita into the benefit concert instead of her
  own Dec 11 show.

**Maria Rita's Salvador show is a separate event — «Redescobrir
Vol. II», Fri 11 Dec, 19h, Concha Acústica (a different hall of the
same TCA complex):**

- Sympla listing: https://bileto.sympla.com.br/event/126867?mp_rtil=Encontre+eventos
  — "Show: Maria Rita - Redescobrir Vol.2; Data: 11 de Dezembro de
  2026; Horário: 19 horas … Local: Concha Acústica do TCA".
- aloalobahia, 2026-12-04:
  https://aloalobahia.com/noticias/2026/12/04/maria-rita-apresenta-novo-show-redescobrir-vol-2-em-salvador-ingressos-custam-a-partir-de-r-150/
  — "retorna a Salvador no dia 11 de dezembro (sexta-feira) com o
  espetáculo 'Redescobrir Vol. 2' … às 19h, na Concha Acústica do
  Teatro Castro Alves (TCA)".
- nv.inf.br, 2026-12-03 (same URL as above) — "Em 11 de dezembro
  (sexta-feira), às 19h, a cantora Maria Rita apresenta Redescobrir
  Vol. II" (Concha Acústica).
- ouviram.com.br:
  https://ouviram.com.br/agenda/shows-e-eventos-em-salvador-dezembro-2026-janeiro-2027
  — event table: "11/12 (sex) | Maria Rita, Redescobrir Vol. 2 |
  Concha Acústica | 19h".

## Fix applied (in-map, core-pt untouched)

- `content34.py:19` + `2026-w51-pt-ko.text.md:319` only:
  "reúne Ivete Sangalo, Zeca Baleiro e Maria Rita num concerto
  beneficente." → "reúne Ivete Sangalo e Zeca Baleiro num concerto
  beneficente."
  (Wording note: the brief said "delete `e Maria Rita`"; to produce the
  exact target sentence the comma after "Sangalo" went with it —
  "Ivete Sangalo, Zeca Baleiro e Maria Rita" → "Ivete Sangalo e Zeca
  Baleiro". Minimal fix; no other word touched.)
- Guilherme Arantes was NOT substituted, per the brief (R4's substitute
  suggestion not taken, for consistency with the pt-en FIX4 decision).
- The P3 Multishow `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de
  dezembro]` placeholder was NOT filled — TO-FILL items are VOL.9 by
  KIT §8; it stays verbatim (confirmed present in the new P3 render).
- `content8.py` untouched — Q150 condition still `== "글쓰기"`.
- Re-ran `run.py` (registry 150, levels A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, types 문장 완성 74 / 객관식 49 / 단어 연결하기
  12 / 문장 만들기 7 / 참/거짓 3 / 다시 쓰기 4 / 글쓰기 1, model words
  100 — identical to FIX5). `run.py` exit 0, **0 overflow** mentions.
  SVG hash check vs pre-fix: exactly 1 SVG changed, p3-cultura only
  (`c30bea0a…` → `1360b64c…`). Re-rendered under the render lock
  (waiter protocol, atomic noclobber claim, released my own lock;
  waited behind kinsoku-zh-cn-ja-dec08 → fanout-nl-en-dec08 →
  fix-pt-en-r3-dec08 → fix-nl-ja-r2-dec08 → fix-nl-fr-r2-dec08 →
  fanout-nl-de-dec08; claimed attempt 156 at 2026-12-09T01:26:06Z):
  `render.py` (exit 0) + `tools/webpdf.py` (exit 0, 51,285 text bytes).

## New SHAs (verified after render)

| File | sha256 | Bytes |
|---|---|---|
| `2026-w51-pt-ko.text.md` | `b2975e581ee3ba58c90d2f83ef4310138a9183584666c3acb47211606a10a1df` | 52,802 — NEW (−12: "Ivete Sangalo, Zeca Baleiro e Maria Rita" → "Ivete Sangalo e Zeca Baleiro") |
| `Lucerna-VOL8.pdf` (print) | `2016aca8bf49289522470713a5a70d45f0594d24b9f0ffa559df0bc9f2a36a46` | 13,158,596 — NEW |
| `Lucerna-VOL8.web.pdf` | `b9d315a1384386758171e9845c9f61028084b0fed1559cdd772f8c820357c871` | 1,312,735 — NEW |
| `ABSTRACT.txt` | `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec` | 403 — UNCHANGED |

## Verification (all gates re-run on the new render; logs in scratch-fix-pt-ko-r4-dec08)

- Rendered P3 **visually confirmed** on `cards/p3-cultura.png` (read
  directly): second column reads "E em Salvador, o «Natal das
  Estrelas», no Teatro Castro Alves, reúne Ivete Sangalo e Zeca Baleiro
  num concerto beneficente." — no Maria Rita, no overflow/overlap; the
  [TO-FILL] Multishow line stays verbatim in the first column.
- Freeze baseline (edition): **8/8 SVGs byte-identical**.
- Freeze diff core-vs-edition: added CJK **3,540** (unchanged vs FIX5),
  added Latin **286** (was 284), removed **370** (was 368). Delta vs
  FIX5 is exactly this one sentence, page 3 only: added
  'reúne Ivete Sangalo e Zeca Baleiro' + 'num concerto beneficente.';
  removed 'reúne Ivete Sangalo, Zeca Baleiro e' + 'Maria Rita num
  concerto beneficente.' (line-wrap split of the single sentence).
  Note: the gates script's inline delta block crashed on dict-typed
  freeze-diff entries (`TypeError: unhashable type: 'dict'`); the delta
  was re-run corrected and saved to `freeze-diff-delta-fix6.log` — the
  numbers above are from the corrected run.
- p8 compare core-vs-edition: **keydiff=[98] ONLY** (the deliberate
  documented Q98 plural deviation — accepted), missing=[], extra=[];
  p8 extract edition **150/150**.
- Occlusion audit (real run): selftest OK (all 6 planted classes
  fired), **0 flags**.
- boxtitle: 20 titles, 467 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- spill sweep: 31 boxes, 94 candidates, **0 SPILL, 94 OBSERVE**.
- pdftotext print vs web: **byte-identical** raw (51,285 B) and
  `-layout` (108,435 B); both PDFs 8 pages, 1462.5 × 2025 pts.
  'Maria Rita' occurrences in print text: **0**; fixed sentence
  present; Q98 plural line present; Q150 line
  (`150. ✓ 아래 모범 글 (100단어)`) present; 'Texto modelo abaixo'
  occurrences: 0.
- P8 geometry: true last baseline max non-footer text y **2537.09**
  (22.91 inside 2560 guide); min font **10.125 pt** (same as core,
  above §1.1 floor 9.75 pt).
- D2 junctions (R3's script, re-run): **163 junctions, 0 at ≤1 px,
  0 unmeasured**.
- Registry dump (separate process): **150 entries**; levels A2 48 /
  B1 71 / B2 31; types identical to FIX5; SVG hashes byte-identical
  after the dump; key mismatches vs core: only Q98 (deliberate plural);
  Q98 key `internações`; Q150 type `글쓰기`, key `Texto modelo abaixo`;
  **all 150 notes contain Hangul**.
- Full 150-key token-aware key-in-article check (`keycheck_fix6.py`,
  R4 script, FIX6 paths; pre-Answers region = text.md lines 1–1030):
  total **150** → full coverage 57, partial 2, zero 17, N/A 74 —
  identical to R4. Adjudications (same as R4, all non-defects):
  - 10 numeric keys (Q1–6: 16/17/18/6/2/82; Q21: 18; Q22: 7,5; Q23:
    691; Q24: 34) — numerals verified present in article body.
  - 5 conjugation keys (Q16 `compara`, Q18 `recebemos`, Q40
    `anunciaram`, Q76–79 `sairá/sairão/começará`) — lemma/infinitive
    given in the stem or article; correct conjugated forms, need not
    appear verbatim.
  - Q140 partial: `O verão começará na segunda, 21.` — future-tense
    rewrite of article "o verão começa" (line 911); correct.
  - Q150 partial: registry key only, not printed; allowed existence
    per brief.
  - Every key's number line present in the Answers list (missing:
    none).

## Spread note — same sentence is wrong in core-pt + all 11 pt editions

The identical wrong sentence is in `core-pt/content34.py:19` (verified:
`grep -c "Maria Rita"` = 1, untouched) and therefore in all 11 pt
reader editions built from it. This fix is in-map for pt-ko only, per
the standing rule (core-pt is NOT to be touched under any
circumstances). Whether/how to fix the other 10 pt editions and core-pt
is a parent decision, not this fix agent's.
