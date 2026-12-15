# Proofread round 2 (independent) — 2026-w52-fr-ja VOL.9

FINAL — whole round zero issues.

Independent proofreader, fresh/sceptical pass. Read SOP
(/home/hatch/workspace/weekly-direct/SOP.md), generic brief, edition
KIT/SYNC-LOG/proofread-round1 (treated as untrusted, re-verified item by
item), core-fr KIT, W51 fr-ja KIT precedent. No source modified; no
insert/commit/push; weekly-direct untouched. Scratch built and removed
under the edition dir (scratch-proof2), no large files via /tmp.

## Four SHA (recomputed, match dispatch and KIT)
- text 2026-w52-fr-ja.text.md — 50,985 B — 88965a77242e1e4d38df23e6670762771b358304177672f66d258046e3440b24
- print La-Lucerna-VOL9-fr-ja.pdf — 1,030,879 B — e3bc542410b47cf869430ee194ba459c9c0108c26ba748c5eca61bec224eac24
- web La-Lucerna-VOL9-fr-ja.web.pdf — 862,062 B — 2ac6c894d63735abc845dab12027aff5e2fe245bd0ab81a747de60154fee041a
- ABSTRACT.txt — 414 B — 18e399024ff4af5117da74cd5fa7d0e837f180e0205dab7ccf39590a103da212
Core four SHA also recomputed and match dispatch (text 5a437053…8760
48,082 B; print c12a1c46…ad7 830,538 B; web d9731dd1…099 393,579 B;
ABSTRACT f2734450…da3a 338 B); core unmodified.

## Frozen French / exercises / TO-FILL
- content12/34/56/7/8.py, bslib4.py, dump_reg.py, run.py byte-identical
  to core; render.py differs only in print filename; svglib.py only JP
  CJK face (_jp_index, Noto Serif/Sans CJK JP), -kern measurement,
  kinsoku wrap.
- Scratch rebuild (edition copy): TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX warnings; by page 10/15/18/18/17/18/12/42,
  A2 51 / B1 76 / B2 23; all 8 rebuilt SVGs byte-identical to shipped.
  Core scratch rebuild likewise 8/8 byte-identical to core SVGs.
- Registry core vs edition (dump_reg both in scratch): 150/150; only
  note fields differ (145 changed) and #150 key (translated writing
  label 自由問題 — 配点は作文の枠内に、モデルは隣の枠にあります);
  all other answer keys/stems/levels/pages/types identical.
- TO-FILL: 10 markers, same order/dates as core in text.md, SVG (10),
  pdftotext print (10) and web (10): 2026-12-28, 2026-12-20,
  2026-12-21, 2026-12-27, 2026-12-17, 2026-12-27, 2026-12-27 in
  bracket form plus 3 line-wrapped in the French body (P2 colis,
  P4 PSG/handball/Coupe), matching core exactly; chart_note keeps
  [TO-FILL 2026-12-27].

## Japanese layer, key by key (309/309)
All 309 core French strings read against the Japanese. Key set equal;
identical values only the 6 unglossed box heads, stem_e1–e5 (frozen
French reformulation stems), n_futur2–4, n_neg1–2 (French grammar
labels). Same core string → same Japanese everywhere (0 divergent).
Defect classes checked, none found:
- Example mistranslation: n_photo3 « 31 candidates au départ » =
  最初は31人の候補者 (the round-1 fix verified in print P8 Q64 note);
  no same-class error elsewhere (au départ / première dauphine =
  準ミス1位, dauphine = 2位, premier tour = 第1回投票/最初の投票 —
  first-vs-order kept distinct).
- Deadline inclusivity: fermeture 24 déc. 18 h = 12月24日18時に閉まる
  exact everywhere; acheter_note 過去30日間でいちばん安い価格でなければ
  なりません keeps doit + superlative scope; writing 80–100語 inclusive.
- Modality/scope: prévu = 予定で、まだ実現していない vs décidé =
  結果が分かっている; susceptible de changer / peut bouger / peuvent
  changer = 変わることがあります/ある at full strength, not certainty.
- Tense: gp1–gp8 / n_gp1–8 (présent, passif a été élue, indicatif
  commenceront, conditionnel étaient/pourraient) all correct.
- Numbers/dates: Japanese format consistent (12月25日金曜日, 21時50分,
  2027年4月18日); numeric values all match core (digit-word conversions
  sept→7, cinq→5, huit→8, trente→30 verified); dates/weekdays verified
  TZ='Europe/Paris' date -d: 12 Dec Sat, 21 Mon … 27 Sun Dec 2026,
  6 Jan 2027 Wed, 18 Apr 2027 Sun — all Japanese strings match.
- Box titles complete; glossed heads present except the 6 adjudicated
  below. No residual French/Chinese explanation; non-euc_jp kanji scan
  of expl.py/text.md/ABSTRACT = 0.

## Mechanical gates (self-run)
- occlusion_audit: selftest 6 classes fired; 0 flags.
- boxtitle_check: 40 titles, 416 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- p8.py compare: CLEAN, noted 121/121 both, missing=[] extra=0,
  keydiff=[150] (translated writing label only).
- freeze.py diff core→edition: added CJK 3,864 chars (Japanese layer),
  added Latin strings 280 — inspected: run fragments split at CJK
  boundaries, French gloss terms, numbers, and reflowed core French
  lines; no new French core text, removed strings are the French
  explanation layer only.
- pdftotext print = web byte-identical, 51,015 B,
  sha256 557880a4b4b8f0e81b0479049073cfda51cc3b54f6cfb91ef2ae3cd24e9f1fc3.
- Both PDFs 8 pages, 1462.5×2025 pt; P8 min font 11.25 pt print and web.
- pdffonts print/web: NotoSans/Serif CJK JP faces only (print 4,
  web 25 subsets), 0 SC/TC/KR faces; Latin Newsreader.
- CJK↔Latin junction: -kern measurement (renderer-aligned) gives CJK
  advance exactly 1.000 em min/max (sans/serif, regular/bold) — no
  negative gap / eaten space.
- Kinsoku visual-line scan (own grouping): 5 line-start punctuation
  hits; 4 are core French lines identical in core (core scan 6), 1 is
  the P4 gloss colon (adjudicated below). No small-kana/chouonpu/
  closing-punctuation Japanese line starts.
- ABSTRACT: single Japanese line, no ASCII double quote, names
  Le Lucerna VOL.9, フランス語週刊, 日本語読者, 150問, A2–B2,
  2026年12月21日–27日 and this issue's real topics.
- 8 cards viewed full-page: no overflow, overlap, footer intrusion,
  tofu or wrong glyph forms; P1 badge フランス語テキスト　日本語の解説 —
  日本語読者のための版 and footer 本文はフランス語　解説は日本語 visible
  every page; images/credits as core (Colmar PD, Strasbourg CC0,
  Serre Chevalier PD, Les Menuires PD archive caption).

## Observation adjudications (not defects)
1. Web q85 (render diff 0.000141) vs brief q80 (diff 0.000524, over
   the 0.0005 gate): compliant in substance and recorded in KIT.
   q85 is higher quality than q80, text layer byte-identical, web
   862,062 B well under the SOP 附则四 <7 MB target. Not a defect.
2. Print 1,030,879 B slightly over decimal 1 MB (under 1 MiB):
   core-class size from JP font subsets + core images after q80 +
   font_dedup; print is not the shipped file (web 862,062 B is),
   far under any delivery limit. Not a defect.
3. Six box headings without Japanese gloss (head_dieppe_ex,
   head_chiffres, head_foot, head_sortir, head_comp6, head_3dates):
   acceptable. Glossed forms failed HEAD TOO WIDE / boxtitle in
   predecessor builds; W51 fr-ja precedent dropped the same class of
   gloss (LES CHIFFRES DU SPORT); boxtitle now 0 DEFECT, and the
   French heads are target-language furniture with Japanese
   explanation immediately below each box.
4. P4 gloss colon at line start (« un essai : ラグビーで5点 » wrap):
   non-defect, same class as core French colon wraps (core scan has
   6 such hits incl. identical French lines); French colon spacing
   typography, no content loss, occlusion/boxtitle clean.

Verdict: FINAL — zero issues in a complete independent round.
