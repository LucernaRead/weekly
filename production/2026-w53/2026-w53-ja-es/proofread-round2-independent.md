FINAL

# Proofread round 2 (independent) — W53 ja-es VOL.10

Fresh skeptical full round per `brief-proofreader.md`: SOP read in
full; ja-es KIT + builder round 1 + core-ja KIT (FINAL,
proofread-round4-independent) read. All visible text read page by
page (text.md + 8 rendered cards viewed 8/8); all 150 answers
re-derived against stems/articles/chart (registry dumped from
scratch copies of both edition and core, never run in the edition
dir; rebuilt SVGs byte-identical 8/8 to shipped SVGs); mechanical
gates re-run by me. No file modified except this report; nothing
published, no git. Per dispatch, the 6 by-design TO-FILL bridges
do not by themselves make the verdict NOT FINAL; publication still
requires the post-event fill sweep + a full re-proofread.

## Four SHA-256 recomputed — all match dispatch/KIT exactly

- text `2026-w53-ja-es.text.md` 37,301 B
  `4f52d1c06ac5302b939ed8640dba3dac8d9d427b657b2466cd0c934448c5ddeb`
- print `Lucerna-VOL10-JA-ES.pdf` 734,287 B
  `7ce446a758b1457ae448b9aeb9d557d9c27b5a7972110dda80b5c39d139c7240`
- web `Lucerna-VOL10-JA-ES-web.pdf` 1,393,544 B
  `8cd15021b6001a70633bd82795dc3ee8c7f3c7eb974a4ae8656a1385ce277268`
- `ABSTRACT.txt` 352 B
  `9d417c330064b80447e1ad206b94f2ed90be8e46a34e1406fc36cf8f9103e39c`

## Fan-out gates (re-run by me)

- freeze.py diff --strict-cjk RC=0: TOTAL added CJK characters 0
  (per page 0/0/0/0/0/0/0/0). Japanese body/stems/keys frozen vs
  core-ja; text.md diff vs core shows only explanation-layer and
  furniture replacements.
- p8.py compare RC=0: CLEAN, 150/150 noted both sides,
  missing=[], extra_count=0, keydiff=[137,138,139,140] — only the
  four Spanish translation keys. Registry key comparison confirms
  the same (plus 150 open-writing label, Spanish vs Chinese).
- occlusion_audit.py RC=0: selftest OK, 0 flags, NEW vs core 0.
  No CJK↔Latin overlap/collapse seen on the 8 cards.
- boxtitle_check.py: 35 titles, 477 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- pdffonts (print + web): Noto Sans/Serif CJK JP faces only +
  Newsreader + UnifrakturMaguntia; no SC face. Both PDFs 8 pages,
  1462.5×2025 pt; print 734,287 B < 1 MB.
- pdftotext print vs web byte-identical, 50,628 B each.
- ja-core-checks.py: golden PHRASE=1 each ×8, kinsoku hits [],
  TO-FILL 6, VOL.10 count 10, VOL.9 count 0.
- Scratch rebuild: TOTAL 150, zero overflow warnings; by page
  P1 10 / P2–P6 18 each / P7 12 / P8 38; A2 48 / B1 75 / B2 27;
  writing model 150 chars vs 150–200 prompt.

## Content verified clean

- Answers 150/150 re-derived, all keys correct, incl. match sets
  P2 25–28 c/d/a/b, P3 43–46 c/d/a/b, P8 141–144 d/c/a/b; chart
  fills 88–93 (69.9/64.7/61.7/49.5/39.9/68.5); weekday cloze
  113–120; dialogue 145–149. Numbering continuous 1–150; level
  badges present per item; P1 contents page/level listing matches.
- Arithmetic: 21×16=336; 21+21=42; JTB 3,808+81=3,889万；
  otoshidama bands and 24,039 average as printed.
- Dates/weekdays re-checked `date -d` Asia/Tokyo: Dec 28 Mon,
  29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu,
  10 Sun, 11 Mon — all agree with print (incl. Dec 18 Fri,
  Dec 27 Sun in text).
- Explanation layer fully Spanish: glosses, band subtitles,
  exercise-type labels, P7 clinic/frame/reader-letter note, golden
  phrases with página refs, P8 answer notes, footer
  (Texto en japonés / Explicaciones en español / Página N de 8 on
  all 8 pages). No Chinese explanation residue (remaining CJK is
  the frozen Japanese core; 与 is the shared kanji). No internal
  semantics (SOP/proofread/scratch/占位/校对/内部: 0 in SVG text).
- Glosses article-level: every gloss headword occurs in the same
  page's article (P1 往路/復路/区間/予選会/大みそか; P2 帰省/指定席/
  参拝者/初売り/福袋/一般参賀; P3 曲目/司会/初出場/煩悩/僧侶/候補;
  P4 補欠/実業団/開幕/準々決勝/準決勝; P5 相場/目安/忌み数/貯金/
  使い道/推し; P6 予測/実績/寄附/決済/割合; P7 as printed).
  Spanish gloss senses correct (参拝者 fieles, 相場 cantidad
  habitual, 実業団 equipo de empresa, etc.).
- ABSTRACT.txt: single Spanish line, no ASCII double quotes,
  contains Lucerna / Semanario Japonés VOL.10 / A2 a B2 /
  150 ejercicios / aprende japonés and real topic names
  (Hakone Ekiden, Kōhaku, hatsumōde, otoshidama, furusato nōzei).
- TO-FILL 6 preserved verbatim as core (P1×1, P3×2, P4×3),
  matching the KIT list item for item; none filled or pre-written.
- Images/captions/credits match (microphone Kelly Sikkema,
  osechi Ocdp, Kiyomizu HAGAT hOMSZE, Tokyo Tower Syced, all CC0);
  chart bars match printed percentages; no overflow, footer
  intrusion or clipped Spanish diacritics (á é í ó ú ñ ¡ ¿ ō) on
  any of the 8 cards.

Problems: 0.
