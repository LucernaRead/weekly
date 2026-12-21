# Proofread round 1 (builder self-proofread) — W53 nl-de, 2026-12-21

Scope: full German explanation layer (all 254 map entries as shipped,
incl. layout shortenings), all 150 registry keys/notes against stems,
core article and chart, furniture/badge/footer, dates/weekdays, TO-FILL
markers, ABSTRACT, and all 8 cards viewed (P7 golden block also as qc
crop). Dutch core layer not re-edited (frozen; freeze baseline 8/8
byte-identical, diff added CJK = 15 × U+3000 only).

Checks and results:
- German spelling/grammar/capitalisation: read every shipped German
  string in map.json order and again in situ on the cards. Compounds
  and terms verified (Silvesterkabarett, Wunderkerzen, Karbidschießen,
  Neujahrsanbaden, Ausnahmegenehmigung, Geldbuße, Einsparungen,
  Jahresrückblick, Spendenendstand, Studierendenversion,
  Gesundheitsrat). No findings remaining.
- Glossed Dutch words all occur in the article text on their page
  (P1 jaarwisseling/vuurwerkverbod/sterretjes/Nieuwjaarsduik; P2
  oliebol/poedersuiker/carbidschieten/melkbus/loterij; P3
  oudejaarsconference/cabaretier/podium/eindstand/laatste uur — gloss
  prints the bare forms for layout, articles in the article; P4
  finale/titelverdediger/veldrijden/kwartfinale/uitverkocht; P5
  Mol/saboteren/hint/voornemen/volhouden; P6 ontheffing/boete/
  bezuiniging/jaaroverzicht/kans; P7 sterretjes). No findings.
- Answers: registry vs core page/level 150/150; keydiff only the
  sanctioned [137, 138, 150]; arithmetic rechecked (98−10=88, 30+15=45,
  last hour 9 songs, 23rd/28th Top 2000); translation keys 137/138
  match the Dutch stems, stems 139/140 match the frozen Dutch keys;
  model essay 90 words. No findings.
- Dates/weekdays: TZ=Europe/Amsterdam date -d — 28 Dec Mon, 31 Dec
  Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri; German
  notes use the same weekdays. No findings.
- Furniture: badge/footer/page line per tables.json de×nl; gloss
  prefix HINWEIS　; VOL.10 throughout, VOL.9 absent; TO-FILL 8 printed
  markers (T1×2, T2×2, T3, T4, T5, T6) verbatim, no results
  pre-written; reader-letter example + disclosure retained. No
  findings.
- Layout found and fixed during the build (see SYNC-LOG): P3/P5 gloss
  FLOW OVERFLOW, P1 kicker/box-title TEXTX, P7 golden COVER + descender
  clip, P1 boxtitle 2 DEFECT. Final: occlusion 0, boxtitle 0, spill
  0 SPILL, run.py zero warnings, 8 cards clean.
- ABSTRACT: German, single line, no ASCII double quotes, facts only
  from this issue. No findings.

Verdict: self-proofread round 1 complete, zero remaining issues.
NOT FINAL — a full independent proofreading round is required before
FINAL/publish (SOP §8), after the TO-FILL fill.
