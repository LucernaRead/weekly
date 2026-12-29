NOT FINAL — 2 problems (Portuguese explanation layer only; core, answers, gates clean)

# Independent proofread round 2 — 2027-w01-en-pt (VOL.11, target en, native pt)

Scope: full round, no sampling. Read SOP + proofreader brief, edition
WEEKLY-KIT, builder round-1 report, trend-en.md; read all visible text
in 2027-w01-en-pt.text.md (2,641 lines) against core-en FINAL
(text sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e,
re-hashed, matches); rechecked all 150 answers against questions/text/
chart; viewed all 8 cards; reran mechanical gates myself. No files
changed except this report; nothing published.

## Problems

1. P2, YOUR TURN box (text.md line 553): "Diz-la em voz alta."
   Should be: "Di-la em voz alta."
   Evidence: Portuguese enclitic o/a after a verb form ending in -z
   drops the -z and becomes -lo/-la (faz+o = fá-lo, diz+a = di-la);
   "Diz-la" is not a correct PT-PT form. Core reads "Say it aloud."
   This is the only occurrence (grep: 1 hit, this edition only).

2. Answer registry type label, Q137–Q140 (text.md lines 2599–2605,
   four occurrences): "Paraphrase"
   Should be: "Paráfrase"
   Evidence: every other registry type label is translated
   (Completar a frase, Escolha múltipla, Ligar as palavras, Reescrever,
   Texto com lacunas, Ler o gráfico, Corrigir o erro, Diálogo,
   Escrita); "Paraphrase" is the English spelling left in the
   Portuguese explanation layer (PT noun: paráfrase). The P8 section
   heading "E PARAPHRASE" is core English and is not flagged; only
   the registry type label in the reader text export is.

## Checked clean

- Core English unchanged in substance: freeze diff added Latin 329
  (Portuguese layer + rewraps), added CJK 11, all U+3000 furniture
  separator; no new target-language text, no residual non-Portuguese
  explanation found besides problem 2. Glosses all occur in the text
  (term, bank holiday, decorations, Epiphany, festival, kite, wassail,
  tie, third round, fixture, hat-trick, semi-final, medal, foundation,
  nurse, treatment, support, service, passive, second conditional).
- Portuguese layer otherwise: PT-PT forms consistent (equipa,
  regresso, dezasseis, ténis, hóquei, ecrã-free, tu imperatives:
  lê, completa, reescreve, escreve, conta, envia, aprende-as, usa-a);
  captions match images and credits (SCG PD unknown author; Edinburgh
  PD George Washington Wilson; Sydney CC0 Dinkum; Alexandra Palace
  CC0 Robert-brook; Sky Tower CC0 August Dominus; Johnson PD Sir
  Joshua Reynolds); furniture Portuguese on all 8 pages.
- Answers: 150, numbering continuous 1–150 (script-verified),
  distribution per KIT; every key rechecked against question, article
  and chart, incl. arithmetic (346−228=118 lead; 5+4+1=10 league
  matches; 32 ties; 18 countries; 31 days; 1,157 honours 2026;
  model text 92 words). Q115 = wears, consistent with P7 Q110
  (crowd wears). Matching sets Q24–27/38–41/56–59/74–77/141–144 all
  correct. Golden sentences verbatim from pages 1–6 with correct
  Portuguese page attributions.
- Facts/dates: all weekday-date pairs verified with date -d
  (2026-12-25 Fri, 12-26 Sat, 12-27 Sun, 12-28 Mon press day,
  12-30 Wed; 2027-01-03 Sun, 01-04 Mon … 01-10 Sun, 01-11 Mon,
  01-17 Sun, 01-25 Mon); fixtures, scores, festival, Pink Test,
  honours and trend claims match trend-en.md sources; search chart
  labelled practice data in Portuguese; no invented polls/quotes.
- Promises: VOL.10 honours promise carried as TO-FILL T4 box on P6;
  readers' letters honestly disclosed (none received, example letter
  labelled as newsroom-written, rolled to VOL.12); five-sentence
  reviews and three sentences invited for VOL.12; VOL.12 preview on P7.
- TO-FILL: exactly 6 markers (T1 x2 on P1/P4, T2 P4, T3 P5, T4/T5 P6),
  same as core and KIT; no answer depends on them; by design they do
  not block FINAL.
- Visual: all 8 cards inspected — no overflow, overlap, footer
  invasion or caption/image mismatch; badges, page refs (p.2–p.8
  contents, cross-refs) and levels correct.
- Gates rerun by me: occlusion_audit svg/ selftest OK, 0 flags;
  boxtitle_check 30 titles / 247 body lines, 0 DEFECT / 0 OBSERVE;
  p8.py compare vs core CLEAN, 76=76 noted, missing=[] extra=0
  uncertain=[] keydiff=[150] (translated writing note);
  freeze diff as above; pdftotext print = web byte-identical,
  49,491 bytes each; pdfinfo 8 pages both, 1462.5x2025 pt;
  pdffonts web all embedded (emb=yes).
- ABSTRACT.txt: Portuguese, single line, no ASCII double quotes,
  facts match the issue (VOL.11, 4–10 Jan 2027, A2–B2, 150 exercises).

## Four SHA recheck (all match dispatch and KIT)

- text 61,724 B sha256 4aab155fec5bcb4d8b401475a38899810086df12752a0e2796c3ce148bec805d
- print 744,663 B sha256 cd3390f6f97894dcc6cc0a7c02576f636d971f8a0bf6a88d07352ff709fc406d
- web 351,456 B sha256 71a7f8e98ca44c12fa822d08e29151401f0ae488ce6128e32cd7b8a8727648da
- ABSTRACT 536 B sha256 cf479ef2c39be119c23a3b46c79f24b822ca986b1c090903b414817616431ce1

Verdict: NOT FINAL until problems 1–2 are fixed and a fresh full
independent round passes with zero problems.
