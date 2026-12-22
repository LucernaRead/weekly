# Proofread round 2 (independent) — 2026-w53-en-ru

FINAL — one full independent round, zero problems in the edition.

Scope: SOP read in full; edition WEEKLY-KIT.md, ABSTRACT.txt,
proofread-round1.md, SYNC-LOG.md and core-en WEEKLY-KIT.md read; full text
export P1–P8 read page by page (English frozen layer + Russian explanation
layer: glosses, bridges, instructions, type names, answer notes, captions,
furniture, Readers' Corner, ABSTRACT); all 150 answers rechecked against
articles/chart/registry; all 8 cards visually inspected; mechanical gates
re-run by this proofreader into
hidden_files/w53/scratch-proof-en-ru/. No file changed except this report
and scratch; no git, no insert, index.json untouched.

## SHA recomputation (all match dispatch and KITs)

Edition: text 74,495 B
d233e841887413b1e75897573d4f7f11af96b5a0c843ac03a5ebbb9a76a3851a;
print 988,567 B
e797753f8e69e20a0d04fc9993373d7949c2cf120c8d65d6a8ae0e5dc8474e84;
web 610,443 B
f47fb58ad6b31997119c747abe26be313053224fd93cc074f81a666422242d0d;
ABSTRACT 879 B
192558eb920ddb53bb7bdc9bf5486fed150c21908bed8b77a71fee096dca1453.
Core: text 52,945 B b3017ca0…; print 805,937 B eeff3427…;
web 355,971 B b3535452…; ABSTRACT 467 B 9b8e281a… (full values as in
core KIT, recomputed identical).

## Mechanical gates (self-run)

- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity intact.
- freeze.py diff: added CJK 14, every one U+3000 (furniture separator;
  per page 4/1/1/1/1/1/1/4); added Latin strings 143, all English terms
  inside Russian notes/furniture; removed strings are the English
  originals of the explanation layer only — no article text, stem,
  headline or key removed. English layer frozen, zero change.
- p8.py extract: noted set 73/150, identical set to core.
  p8.py compare: CLEAN, missing=[], extra_count=0, uncertain=[],
  keydiff=[] — printed keys identical to core, incl. Q139 key
  "In Britain, days grow longer after Dec 21." verbatim and its Russian
  note "единственно верного ответа нет" (Q137–140 likewise; Q150 note
  "по содержанию", key kept English).
- occlusion_audit: 0 flags (selftest OK).
- boxtitle_check: 29 titles, 285 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 45 boxes, 209 candidates, 0 SPILL (209 OBSERVE, all
  neighbouring-column artefacts, adjudicated on the cards).
- style_check rc=0: 8 pages, P8 min font 11.25pt, paper #fbfaf6,
  badges 121 (A2 42 / B1 57 / B2 22), mismatches none, CJK visible 0.
- pdf_edge_scan rc=0: 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 56,388 B each; pdfinfo both
  8 pages, 1462.5x2025 pts; pdffonts embedded/subset/unicode.

## Content checks

- Russian layer read in full P1–P8: cases/aspect/prepositions correct
  (e.g. "Дополните предложения днём недели", "Перепишите в past simple
  (то, что уже случилось)", "выиграйте два — и выиграете весь матч",
  "по 31 дню", "письмо приходит до списка", "выше CBE — Sir или Dame");
  Russian date/time/number forms throughout (31 декабря, 1 января,
  13:00, 21:00, 5:46, 1 157, 107-й, 3-е лицо, мн. число); no residual
  English explanation (remaining English is frozen core content, match
  right-hand definitions, arrow/match notes and credit lines per the
  en-family precedent recorded in the KIT).
- Furniture follows the W52 en-ru precedent (badge, footer
  "Страница {n} из 8", gloss prefix "Прим. — " / bridge "Прим.:",
  kicker, week line "28 ДЕК. 2026 — 3 ЯНВ. 2027", VOL.10). Two strings
  are adapted rather than byte-verbatim from W52 en-ru — top strip
  "Настоящая жизнь по-английски" (W52: "Настоящая жизнь — на
  английском") and "THE BIG STORY　Главная тема" (W52 en-ru kept
  "Headline"; "Главная тема" is the standard Russian-reader form in
  the other W52 *-ru editions). Both are correct Russian furniture;
  only the KIT word "verbatim" overstates this — a documentation
  wording point for the coordinator, not an edition defect.
- TO-FILL: marker sequence identical to core and in order
  (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8); all eight boxes state the
  result was/is not known at press time; nothing pre-filled; no answer
  depends on a TO-FILL result.
- Answers 1–150 continuous, no gaps/dupes; by level A2 60 / B1 68 /
  B2 22; by type as KIT (Выбор ответа 45, Дополните предложение 33,
  Сопоставьте слова 20, Перепишите 16, Вставьте слово в «золотое
  предложение» 8, Пропуски в тексте 8, Чтение таблицы 6, Диалог 5,
  Исправьте ошибку 4, Перефразирование 4, Письменная работа 1);
  MCQ key spread A12 B14 C10 D9. Chart answers re-derived (1,157;
  nearly nine in ten; £5m/£1m; 60 hours; 31 days; 107th). Fixtures
  3+7+1+7+2=20 across Dec 29–Jan 3 as printed; model text 94 words.
- Dates/weekdays verified with date -d (Europe/London): Dec 21 Mon,
  25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat,
  3 Sun, 4 Mon, 5 Tue — all as printed, incl. Russian answer notes.
- Gloss terms all occur in the body (countdown, fireworks, vantage
  point, resolution, challenge, bank holiday, Hogmanay, the bells,
  first footing, ceilidh, fixture, transfer window, quarter-final,
  comeback, tie, vineyard, honour, citation, medal, service).
  Golden sentences: each of the 8 occurs exactly twice in the text
  export; P7 attributions "—— Со страницы N этого выпуска." correct
  on the card.
- ABSTRACT: Russian, single line, no ASCII double quotes; names
  VOL.10, dates, Auckland/Sydney/London/Toronto, Hogmanay, Dry
  January/Veganuary, Premier League, darts final, Canada juniors,
  Australian tennis, New Year Honours, 150 exercises, A2–B2, answers
  p.8 — all true to the issue.
- No internal-structure semantics in reader-facing text (no week/lang
  codes, SOP/proofread/process language; TO-FILL boxes are the
  sanctioned reader-facing form, as in core); searches chart labelled
  practice data in Russian; no US-news framing.
- Cards P1–P8 visually inspected: no overflow, overlap or footer
  intrusion; Cyrillic spacing clean (P1 caption/word of the week,
  P2/P5 captions); captions match images (Sky Tower above trees;
  English Bay old postcard; Edinburgh Castle above Grassmarket;
  Alexandra Palace; Sydney summer sky, bridge at frame edge; Samuel
  Johnson portrait) with credits printed.

Verdict: FINAL.
