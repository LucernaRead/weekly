NOT FINAL

# Proofread round 2 — W53 fr-ja independent proofread (VOL.10)

Independent, skeptical, full-volume. No files changed except this report;
nothing published. Scratch (gate logs, QC crops, scratch-copy builds):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-fr-ja/`
(QC crops in `qc/`, no f-prefixed names). `run.py` was run only in the
scratch copy, never in the edition directory.

## Four SHA (recomputed, all match builder/KIT)

- text 50,604 B `ebfe0ff0da0c3eb1375127a2fb529d2e0ba97fd04cda36209682d9ff28119902`
- print 772,988 B `df79fcb91d9ea30e17842d489eabc6d7829618172d8ca0be86104e6c46c63323`
- web 756,402 B `e84c7b4654e9a0438c2e68eaf9bcfa0f515c7531b7557707182654d18a731814`
- ABSTRACT 484 B `6b1422dae44143ecaa5d28af9a500942c477351783f73687b070efc16241b45a`

## Issues (8)

1. **P8 answer note 104 — wrong tense label.**
   原文：`104. était （条件法：était）`
   应为：`（半過去：était）` (or `Si + 半過去`).
   证据：était is imparfait, not conditionnel. The edition itself says so:
   P7 box SI + CONDITIONNEL « Si + imparfait, puis conditionnel »; note 120
   `Si + 半過去 → 条件法`; note 131 `Si + 半過去`; note 107 correctly labels
   commenceraient 条件法. (Core note `conditionnel : était` inherited;
   still wrong on this reader surface.)
2. **P8 answer note 113 — mistranslated verb sense.**
   原文：`113. propose （現在形で「提案する」）`
   应为：`（現在形：propose）` or `「上映する」`.
   证据：stem is « Le cinéma (113)___ quatre films mercredi » — proposer un
   film is to show/offer it, not 提案する (propose/suggest). Core note only
   repeats the verb (« Propose, au présent »); the Japanese adds a wrong sense.
3. **P7 grammar point (99) — wrong week reference.**
   原文：`文法ポイント：単純未来形 — sera、来週の土曜日について。`
   应为：`今度の土曜日（1月2日）について`.
   证据：the sentence is « Le samedi 2 janvier, la circulation sera
   difficile »; 2 Jan is the Saturday of this issue week (28 Dec–3 Jan),
   verified `date -d`. 来週の土曜日 reads as 9 Jan. Core « samedi prochain »
   means the upcoming Saturday.
4. **P3 gloss — colon orphaned at line start (kinsoku).**
   原文 (P3 解説 box, last lines): `… une sortie` / `: 新作映画　une comédie : 笑える映画。`
   应为：wrap keeping `une sortie :` together (colon not line-initial).
   证据：card p3 + zoom crop `qc/p3-gloss.png`; my kinsoku scan of all 8
   pages found exactly this one line-start violation.
5. **P8 #150 key + writing instruction — points/model location misstated.**
   原文：`150. 自由問題 — 配点は作文の枠内に、モデルは隣の枠にあります（求められた点で採点されます）`;
   writing prompt ends `正解は一つではありません。モデル文は下記。`
   应为：e.g. `自由作文 — モデルは隣の枠にあります（課題の条件に沿って採点）`,
   and `モデル文は隣の枠にあります` in the prompt — or print actual points.
   证据：the H ÉCRITURE box contains only the French prompt + Japanese
   instruction, no 配点 anywhere on P8 (grep 配点/採点 hits only this key);
   the model is in the right-hand box on the same row, not 下記.
   `求められた点で採点されます` is also unnatural Japanese.
   (`正解は一つではありません。` itself is present and correct.)
6. **P2 ET VOUS note — unnatural collocation.**
   原文：`あなたの新年をフランス語で二文書き、読者の手紙（7ページ）に送ってください。`
   应为：`読者の手紙欄（7ページ）へ投稿してください`.
   证据：one sends a text to the column, not to the letters. (Same phrasing
   in W52 fr-ja; precedent does not make it natural.)
7. **Minor Japanese naturalness (3 spots).**
   - P6 calendar subtitle `予定のプログラムで、変わることがあります — 結果と混同しないでください。`
     → `予定表です。変更されることがあります — 結果と混同しないでください。`
   - P7 courrier comment `VOL.11では皆さんの本当の文章にコメントします。`
     → `皆さんの実際の投稿にコメントします`.
   - P2 exercise instruction `フランス語で日付を完成させなさい（曜日と数字に注意）。`
     — answers 11–14 are weekdays only, the number is already printed;
     `（曜日に注意）` is what the task asks.
8. **KIT/SYNC-LOG excerpt seed transcription (documentation only).**
   原文 (WEEKLY-KIT.md l.18–19, SYNC-LOG.md): seed quoted with
   `est un jour férié: le week-end`, while claiming the space before the
   colon is included.
   应为：`est un jour férié : le week-end`.
   证据：published fr donor excerpt and coordinator ledger both read
   `férié : le` (space before colon), as does the printed P1 text.
   exercises=150 confirmed. No reader-surface impact; insert copies the
   sibling excerpt.

## Adjudicated acceptable (with evidence)

- **French matching definitions a–d/e** (22–25, 49–52, 73–76, 85–88,
  140–144): core design, identical pattern in W52 fr-ja (5 sets, French
  definitions); the matching task is French-to-French, Japanese instruction
  line present each time. Acceptable.
- **French-only box titles** (LES MOTS DE LA GALETTE, GALETTE ET CINÉMA,
  LES CHIFFRES DU SPORT, LE RUGBY MODE D'EMPLOI, OÙ SORTIR CETTE SEMAINE,
  LES SORTIES DE JANVIER, EXPRIMER UNE OPINION, LE COMPARATIF EN POLITIQUE,
  TROIS DATES POUR COMPRENDRE, plus French core boxes LA SEMAINE EN
  CHIFFRES / LE SAVIEZ-VOUS / POUR OU CONTRE / LE DÉBAT etc.): core expl
  heads carry no reader suffix for these slots; W52 fr-ja shows the same
  French-only titles (LES MOTS DE LA FÊTE, LE RUGBY MODE D'EMPLOI, …).
  These are target-language reading matter, not explanation leftovers.
  The builder dropping the added Japanese suffix on LES MOTS DE LA GALETTE
  returns it to the core design. Acceptable.
- **Single-word Japanese subtitles** (LIRE LE CALENDRIER 読む,
  CLINIQUE DES ERREURS 間違い, LES MOTS 言葉, P8 文/ことば/会話/作文):
  gloss-fragment pattern used throughout. Acceptable.
- **Furniture vs W52 fr-ja VOL.9**: footer_left, page_line
  `{n}ページ（全{total}ページ）`, gloss_prefix `解説 — `, note_wrap full,
  badge フランス語テキスト　日本語の解説 — 日本語読者のための版 identical
  except VOL.9→VOL.10; フランス語週刊 present in masthead/footer. ✓
- **Gloss headwords** all occur in the body text (incl. un essai in the
  rugby box, une décision/prévu on P6). Explanation layer is Japanese
  throughout; remaining French is core text, headwords, stems, matching
  definitions and the box titles above. No French explanation residue.
- **ABSTRACT.txt**: single line, no ASCII double quotes, Japanese;
  facts match the issue (Thu Saint-Sylvestre, Fri 1 Jan holiday/three-day
  weekend, Champs-Élysées countdown, 46 % Dry January intention, galette
  before Épiphanie, Ligue 1/Top 14 restart, January games, 1 Jan changes,
  presidential polls); carries Le Lucerna VOL.10, フランス語, A2–B2,
  `今週の話題を素材にした150問の練習`, dates. ✓

## Gates (all re-run by me)

- freeze baseline: 8/8 core SVGs byte-identical, core integrity unchanged.
  freeze diff rc=0: added CJK 3,685 chars (Japanese layer, expected);
  added Latin 381 strings = run fragments at CJK boundaries, no new French
  core text. Content sources content12/34/56/7/8.py, bslib4.py, run.py,
  dump_reg.py cmp-identical to core; only expl.py/svglib.py/render.py differ.
- Scratch-copy run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  warnings; 8/8 produced SVGs byte-identical to shipped. Registry vs core:
  n/page/level/type identical 150/150, numbering continuous 1–150,
  levels A2 51/B1 76/B2 23, pages 10/15/18/18/17/18/12/42; key diff only
  #150 (issue 5 above), note diffs 142.
- All 150 keys re-checked against stems/articles/chart: correct (incl.
  25+21=46, poll gaps, comparative/agreement items); only the note
  wordings in issues 1–2 are wrong, no key is wrong.
- p8.py compare: CLEAN, noted 121/150 both, missing=[], extra_count=0,
  uncertain=[], keydiff=[150] (translated writing label — adjudicated,
  wording itself is issue 5).
- occlusion_audit: selftest OK, 0 flags. boxtitle_check: 46 titles,
  392 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep:
  33 boxes, 122 candidates, 0 SPILL / 122 OBSERVE.
- Seam scan (mine, both directions): 739 CJK↔Latin/digit run joins
  (Latin→CJK 392, CJK→Latin 347), 0 negative-gap flags. P8 all printed
  notes zoom-checked (`qc/p8-notes-left.png`, `qc/p8-notes-right.png`),
  P1/P3 gloss zooms: no overstrike. Kinsoku: 1 flag = issue 4.
- Fonts: SVG census Newsreader / Noto Sans CJK JP / Noto Serif CJK JP /
  UnifrakturMaguntia / DejaVu Sans — JP face only. pdffonts print+web:
  Noto Sans/Serif CJK jp only among CJK faces, no SC/TC/KR, all
  embedded/subset/ToUnicode. JP glyph forms correct on cards/zooms.
- pdfinfo both 8 pages, 1462.5×2025 pts. pdftotext print vs web
  byte-identical, 50,764 B each; TO-FILL 14 in each.
- TO-FILL: 14 markers / 11 items, same dates same order as core
  (31,30,27,30,28 Dec; 4,3,3,8,31 Dec/3,27,31 Dec/3 Jan sequence as core),
  none pre-written, no answer depends on them.
- Dates/weekdays `TZ='Europe/Paris' date -d`: 28 Dec Mon … 3 Jan Sun,
  4 Mon, 6 Wed, 9 Sat, 10 Sun, 15 Fri, 28 Thu, 1 Feb Mon, 2 Feb Tue,
  18 Apr Sun, 2 May Sun, 16/18/19/20/27 Dec Wed/Fri/Sat/Sun/Sun — all
  match print.
- 8 cards viewed in full: no overflow/overlap/footer intrusion; badge and
  footer pairing visible every page; images match captions/credits
  (Arc de Triomphe CC0, Serre Chevalier public domain, galette CC0,
  Lens–PSG Sept 2020 archive CC0, PSG crest visible in zoom).
- .text.md internal-semantics scan: serif/sans font-role lines, Newsreader,
  Noto, SOP, proofread, geometry, freeze, scratch, occlusion = 0 hits.
  Reader surface carries no internal semantics beyond the inherited
  TO-FILL markers.

Verdict: NOT FINAL — 8 issues above (3 substantive Japanese/grammar,
1 kinsoku, 1 false points/model statement, 1 collocation, 1 minor
naturalness batch, 1 KIT documentation transcription). All mechanical
gates pass; no answer key is wrong.
