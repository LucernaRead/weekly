FINAL — zero findings. Independent proofread round 3 (N=3, next unused number), 2027-w01-en-it (VOL.11, January 4–10, 2027; target=en, native=it).

## Scope done in full (no sampling)
- Read SOP (`weekly-direct/SOP.md`) in full, proofreader brief, WEEKLY-KIT.md,
  FIX-LOG.md, SYNC-LOG.md, trend-en.md, w53-promises.md (en entry).
- Read all visible text in `2027-w01-en-it.text.md` (2,645 lines) page by page:
  English body/stems/keys frozen from core-en; Italian explanation layer
  checked for spelling, accents (lunedì, città, è, Com'è, perché), agreement,
  tu-form consistency, punctuation, repeated/truncated words. No English
  explanation residue; glossed words (term, bank holiday, decorations,
  Epiphany, festival, kite, wassail, tie, third round, fixture, hat-trick,
  semi-final, medal, foundation, nurse, treatment, support, service) all
  occur in the body text they annotate. Captions Italian, match images.
- All 150 answers rechecked against stems/body/chart: numbering 1–150
  continuous, levels A2 60 / B1 68 / B2 22, types match KIT counts
  (Completa 33, Scelta multipla 45, Riscrivi 16, Abbina 20, Grafico 6,
  Frase d'oro 8, Correggi 4, Completamento 8, Parafrasi 4, Dialogo 5,
  Scrittura 1). Q115 = wears (wears = terza persona), consistent with P7
  Q110 error clinic. Arithmetic: 346−228=118 lead; 5+4+1=10 league matches;
  model text 92 words (80–100 required); 8 golden sentences each exactly
  2× in text export, page attributions correct. Contents page, cross-refs
  (pp.2–6), level badges, footers "Pagina n di 8" all correct.
- Dates/weekdays verified with `date -d` (Europe/London): Dec 25 2026 Fri,
  26 Sat, 27 Sun, 28 Mon, 30 Wed; Jan 3 2027 Sun, 4 Mon – 10 Sun, 11 Mon,
  17 Sun, 25 Mon — every printed weekday matches.
- Facts spot-rechecked against fresh sources, not KIT alone: Sydney
  Festival 7–25 Jan 2027 with Kite Choir 7–10 Jan at the Opera House
  (sydneyfestival.org.au and programme reporting); 2026 New Year Honours
  1,157 recipients published in The Gazette (Cabinet Office reporting);
  remaining fixtures/results identical to trend-en.md source list. No
  invented polls, quotes or accounts; search bars labelled practice data
  in Italian.
- All 8 cards viewed: no overflow, overlap, footer intrusion or clipped
  text; images (SCG 1930s, Edinburgh Castle, Sydney Harbour, Alexandra
  Palace, Sky Tower Auckland, Samuel Johnson) with Italian captions and
  public-domain/CC0 credits; P8 answers legible, Q115 wears printed.
- Promises: VOL.10 honours promise carried as P6 box (TO-FILL T4, official
  list pending at press); Readers' Corner prints editor's example with
  Italian disclosure, no fabricated letter, promise rolled to VOL.12;
  VOL.12 preview present. TO-FILL exactly 6 printed markers (T1 ×2 P1+P4,
  T2 P4, T3 P5, T4 P6, T5 P6), matching KIT; no answer depends on them;
  per dispatch they do not block FINAL.
- ABSTRACT.txt: Italian, single line, no ASCII double quotes, names
  VOL.11, dates, topics, 150 exercises, A2–B2.

## Mechanical gates rerun by me
- occlusion_audit.py svg/: 0 flags (positive control fired).
- boxtitle_check.py: 30 titles, 243 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 46 boxes, 0 SPILL.
- p8.py compare vs core-en: CLEAN, noted 76/150 = core 76, missing=[],
  extra=0, keydiff=[150] (adjudicated Italian Q150 key; Q115 now matches
  core).
- freeze.py diff vs core-en: added CJK 8, all U+3000; added Latin 330
  strings, all Italian explanation/furniture or answer-key rewrap
  fragments; removed strings explanation-layer only — English core intact.
  (KIT's "326" is a stale pre-fix count, documentation note only; the
  edition files themselves are unaffected.)
- pdftotext print vs web: byte-identical, 49,236 B. pdfinfo: 8 pages
  both, 1462.5×2025 pt.
- Core identity: core-en text SHA recomputed =
  22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e,
  matching dispatch.

## Four SHA recomputed (all match dispatch/KIT)
- 2027-w01-en-it.text.md — 60,920 B — 9b14dafc3454d14a4bc0ff8c200a13c82adfced71e8e8d4cafd48ec9795f72aa
- The-Lucerna-VOL11-en-it.pdf (print) — 738,815 B — 6d0a41354d0826d97e5087d000a2f46dc359f9c74ce6fd8789a630d0879d1508
- The-Lucerna-VOL11-en-it.web.pdf (web) — 345,634 B — e968a784725f0ff01a7e885007806abb220f3b25e082f6f9a040ff73d9a05927
- ABSTRACT.txt — 458 B — 702b13ed5bb2d943f27beb13d0d13a87f9d0dac33061cab1a2581b0279cc3632

No files modified except this report; nothing published.
