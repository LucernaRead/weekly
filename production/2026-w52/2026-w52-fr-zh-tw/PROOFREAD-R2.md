# PROOFREAD R2 (independent) — 2026-w52-fr-zh-tw (VOL.9)

FINAL — complete independent round, zero issues.

Independent proofreader (fresh, sceptical). Read in full:
`/home/hatch/workspace/weekly-direct/SOP.md`,
`/home/hatch/workspace/weekly-git/AGENTS.md`,
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`,
this edition's `WEEKLY-KIT.md` / `SYNC-LOG.md` / `proofread-round1.md`
(builder claims treated as untrusted and re-verified). No source file
modified; no insert/commit/push; weekly-direct untouched. Registry
rebuild ran only in a scratch copy, since removed.

## Four SHA (recomputed, match dispatch and KIT)

- text `2026-w52-fr-zh-tw.text.md` — 47,127 B —
  `0b84cdaa9f9e9d5b11239c41196cd0453f813212a65cc95b800d88ebfd99ecd6`
- print `La-Lucerna-VOL9-fr-zh-tw.pdf` — 1,108,014 B —
  `e364cdc866761d56ea9eafbaaa43ce39f479922335d705e2c056c0288ea3edca`
- web `La-Lucerna-VOL9-fr-zh-tw.web.pdf` — 852,357 B —
  `5ae10dd3a28fe15b7bc81ceda819a50d1d393b5b9f31d465674b2e321a184702`
  (q85; q80 render diff 0.000524 over the 0.0005 gate, q85 diff
  0.000141 recorded in KIT — adjudicated compliant, higher quality,
  text layer byte-identical)
- ABSTRACT `ABSTRACT.txt` — 333 B —
  `bcec74da2604050ccd1a2fb058ff563ace4d8409508a8b911481d727d50e72b6`
  (single line, Traditional Chinese, no ASCII double quotes, contains
  學法語 / VOL.9 / A2–B2 / 150題 / dates; facts match the issue)

Core-fr four SHA also recomputed and unchanged (text 48,082 B
`5a437053…8760`; print 830,538 B `c12a1c46…ad7`; web 393,579 B
`d9731dd1…099`; ABSTRACT 338 B `f2734450…da3a`). Page SVG SHA-256
prefixes match KIT (p1 `f78ea3a7dff4da40` … p8 `0ab5918db5a7f1dd`).

## Traditional-Chinese layer vs French core (key focus)

- `expl.py`: 309 keys, key set identical to core, read key-by-key
  against the French values. The 22 values byte-identical to core are
  frozen French only: `note_wrap`, 9 box heads (see Observations),
  `stem_e1–e5`, `n_futur2–4`, `n_neg1–2`, `n_cl2`, `n_d4` (French
  forms being taught). Content sources `content12/56/7/8.py`,
  `bslib4.py`, `run.py` byte-identical to core; `content34.py` differs
  only in one head-size argument (25→23, TC gloss width); `render.py`
  only in print filename. French core untouched.
- Shortened-gloss qualifiers kept: 劃線價必須是過去30天裡的最低價
  (prix barré / plus bas des trente derniers jours); 排定的節目，
  可能變更 — 不要與比賽結果混淆 (programme prévu, susceptible de
  changer); 12月26日只有阿爾薩斯-摩澤爾放假 / 25日到處都放假；
  prévu 排定的事，尚未實現 vs décidé 結果已經確定; scope/denominator/
  modality/tense anchors preserved throughout (平均7份禮物 vs 去年9份,
  62%的人擔心 under a stem naming les Français, Ifop訪問了1 884位
  登記選民, moyenne 總數除以人數 in the matching note, 80至100個詞,
  過去30天, 含界 dates 21–27 Dec / jusqu'au lundi 4 janvier in core).
- Reader-layer traps absent: no Hong Kong holiday import (25 Dec
  holiday, 26 Dec Alsace-Moselle only, everywhere it is glossed);
  連假 appears only glossing `un pont` (g1, bridge_valise, Q22 note);
  amounts stay in euros/€ (581 €, 340 €, 132 €; no NT$); no 八強/HBL
  or other local substitution; no Simplified-Chinese residue in
  printed text (unique-CJK scan of text.md + ABSTRACT, 414 chars, all
  Traditional forms; 橄欖/餅乾/哪一天 are Traditional).
- Golden sentences (P7), And-you (ET VOUS？ 你呢？, P2 note), and the
  VOL.10 teaser keep their qualifiers; courrier comment/disclosure
  translated in full (example text, not a reader letter; VOL.10 will
  comment on real submissions). Band heads match core French + TC
  gloss on every page; P8 A/B/E heads (TEXTE À TROUS / CHOIX MULTIPLE /
  REFORMULATION) French-frozen per fr-de precedent, C/D/F/G/H glossed.
- Dates/weekdays verified with `date -d` (Europe/Paris): 21 Mon –
  27 Sun Dec 2026; 12 Dec Sat; 19 Dec Sat; 1 Jan 2027 Fri; 4 Jan Mon;
  6 Jan Wed; 18 Apr / 2 May 2027 Sun; 27 Nov Fri; 2/16/18/20/31 Dec
  and 2–3 Jan all as printed.

## Exercises, answers, TO-FILL

- Scratch registry rebuild (both core and edition): TOTAL 150 each,
  zero FLOW OVERFLOW / HEAD TOO WIDE / warnings; numbering 1–150
  continuous; by page 10/15/18/18/17/18/12/42; levels A2 51 / B1 76 /
  B2 23 — all matching KIT (KIT counts measured, KIT is this
  edition's own). Registry diff core vs edition: 143 notes translated,
  sole non-note diff Q150 key (open writing key translated); 7 notes
  identical French forms (Q16–18, Q35–36, Q106, Q133).
- All 150 answers rechecked against stems/articles; matching sets
  Q22–25 / 49–52 / 73–76 / 85–88 / 140–144 and P8 note repetition of
  the matching letter follow the core pattern.
- `p8.py compare`: CLEAN — core 121 noted, edition 121 noted,
  missing=[], extra_count=0, uncertain=[], keydiff=[150] (translated
  writing key, informational).
- TO-FILL: 10 markers in text.md, date multiset identical to core
  (2026-12-16 ×1, -17 ×1, -20 ×3, -21 ×1, -27 ×3, -28 ×1), verbatim;
  KIT lists the same 8 items.

## Geometry, fonts, text layer (own runs)

- All 8 cards visually inspected page by page: band heads vs core,
  badges, 第N版／共8版 footers, image captions/credits (Colmar
  Tangopaso PD; Serre Chevalier PD; Strasbourg Orfèvres Valentin R.
  CC0; Les Menuires Markfox2 PD — assets byte-identical to core),
  no overflow/clipping/overlap; enlarged crops of P1/P3 gloss boxes,
  P7 grammar note, P8 band right edge show clean CJK↔Latin ink gaps
  (no touching seams), box titles inside boxes, instruction right
  ends clear.
- `occlusion_audit.py` (venv python, real run, selftest fired 6/6
  planted classes): **0 flags**.
- `boxtitle_check.py`: 38 titles, 402 body lines, 0 DEFECT/OBSERVE/
  marginal. `spill_sweep.py`: 33 boxes, 116 candidates, 0 SPILL.
- `freeze.py diff` core→edition: added CJK 2,424 chars, added Latin
  260 strings, all explanation-layer (matches KIT).
- pdffonts (print + web): Noto Sans/Serif CJK **TC** faces only, no
  SC/JP/KR; Newsreader/UnifrakturMaguntia/DejaVu as core class.
  8 pages, 1462.5×2025 pt both PDFs.
- pdftotext print vs web: byte-identical, 47,180 B each (web PDF has
  a real text layer). P8 minimum font 11.25 pt and deepest non-footer
  bbox bottom 1920.6 pt remeasured with PyMuPDF, matching KIT.

## Observations adjudicated (not defects)

1. Nine box heads without TC gloss (head_budget3, head_zoom,
   head_chiffres, head_foot, head_sortir, head_comp6, head_3dates,
   head_courrier, head_teaser): same class adjudicated acceptable in
   the fr-ja independent round (glossed forms fail head-width in this
   family; French target-language furniture with TC explanation
   immediately below/inside each box; boxtitle 0 DEFECT here).
2. Web q85 instead of q80: see SHA note above; recorded in KIT.
3. P1 headline flow note (y=1825 vs bottom 1812) is the core's own;
   visually clear above the rule on the card; scratch rebuild shows
   no OVERFLOW warning.

Verdict: FINAL — zero issues in a complete independent round.
