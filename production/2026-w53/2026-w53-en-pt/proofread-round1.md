# W53 en-pt (VOL.10) — Builder self-proofread, round 1

Date: 2026-12-22. Object: production/2026-w53/2026-w53-en-pt/. Method:
SOP + fan-out brief + core KIT + W52 en-pt KIT read; core FINAL verdict
(independent round 6) and four SHA recomputed and matched; full Portuguese
explanation layer read in the text export and on all 8 cards; registry
compared with the core (levels, pages, keys, note print-status); all
mechanical gates run. This is NOT a FINAL certification — independent
proofreading is assigned separately by the coordinator.

## Defects found and fixed
1. Occlusion audit first run: 1 TEXTX flag on P1 — the full Portuguese week
   line ("SEMANA DE 28 DE DEZEMBRO DE 2026 A 3 DE JANEIRO DE 2027")
   overlapped the top-strip centre text by 60.8px. Fixed by abbreviating
   to "SEMANA DE 28 DE DEZ. A 3 DE JAN. DE 2027" (map + source amended),
   rebuilt, re-rendered under the render lock, re-audited: 0 flags.
   All other gates re-run green after the fix.
2. Text export cleanliness (coordinator note, en-family defect class):
   the first export carried the 8 build-log lines the core export carries
   (P1–P7 "saved, exercises so far:", P8 "saved, TOTAL exercises:") plus
   a "MODEL words:" fragment. Exporter filter extended and the file
   cleanly re-exported. Final internal-semantics grep = 0 for every class:
   standalone serif/sans lines, hex colour codes, font names, build-log
   fragments (saved, / exercises so far / TOTAL exercises / MODEL words),
   SOP/proofread/lint/scratch, middle/end lines, flow tags.

## Checks, all clean after the fixes
- English layer frozen: source diff vs core is exactly the 175-pair /
  345-replacement translation map (changed-line counts match the W53
  en-fr sibling scope per file); freeze diff removed strings audited —
  furniture, glosses, captions, instructions, Readers' Corner and P8 note
  fragments only, no article text, stem, headline or key removed.
- Answers: registry 150, by page 10/17/18/18/18/18/12/39, by level
  A2 60 / B1 68 / B2 22; keys identical to core except Q150's translated
  label; note print-status set identical (73); p8.py compare CLEAN,
  keydiff=[150]. Numbering continuous 1–150 on the cards.
- Portuguese layer: European Portuguese, tu forms throughout (lê, escolhe,
  completa, reescreve, escreve, conta, vê); accents correct on all cards
  (inglês, explicações, página, resolução, ténis, Chéquia, Letónia);
  gloss headwords all occur in the body (countdown, fireworks, vantage
  point, resolution, challenge, bank holiday, Hogmanay, the bells, first
  footing, ceilidh, fixture, transfer window, quarter-final, comeback,
  tie, vineyard, honour, citation, medal, service); English examples
  inside glosses/notes kept in English; no other-language residue.
- Dates/weekdays in Portuguese notes agree with the English text
  (véspera de Ano Novo quinta-feira 31 de dez.; final de dardos domingo
  3 de jan.; desfile de Londres às 13 h; procissão das tochas terça-feira
  29 de dez.); verified with date -d Europe/London.
- TO-FILL: 8 marker occurrences, verbatim, equivalent, core order
  (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8); nothing pre-written; no
  answer depends on a TO-FILL result.
- Golden sentences: all 8 occur exactly twice in the text export.
- Gates: run.py TOTAL 150, MODEL 94, zero warnings; freeze baseline 8/8;
  occlusion 0 flags; boxtitle 29 titles 0/0/0; spill 45 boxes 0 SPILL;
  pdftotext print/web byte-identical (51,631 B); both PDFs 8 pages,
  fonts embedded/subset/unicode; q80 render diff print 0.000102 /
  web 0.000293 (≤0.0005); P8 last baseline 1919.09pt, min answer font
  11.25pt.
- Visual: all 8 cards inspected — badge/footer pairing visible, captions
  match images, no overflow/overlap/footer intrusion, P8 answers end
  above the footer.

## Retained, with reasons
- Band titles, box titles, section heads, contents, P7 teaching paragraphs,
  example letter, model text, chart labels and TO-FILL boxes stay English:
  target content, per W52 en-pt and W53 sibling precedent.
- Match-set answer notes keep the English headword + letter form
  ("resolution c"): print-status (≤12 chars) preserved, W52 precedent.
- Q150 key label translated ("pergunta aberta — vê a caixa de redação;
  texto-modelo na caixa"), W52 precedent; p8 keydiff=[150] is this label.
