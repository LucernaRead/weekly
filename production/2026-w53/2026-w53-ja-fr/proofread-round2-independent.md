FINAL

# Proofread round 2 (independent) — W53 ja-fr VOL.10

Fresh skeptical full round per `brief-proofreader.md`: SOP read in
full; ja-fr WEEKLY-KIT + builder `proofread-round1.md` + core-ja
WEEKLY-KIT (frozen baseline, FINAL round 4) read. All visible text
read page by page (text.md + pdftotext of print PDF + 8 rendered
cards viewed 8/8); all 150 answers re-derived against
stems/articles/chart; dates/weekdays re-checked with `date -d`
Asia/Tokyo; mechanical gates re-run by me (below). No source file
modified, no git, nothing published; only this report written.
The 6 by-design TO-FILL bridges (byte-identical to core, none
filled or invented) do not by themselves make the verdict
NOT FINAL (core round-4 precedent); publication still requires
the post-event fill sweep + a full re-proofread, as both KITs state.

## Four SHA — verified exact

- `2026-w53-ja-fr.text.md` 37,629 B
  `20be5cfa28d92131cc018b88fc63ff8ed3b1921166dfac69db1f95845b3ac5f0` ✓
- `Lucerna-VOL10-ja-fr.pdf` 732,181 B
  `4f08525f696773ab2a781e821609f26786cf29f1ebbfec3827ccbee51f328cc3` ✓
- `Lucerna-VOL10-ja-fr.web.pdf` 1,393,679 B
  `d4ccd87ecc7c5b6e04328869fb617bad86bd5eb043910a83757d7756346a1d12` ✓
- `ABSTRACT.txt` 510 B
  `b7650b1c1827f8ab4a593b841ee054cea2d7e6dba79b8e1e6bf8e8281fb581f5` ✓

Core-ja four SHA also re-verified unchanged against its KIT
(text `17b32f17…0701` 37,106 B; print `bbc51212…ef8` 916,662 B;
web `9ca82918…719` 1,764,869 B; ABSTRACT `64f5c5a1…295` 302 B).

## Fan-out gates (re-run by me)

- freeze.py diff --strict-cjk: added CJK = 9 total (p1 +2, p2 +1,
  p3 +1, p5 +1, p6 +1, p8 +3), adjudicated one by one:
  7 × U+3000 ideographic space (French furniture separators in
  band/exercise heads) + 予測 quoted as the term in the P8 match
  answer note (143. a — 予測＝une prévision). Zero
  Simplified-Chinese characters added; Japanese body / stems /
  answer keys frozen against core-ja (removed CJK is the core's
  Chinese explanation layer, replaced by 414 added Latin strings,
  the French layer). STRICT-CJK exit 1 is solely these 9
  adjudicated additions.
- p8.py compare: CLEAN, 150/150 noted both sides, missing=[],
  extra=0, uncertain=[], keydiff=[137, 138, 139, 140] only —
  the P8 E-section translation keys, correctly re-aimed at French
  (137 l’aller de Hakone le 2 janvier; 138 premier soleil à Tokyo
  vers 6 h 50 le 1er janvier; 139 2027 année du Mouton; 140 JTB
  prévisions de voyage de fin d’année), each matching its P7
  golden-phrase translation.
- occlusion_audit.py (selftest OK): 0 flags, NEW vs core 0.
- boxtitle_check.py: 35 titles, 484 body lines, 0 DEFECT.
- spill_sweep.py: 35 boxes, 0 SPILL (109 OBSERVE, all
  neighbouring headings/credits, none same-flow).
- ja-core-checks.py: kinsoku visual-line-start hits [], golden
  PHRASE=1 each (8), TO-FILL=6, VOL.10=10, VOL.9=0.
- pdffonts print and web: Noto Serif/Sans CJK JP faces +
  Newsreader + UnifrakturMaguntia only — no SC face in either.
- pdftotext print vs web byte-identical, 51,874 B each (>0);
  8 pages both, 1462.5 × 2025 pt.
- CJK↔Latin junctions: gloss space runs present in SVG
  (measured 5.0 px at 20.5 px font, e.g. P1 往路␣l’aller);
  no glyph overlap or zero-width collapse on any card
  (occlusion TEXTX class silent); tight but consistent and
  legible at print size.

## Content checks

- Explanation layer fully French: P1 head 今すぐ練習
  Entraînez-vous (no 即学即练 / Chinese residue anywhere in
  print text — searched 练习/讲解/答案/核心/校对/SOP/W53/slug,
  all 0; only TO-FILL ×6 by design); furniture, captions'
  French lines, exercise-type labels (Compléter / Choix multiple
  / Associer / Former une phrase / Vrai ou faux ? / Traduire /
  Rédaction), À-vous boxes, P7 clinic/frame/reader-letter notes
  and all 150 answer notes in French. Retained Japanese is the
  frozen core text plus section names スポーツ　体育 /
  若者・エンタメ　青年 (Japanese kanji, core + W52 ja-fr
  precedent, KIT-noted).
- Pairing badge 日本語版 VOL.10 visible on P1 masthead; footer
  `Lucerna HEBDOMADAIRE JAPONAIS VOL.10 Texte en japonais
  Explications en français` and `Page {n} sur 8` on all 8 pages;
  level badges on every exercise and page bands.
- ABSTRACT.txt: French, single line, no ASCII double quote,
  names Lucerna / hebdomadaire japonais VOL.10 / A2 à B2 /
  150 exercices and real topics (Hakone 21 équipes 2–3 janvier,
  Kōhaku 18 décembre, cloche du 31 décembre, retours au pays,
  hatsumōde, premières ventes, argent du Nouvel An, année du
  Mouton, prévisions de voyage, furusato nōzei, demi-finales de
  rugby universitaire) — all present in the issue.
- Glosses article-level: every gloss headword occurs in its
  page's article/sidebar (P1 往路/復路/区間/予選会/大みそか;
  P2 帰省/指定席/参拝者/初売り/福袋/一般参賀; P3 曲目/司会/
  初出場/煩悩/僧侶/候補; P4 補欠/実業団/開幕/準々決勝/
  準決勝; P5 相場/目安/忌み数/貯金/使い道/推し; P6 予測/
  実績/寄附/決済/割合; P7 大みそか/初詣/お年玉/予測/実績/
  寄附) and the French renderings are accurate (までに deadline
  semantics as `au plus tard` in answer 97; frame gloss
  `veuillez faire… avant…` is the standard generic rendering).
- All 150 answers re-derived: numbering continuous 1–150
  (pages 10/18/18/18/18/18/12/38), keys match stems, articles
  and P6 chart (69.9/64.7/61.7/49.5/39.9, 1998 68.5);
  arithmetic checked (21+21=42; 16×21=336; 10+10+1=21;
  3,808+81=3,889万人 = 38,89 millions; 81万人 = 810 000;
  French decimal commas in notes). Match-answer trailing
  letters (25–28, 43–46, 141–144) repeat the key as in core —
  by design, not duplication error.
- Dates/weekdays via `date -d` Asia/Tokyo: Dec 18 Fri, 25 Fri,
  28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun,
  4 Mon, 5 Tue, 10 Sun, 11 Mon — every printed weekday agrees;
  9連休 Dec 26–Jan 3 = 9 days. Facts are the frozen core's
  (core FINAL round 4); French layer introduces no new fact.
- TO-FILL 6 printed exactly as core (P1 Hakone winners; P3
  Kohaku order/result; P3 Record Taisho winner; P4 Hakone
  overall/seed; P4 New Year Ekiden winner; P4 university rugby
  semi-finals), none pre-filled.
- 8 cards viewed: no overflow, overlap, footer intrusion or
  box-edge spill (incl. P3/P5 À-vous boxes and P1 word-of-week
  note fixed in builder round 1); images match captions
  (microphone/Kelly Sikkema, osechi/Ocdp, Kiyomizu-dera/HAGAT
  hOMSZE, Tokyo Tower/Syced, all CC0 credits printed);
  P8 answer area clears the footer, answer font 13.3 px.
- No internal-structure semantics in the printed issue beyond
  the by-design TO-FILL markers.

## Verdict

Zero issues found in this full independent round. FINAL
(publication still gated on the TO-FILL fill sweep + full
re-proofread after the events, per KIT).
