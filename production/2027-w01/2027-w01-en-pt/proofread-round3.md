FINAL — 0 problems

# Independent proofread round 3 — 2027-w01-en-pt (VOL.11, target en, native pt)

Scope: full round after round-2 fixes, no sampling. Read SOP + proofreader
brief, edition WEEKLY-KIT, FIX-LOG, round-1/round-2 reports; read all
visible text in 2027-w01-en-pt.text.md (2,641 lines) against core-en
(text sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e,
re-hashed, matches dispatch); rechecked all 150 answers against
questions/text/chart; viewed all 8 cards; reran mechanical gates myself.
No files changed except this report; nothing published.

## Round-2 fixes verified
1. P2 YOUR TURN (text.md line 553): "Di-la em voz alta." — correct
   enclitic form; "Diz-la" no longer occurs anywhere (grep).
2. Registry type Q137–140 (lines 2615–2621) and standalone export label
   (line 2219): "Paráfrase" x5; no English "Paraphrase" label remains.
   P8 section heading "E PARAPHRASE" (line 2185, core English) unchanged,
   visible on P8 card.
3. Q115 key = wears (line 2571, "wears = terceira pessoa"), consistent
   with P7 Q110 (crowd wears) and the cloze options A. wears B. wear
   C. wearing.

## Checked clean
- Core English unchanged in substance: freeze diff added Latin 329
  (Portuguese layer + rewraps), added CJK 11, all U+3000 furniture
  separator; no residual non-Portuguese explanation. Glosses all occur
  in the text (term, bank holiday, decorations, Epiphany, festival,
  kite, wassail, tie, third round, fixture, hat-trick, semi-final,
  medal, foundation, nurse, treatment, support, service, passive,
  second conditional).
- Portuguese layer: PT-PT forms consistent (equipa, regresso, dezasseis,
  ténis, hóquei; tu imperatives lê, completa, reescreve, escreve, conta,
  envia; clitics Di-la, aprende-as, Usa-a, Encontra-as, joga-se);
  captions match images and credits (SCG PD unknown author; Edinburgh
  PD George Washington Wilson; Sydney CC0 Dinkum; Alexandra Palace
  CC0 Robert-brook; Sky Tower CC0 August Dominus; Johnson PD Sir
  Joshua Reynolds); furniture Portuguese on all 8 pages.
- Answers: 150, numbering continuous 1–150 (script-verified),
  A2 60 / B1 68 / B2 22; every key rechecked against question, article
  and chart, incl. arithmetic (346−228=118 lead; 5+4+1=10 league
  matches; 32 ties; 18 countries; 31 days; 1,157 honours 2026; model
  text 92 words). Matching sets Q24–27/38–41/56–59/74–77/141–144 all
  correct. Golden sentences verbatim from pages 1–6 with correct
  Portuguese page attributions. Translation-key and paraphrase-stem
  conventions per adjudication (reader-language keys, W53 precedent).
- Facts/dates: all weekday-date pairs verified with date -d
  (2026-12-25 Fri, 12-26 Sat, 12-27 Sun, 12-28 Mon press day,
  12-30 Wed; 2027-01-03 Sun, 01-04 Mon … 01-10 Sun, 01-11 Mon,
  01-17 Sun, 01-25 Mon); fixtures, scores, festival, Pink Test,
  honours claims match core/trend sources; search chart labelled
  practice data in Portuguese; no invented polls/quotes.
- Promises: VOL.10 honours promise carried as TO-FILL T4 box on P6;
  readers' letters honestly disclosed (none received, example letter
  labelled newsroom-written, rolled to VOL.12); five-sentence reviews
  and three sentences invited for VOL.12; VOL.12 preview on P7.
- TO-FILL: exactly 6 markers (T1 x2 on P1/P4, T2 P4, T3 P5, T4/T5 P6)
  in text export and print text, same as core and KIT; no answer
  depends on them; by design they do not block FINAL.
- Visual: all 8 cards inspected — no overflow, overlap, footer
  invasion or caption/image mismatch; badges, page refs (p.2–p.8
  contents, cross-refs) and levels correct; Di-la visible P2,
  E PARAPHRASE intact P8.
- Gates rerun by me: occlusion_audit selftest OK, 0 flags;
  boxtitle_check 30 titles / 247 body lines, 0 DEFECT / 0 OBSERVE;
  p8.py compare vs core CLEAN, 76=76 noted (by design), missing=[]
  extra=0 uncertain=[] keydiff=[150] (translated writing note);
  freeze diff as above; pdftotext print = web byte-identical,
  49,490 bytes each; pdfinfo 8 pages both, 1462.5x2025 pt;
  pdffonts web all embedded (emb=yes).
- ABSTRACT.txt: Portuguese, single line, no ASCII double quotes,
  facts match the issue (VOL.11, 4–10 Jan 2027, A2–B2, 150 exercises).

## Four SHA recheck (all match dispatch and KIT)
- text 61,723 B sha256 c612e2a6c1d5113a3c4c328ce90dd55ad34b8f896345c5308750424dc69d76d5
- print 744,663 B sha256 3b43d2c03270119e61a0301c440a35715146131faa9529cdc8d9d2c917c8a022
- web 351,446 B sha256 116d10966b24b82d2ef7b5cc897fb7d427cae334a0d685a0810a2de818cad1de
- ABSTRACT 536 B sha256 cf479ef2c39be119c23a3b46c79f24b822ca986b1c090903b414817616431ce1

Verdict: FINAL — one full independent round, zero problems.
