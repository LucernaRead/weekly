# FINAL — W52 ko-de independent proofread (round 2)

Date: 2026-12-14. Scope: full independent round, fresh sceptical
perspective — SOP and generic proofreader brief read in full; edition
WEEKLY-KIT.md, SYNC-LOG.md, builder proofread-round1.md, trend-ko.md,
W51 promises (ko) and core-ko FINAL round-3 report read; all visible
text read (2026-w52-ko-de.text.md in full + cards p1–p8 viewed
individually); all 150 answers recomputed against stems/prose/chart
and registry-compared with core; facts/dates re-checked; mechanical
gates re-run personally in scratch
(/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-ko-de-r2),
never run.py in the edition directory. No files changed except this
report (which replaces the copied core round-2 document of the same
name, per dispatch); nothing inserted, committed or pushed.
Copied core documents in the directory (FIX-LOG.md, core proofread
reports, 2026-w52-ko-zh-cn.text.md, check_*.py) are noted in
SYNC-LOG.md and are not a finding; file set at publish is the
publisher's per brief.

## Verdict

FINAL — whole round, zero findings.

## Four SHA recomputed personally — all match dispatch/KIT

Core-ko (FINAL round 3):
- text 2026-w52-ko-zh-cn.text.md: 39,888 B,
  cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef
- print Lucerna-VOL9.pdf: 725,160 B,
  13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958
- web Lucerna-VOL9-web.pdf: 1,494,217 B,
  ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6
- ABSTRACT.txt: 320 B,
  491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1

This edition (ko-de):
- text 2026-w52-ko-de.text.md: 40,426 B,
  cb1d1d9c44fb6c1edd80429e711ef45806a68cd400f59fbf61e842cc9e2c5def
- print Lucerna-VOL9.pdf: 596,703 B,
  1366ca671f7e83e262da0fc72cd757a9485711385a5928f7ee317b76f13b5d55
- web Lucerna-VOL9-web.pdf: 1,199,405 B,
  045b28bbcf3eb3c8d1eb2a32d8f267fd851392990b36a2736947874134e717cf
- ABSTRACT.txt: 539 B,
  a891376f1b42e785a165b13270ffcf16b5ced7171fe56b59fa7e2b58e42c8280
  (German, single line, zero ASCII double quotes; facts match issue:
  Friday Christmas + three free days, SBS Gayo Daejeon 30th / first
  two evenings / 44 acts, Dongji red-bean soup, Gwanghwamun market +
  lantern festival, Gwangju FC stays in K League 1, series/season
  songs, flu 1.738 admissions highest in seven years, 150 exercises
  A2–B2, German explanations, answers p. 8.)

## Korean core frozen; German explanation layer native

- freeze baseline: 8/8 core SVGs byte-identical, core integrity
  intact (shipped core SVGs re-hashed unchanged).
- freeze diff: added CJK 54 chars total, every one adjudicated —
  U+3000 furniture separators, gloss-head Korean terms quoted in the
  German HINWEIS boxes, P7 clinic/frame quoted Korean (사흘 연휴,
  동안, ~는 게 좋아요, 은/을), P8 German notes quoting Korean
  titles/names (천천히 강렬하게, 기프트, 아이데일) and match-note left
  terms. No new target-language prose; removed strings are the
  Chinese explanation layer plus Korean inside translated
  headings/notes/furniture (masthead badge, photo credits, chart
  source line).
- Source Hangul-token multiset diff (content*.py vs core) confirms:
  removed tokens are only masthead/badge, photo credits and the P6
  chart source line; added tokens are only quoted terms in German
  notes. Articles, headlines, stems, options, P7 teaching paragraphs,
  example letter, model text, bylines, date line, captions and
  TO-FILL sentences are byte-identical to core.
- Explanation layer is German throughout: HINWEIS glosses (22 in
  pdftotext), exercise type labels, answer notes, match notes,
  headings/box titles (Korean retained first), band subtitles,
  masthead badge (KOREANISCHER TEXT / DEUTSCHE ERKLÄRUNGEN — DIE
  AUSGABE FÜR DEUTSCHSPRACHIGE LESER), footer (TEXT AUF KOREANISCH /
  ERKLÄRUNGEN AUF DEUTSCH, Seite n von 8 on all 8 pages), P8
  separators (— SEITE n —), photo credits (Foto: / Archivfoto), date
  cards, clinic/frame/letter disclosures, quote translations, Q140
  stem in German with Korean key. Han ideographs: 0 in text.md, 0 in
  pdftotext, 0 in the registry. No residual Chinese explanation.
- Every glossed Korean word occurs in the adjacent prose (checked
  gloss by gloss p1–p7); German glosses accurate (연휴 freie Tage am
  Stück, 공휴일 gesetzlicher Feiertag, 팥죽 Bohnensuppe / rote
  Bohnensuppe in notes and quotes, 새알심 Klößchen, 표본감시
  Sentinel-System, 확진 bestätigter Fall, 접종률 Impfquote,
  -부터 von … / -까지 bis …, 처음으로 zum ersten Mal, -이래 seit …).

## CJK font layering (personally verified)

- pdffonts print: Newsreader, Noto Serif/Sans CJK kr
  (Regular+Bold), UnifrakturMaguntia. No SC/JP/TC face.
- pdffonts web: same families Lucerna-renamed (Noto Serif/Sans CJK
  KR, Newsreader, UnifrakturMaguntia). No SC face.
- SVG font-family sets p1–p8: Newsreader + Noto Serif CJK KR +
  Noto Sans CJK KR (+ UnifrakturMaguntia on p1) only; svglib
  _D5_READER = "latin" is the single reader-layer switch vs core.
- Reader surfaces carry no Han ideographs; Korean prose renders in
  KR glyphs on all 8 cards. CJK↔Latin boundaries clean (DDP,
  Christmas Tree는, »은«/»을«/»동안«, SBS 가요대전은,
  A(H1N1)pdm09예요); no line-start orphan punctuation on cards.

## Answers — all 150 recomputed, all correct

Registry dumped in scratch copies of both editions (TOTAL 150;
P1 10, P2–P6 18 each, P7 12, P8 38; A2 50 / B1 73 / B2 27; model
text 158 chars, in stated 150–200). Page/level identical to core
for all 150; numbering 1–150 continuous; contents/cross-refs/page
badges consistent.

- Keys identical to core except Q137–139 (German translation keys)
  and Q150 (open-task key parenthetical in German). p8.py compare:
  CLEAN, core 150 noted, edition 150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138, 139] — note-set
  equal to core.
- keydiff adjudicated one by one, German keys correct:
  - Q137 올해 크리스마스는 금요일이에요 →
    "Weihnachten ist dieses Jahr an einem Freitag." (Siehe Seite 1)
  - Q138 올해는 팥죽을 먹는 해예요 →
    "Dieses Jahr ist ein Jahr für rote Bohnensuppe." (Siehe Seite 2)
  - Q139 가요대전이 처음으로 이틀 동안 열려요 →
    "Das Gayo Daejeon dauert erstmals zwei Tage." (Siehe Seite 3)
  - Q140 (not in keydiff): German stem "Von Freitag bis Sonntag
    sind es drei freie Tage." → Korean key 금요일부터 일요일까지
    사흘 연휴예요, note "Siehe Titelseite, Seite 1".
  - Q150 key "(Offene Aufgabe, Modelltext unten)", note
    "Modelltext in Abschnitt H auf dieser Seite (158 Zeichen)".
- Every other key checked against stem, prose and chart, including
  match sets 25–28 / 43–46 / 61–64 / 141–144 pair by pair,
  Q76 = 6 (»기프트« Folge 7 am 26. Dez.), Q87 1,738−441 = 1,297,
  Q88 1,188/1,738 = 68.4%, Q97–100 true/false, past-tense rewrites
  57–60, word-order 79–82 / 133–136. All 150 German answer notes
  read and faithful to core notes and keys.

## TO-FILL (7 markers, verbatim from core)

Exactly 7 literal markers in source, text.md and pdftotext, same
dates and surrounding Korean wording as core, one-to-one with KIT
items 1–6: P3 rail [TO-FILL 2026-12-25]; P6 [TO-FILL 2026-12-18];
P4 [TO-FILL 2026-12-25]; P4 [TO-FILL 2026-12-20];
P3 [TO-FILL 2026-12-26]; P3 film [TO-FILL 2026-12-25] +
P5 OTT [TO-FILL 2026-12-25]. Nothing unconfirmed asserted in German
either. No other production meta-text on reader surfaces.

## Facts and dates

- Dates/weekdays verified with date -d (Asia/Seoul): 2026-12-21 Mon,
  12-22 Tue, 12-24 Thu, 12-25 Fri, 12-26 Sat, 12-27 Sun,
  12-31 Thu, 2027-01-01 Fri. Christmas Friday 12-25 and SBS Gayo
  Daejeon 12-24–25 as printed.
- Fresh source spot-checks today: SBS Gayo Daejeon 30th, first two
  nights Thu 12-24 / Fri 12-25 at Ilsan KINTEX, 44 acts, MCs as
  printed; KDCA week 49 (11-29–12-5) 1,738 inpatients at 223
  sentinel hospitals, most since 2020 Jan wk2 1,956, peak 708,
  ILI 54.1/1,000 rising 7 weeks, 86 vs 47 death reports, chart
  441 / 460 / 930 / 1,361 / 1,738; Dongji 12-22 Tue 05:50, lunar
  11-14, 팥죽 year. All as printed; German layer adds no new fact.
- W51 promises (ko, 4) inherited: Christmas, Dongji, reader letter
  (example + Korean/German disclosure, to VOL.10), SBS (results
  TO-FILL). P7 VOL.10 teaser present.

## Mechanical gates re-run personally

- occlusion_audit svg: selftest OK (6 planted classes fired),
  0 flags.
- boxtitle_check: 102 titles, 966 body lines, 0 DEFECT / 0 OBSERVE
  / 0 marginal.
- spill_sweep: 52 boxes, 369 candidates, 0 SPILL.
- p8.py extract: noted set 150/150. p8.py compare: CLEAN (above).
- freeze baseline 8/8 byte-identical; freeze diff added-CJK 54,
  all adjudicated (above).
- pdftotext print = web byte-identical, 50,513 B (>0); both PDFs
  8 pages. Print 596,703 B, web 1,199,405 B.
- Scratch registry rebuild flow ends match KIT, zero overflow
  warnings (P2-feature 1404/1540, P7 teaser 2516.82, P8-keys
  2366/2540).

## Images and layout (cards p1–p8 viewed individually)

6 photos, captions match pictures, old photos year-labelled with
Archivfoto, German credit under each in print and text.md
(christmas CC0 Striker9498 2016, flu PD CDC/F. A. Murphy 1976,
ddp CC0 lumoplank, soccer PD Bain News Service, rink1893 PD
William Notman & Son 1893, ski CC0 Kalatpadai 2013); no artist
portraits, P5 photo-less, P6 official-data chart. No overflow,
overlap, truncation or footer intrusion on any page; P8 answers
legible and clear of the footer; TO-FILL markers sit in flow.

## Ambiguity note (not a finding; for the fill round)

로맨틱 한강 크리스마스 마켓 opening hour: paper prints 오후 1시부터
(P2, P3), byte-identical to core-ko, which recorded the Seoul city
official page body text (13:00~21:00) against a 14:00 poster/alt
listing. Confirmed identical to core in both places; not an edition
defect. Fill round to recheck the organizer notice and align if
14:00 is confirmed, as core round 3 already flagged.

## Verdict restated

FINAL — full independent round, zero findings. Four SHA (core and
edition) all match dispatch/KIT; Korean core frozen; German
explanation layer native with no Han on reader surfaces; KR-only
CJK faces in print and web; TO-FILL 7 verbatim; P8 note-set equal
to core with keydiff=[137, 138, 139] adjudicated correct; all 150
answers correct; geometry audit zero flags; 8 cards clean;
pdftotext print/web byte-identical. TO-FILL fills remain due per
KIT dates before publication.
