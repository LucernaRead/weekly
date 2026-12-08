# Proofread round 2 (independent) — 2026-w51-ru-de, 2026-12-07

Independent round (SOP §8) by a fresh proofreader, on the CASCADE-FIXED
product: all 8 cards viewed in full, print + web PDFs, text export, and all
gates re-run from scratch. Nothing was taken on trust from the cascade agent
(`FIX-LOG.md` §6) or from round 1 — every number below is my own
measurement. `run.py` was run ONLY in the scratch copy, never in the edition
dir; the edition SVGs were re-hashed after every run and are unchanged.

Scratch:
`hidden_files/w51/scratch-proof-ru-de-r2-dec07/` (`build-copy/`,
`core-copy/`, `build-run.log`, `check-core.log`, `checks.log`,
`freeze-baseline.log`, `freeze-diff.json`, `adjudicate.log`,
`p8-extract.json`, `p8-compare.json`, `occlusion.log`, `boxtitle.log`,
`boxtitle-core.log`, `spill.log`, `print.txt`, `web.txt`,
`print-layout.txt`, `web-layout.txt`, `registry.json`,
`core-registry.json`, `dump-reg.log`, `cjk.log`).

## Artifacts (measured by me, 2026-12-07)

- Print PDF `Lucerna-VOL8-ru-de.pdf` — 19,709,573 B, 8 pages,
  SHA-256 `bf4aa1d14f09acdd95102dfb2994b952403b70c1950d4e8a3648f4036e99f81f` ✓
  (matches WEEKLY-KIT.md; the cascade's new value, not the pre-fix one)
- Web PDF `Lucerna-VOL8-ru-de.web.pdf` — 2,789,752 B (< 7 MB), 8 pages,
  SHA-256 `f1d4cde425d2a55cfc6c6d1a66becace9e0ebe2c7872390a2ea5a6b250f7b9ee` ✓
- Text `2026-w51-ru-de.text.md` — 65,449 B,
  SHA-256 `d34cce035946a87aa4a8739547e78cfa42445c93d75df62cdc75127bcf1b30c0` ✓
- `ABSTRACT.txt` — 364 B, single line, no ASCII double quotes,
  SHA-256 `240842d037650921eca1aea3d1ea6ff81575456ac55b7fee7d486ab90c285dfe` ✓
  (German practice framing; names the real topics, levels, 150 exercises)
- SVG hashes match WEEKLY-KIT.md §5 exactly (first 12 hex):
  p1 `cd7cb0e0476c`, p2 `69a33f0a0ced`, p3 `7efa3c95e975`, p4 `7fcc30d527f3`,
  p5 `51771dae0b79`, p6 `ef512af34bf9e37b` (cascade fix), p7 `832459465472`,
  p8 `85a4ad1ef73d`.
- Cards `cards/` P1–P8 PNG 1950×2700 each, 8,764 KB total.
- Core fingerprint re-hashed by me: core print
  `357c922b39951a4764acf2d756b82c8606f31021536616c9b2903e2b56af14f5`,
  core web `832283a1ccbddcd9294d2677c3c3d9b801984ed42cb21b75d4523feb05a44eeb`,
  core text `9702c3d5ef2a2db21c512e2b000b29066c5b05687db90a77bef16f135df8d0be` —
  all match the KIT; the cascade touched nothing in the core dir.

## Gates re-run (all in scratch; edition SVGs re-hashed after — unchanged)

- `run.py`: **TOTAL 150** (A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38; by type Ausfüllen 54 / Ankreuzen 55 /
  Zuordnen 20 / Sätze bilden 12 / Umschreiben 4 / Umformulieren 4 /
  Aufsatz 1), **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**. Model essay 86 words.
- `freeze.py baseline`: **8/8 SVGs byte-identical** (tool confirms
  "shipped core SVGs unchanged by the run"); my own `sha256sum -c`
  against pre-run hashes: 8/8 OK.
- `freeze.py diff` core vs edition + my own adjudication (the fan-out
  adjudicator re-run against MY fresh diff): removed 675 / added 349
  unique strings; **bad_removed = 0, bad_added = 0** — no body-text change.
  Added CJK 58 chars, all U+3000 ideographic spaces only (per-page
  `{'\\u3000': N}`; `dump_cjk.py` scan: 76 lines, all U+3000);
  added Latin 388 strings, all German explanation layer.
- `p8.py extract`: **150/150**. `p8.py compare --total 150` vs core:
  **CLEAN** (missing=[], extra_count=0, keydiff=[]).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent); **0 flags**.
- `boxtitle_check.py`: 1 DEFECT + 1 OBSERVE — both inherited from the
  core, verified by running the tool on core-ru directly AND by my own
  SVG-coordinate comparison (see §Boxtitle below). **0 new defects.**
- `spill_sweep.py`: **0 SPILL** (35 boxes, 199 candidates, 199 OBSERVE).
- `check_core.py`: GOLDEN 8, BAD 0, gloss fails 0, orphans [],
  same-baseline collisions 0, P8 SVG text chars 9404.
- `checks.py`: **CHECKS PASS** — footer 8, TO-FILL 10, forbidden strings 0
  (2026-w51 / W51 / cover / TODO), page lines 1 each.
- Print vs web text layer: plain extraction 59,804 B each and layout
  extraction 111,411 B each, **byte-identical** in both modes.
- P8 min font 9.75 pt (print-PDF spans on p. 8: min 9.75, max 34.50,
  965 spans; SOP §1.1 let-down ladder step 4).

## Cascade fix — P6 palladium date (fresh-checked, not trusted)

Fresh sources checked by me today, independently of the cascade agent
and of the core fix agent:

- Nature Communications article page for DOI
  10.1038/s41467-026-77431-1 ("Automatic recognition of Pd ions in
  high-resolution mass spectra…", Gurevich et al.):
  **"Published: 11 September 2026"** (Received 22 May 2025, Accepted
  24 Aug 2026). https://www.nature.com/articles/s41467-026-77431-1
- The 2 December date is the press-announcement date: phys.org story
  "AI spots palladium in chemical mixtures…" is dated
  **December 2, 2026** (Published 2026-12-02T13:00:04-05:00), same DOI,
  Skoltech + Zelinsky Institute.
  https://phys.org/news/2026-12-ai-palladium-chemical-mixtures-chemists.html

Verification in this edition:

- `content56.py:130` now reads, byte-identical to core-ru
  `content56.py:130`: «О работе сообщили 2 декабря: она вышла в журнале
  Nature Communications 11 сентября.» (diff of the sentence vs core:
  identical).
- Old sentence «Работа вышла 2 декабря…»: **0×** in `content56.py`,
  in `2026-w51-ru-de.text.md`, and in the print AND web text layers
  (plain + layout, 4 files). The only remaining occurrences in the
  edition dir are historical records of the old wording
  (`FIX-LOG.md` §6 and `proofread-round1-independent.md` palladium
  section) — not live content.
- New sentence in the text layer, verified by fragment grep (the
  sentence wraps across lines, so no whole-sentence grep):
  «О работе сообщили» 1×, «Communications 11 сентября» 1×, in both
  print and web. Layout dump P6 reads: «О работе сообщили 2 декабря:
  она / вышла в журнале Nature / Communications 11 сентября.»
- The other two "2 декабря" are correct and untouched:
  `content34.py:18` Nutcracker dates (19–22 декабря, Bolshoi /
  Stanislavsky / Kremlin / Mariinsky / Navka Arena) and
  `content34.py:119` Kornev's 50 m butterfly gold, 2 Dec (21.31 s,
  championship record — independently verified in round 1 against the
  Beijing short-course results).
- Key-dependency re-checked by me: no exercise stem, key, or note
  asserts the journal-publication date. P6 exercises use «искать»,
  «показывает», «рассказывает», «готовят», «быстрее», «геном»,
  «тысяче» only; the P7 golden quote «Нейросеть нашла палладий» is
  from the paragraph's earlier clause, unchanged; my fresh registry
  dump confirms no palladium date in any key. No key changes.
- P6 card viewed: the new sentence is intact over three lines, no
  overflow/overlap; only `p6-razbor.svg` differs from the pre-fix
  build (hash `ef512af34bf9e37b`), the other 7 SVGs byte-identical.

## P8 last baseline (measured on the rendered card, NOT flow cursor)

Measured from the SVG text elements and confirmed against the rendered
card pixels:

- Edition P8: 154 key text elements; the lowest key baseline is key 119
  `119. A — 11. Januar`, **y = 2547.28 px**, inside the 2560 guide
  (12.72 px margin). Next-lowest is key 40 at 2531.40 px. The flow
  cursor (2246 px) is not the measure.
- Card ink check (PIL, `p8-test.png` 1950×2700): keys-region ink rows
  end at 2547 (rows 2538–2547 = key 119 glyphs); the ink at rows
  2609–2623 is the footer band (footer baseline y=2624), not keys.
  On the card the last key line sits visibly clear of the footer rule.
- Core P8: lowest key baseline is key 117, y = 2533.78 px. The
  edition's last baseline is 13.50 px lower (German answer notes
  reflow the keys) and still inside the guide. No defect.
- The Morozko caption baseline **2567.41 px is NOT a key baseline
  and is NOT misreported**: the text elements at y=2567.41 are the
  image-block caption (`(Wikimedia Commons)`, `достояние`) — shipped
  design furniture of the P8 illustration. P8 SVG is byte-identical
  to the pre-cascade build (hash `85a4ad1ef73d`), so this furniture
  is unchanged by the cascade. The only text elements below the 2560
  guide on P8 are that caption line and the footer (y=2624).

## D2 watch (Cyrillic↔Latin junctions, rendered print PDF)

My own PyMuPDF scan of the rendered print PDF (rawdict char bboxes):

- 4,886 space chars overall; 24 inter-script space chars, min width
  **2.64 pt**, 0 zero-width; min inter-ink gap across a space
  **2.26 pt**, 0 zero-gap spaces. (Space count differs from round 1's
  4,882 by collection scope only; the minima reproduce exactly.)
- No glyph-touching, no collapsed space anywhere. **0 defects.**
  (Visual read of all 8 cards agrees: normal spacing at every
  Russian/German junction, including glosses, HINWEIS boxes and P8
  key notes.)

## Boxtitle — inherited core geometry, verified identical by shape

Ran `boxtitle_check.py` on core-ru directly, AND compared the SVG
text-element coordinates myself (the tool's "regression vs core"
line is not trusted):

- Core-only run: P1 `[BODY] DEFECT over=+16.7 px '2026 '`; P5
  `[TITLE] DEFECT over=+40.3 px 'КТО'` — byte-identical values to the
  edition.
- Edition run: P1 `[BODY] OBSERVE over=+16.7 px '2026 '`
  (tool labels it "inherited from core (+16.7px)"); P5 `[TITLE]
  DEFECT over=+40.3 px 'КТО'` (tool's "regression vs core
  (core −78.0 px)" is its baseline-matching miss).
- My own coordinate check: P5 `КТО` runs at x=1735.0 / 1853.3,
  y=738.5, 24 pt in BOTH core and edition; P1 `2026 ` runs at
  x=1757.8 y=92 and x=1829.7 y=1224 in BOTH. Identical ink, identical
  geometry — inherited, not a regression.
- Visually on the rendered cards both titles fit their boxes; the
  +40.3 px is ink past the cream box edge, not past the page or into
  another element. W50 ru-de precedent: the same P1 +16.7 px item was
  recorded there as 0 DEFECT / 1 OBSERVE (KIT line 194). Inherited
  core geometry, observed not fixed (Russian text frozen).
  **0 new defects.**

## Card-by-card visual read (all 8 cards viewed in full)

- **P1**: Masthead badge, banner `17 ДЕКАБРЯ — ДЕНЬ БОЛЬШОГО КИНО И
  БАЛЕТА!` (`ЧЕТВЕРГ, 17 ДЕКАБРЯ` — 17 Dec 2026 is a Thursday,
  `date -d` ✓), lead, numbers box, `КОРОТКО` (Пн 14 / Чт 17 / Вс 20
  Dec ✓), Red Square image + credit, quiz 7–10, footer +
  `Seite 1 von 8`. No overflow/overlap.
- **P2**: Word cards (incl. `Gratis-Postkarte auf dem Manegenplatz`,
  one line), HINWEIS boxes, `РОЖДЕСТВО: ДАТЫ`, `А ВЫ?` box, rink
  image + credit, exercises 11–28. `среда, 30 декабря` (Wed ✓),
  `понедельник, 11 января 2027` (Mon ✓). No issues.
- **P3**: HINWEIS boxes, `ГЛАВНОЕ – КОРОТКО`, `КАК ПРОВЕСТИ ВЕЧЕР`,
  exercises 29–46, TO-FILL ice-show reviews carried verbatim.
  `18 декабря, в пятницу` (Fri ✓). No issues.
- **P4**: Cup/KHL tables, weekday abbreviations all consistent
  (Чт 10.12 / Пт 11.12 / Сб 12.12 / Вс 13.12 / Вт 15.12 / Ср 16.12 /
  Чт 17.12 ✓), HINWEIS box, exercises 47–64, TO-FILL scores verbatim.
  Kornev `2 декабря — 50 метров баттерфляем (21,31 секунды, рекорд
  чемпионатов)` intact. No issues.
- **P5**: `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` (see Boxtitle — visually
  fits its box), HINWEIS boxes, `КИНО 17 ДЕКАБРЯ`,
  `ИГРЫ И «АЛИСА»`, exercises 65–82. Ex. 71 `«Дюна» – это __.` —
  key `трилогия` unchanged (registry, print and text.md all agree;
  German note `drei Filme` is the explanation layer).
  `В четверг, 17 декабря` (Thu ✓). No issues.
- **P6**: `ЗА И ПРОТИВ Dafür & dagegen`, HINWEIS box, calendar
  14 пн–20 вс (Mon–Sun ✓), practice-data chart labelled as editorial
  practice data (`Dies ist eine Übungsumfrage der Redaktion – keine
  echte Statistik.`), exercises 83–100. New palladium sentence intact
  over three lines (see §Cascade fix). No issues.
- **P7**: `ОШИБКИ FEHLERKLINIK` (German notes grammatically correct:
  `Daten stehen im Genitiv`, `«На каток» – wohin? «На катке» – wo?`,
  `«На коньках», nicht «на коньки».`, `«Чемпионат» ist das Subjekt …`),
  `СЛОВО DAS WORT DER WOCHE` (`Metel kommt vom Verb «мести»
  (kehren): Der Schnee fegt wie mit einem Besen.` — correct),
  `ПИСЬМА ЧИТАТЕЛЕЙ` (editor's examples + German disclosure, carried
  over — see below), `ФРАЗЫ НЕДЕЛИ` — all 8 phrases verbatim from
  this issue's articles (checked against P1/P2/P3/P4/P5/P6),
  `СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.9)`, Pushkin image + credit, exercises
  101–112. No issues.
- **P8**: All 150 keys present in four columns; model essay 86 words,
  byte-identical to the core (see below); Morozko image + Bilibin
  caption bottom-right, no overlap with the keys; footer +
  `Seite 8 von 8`. Last key 119 clear of the footer rule. No issues.

## Cross-checks

- **Weekdays** (`date -d`, Europe/Berlin): 10 Dec Thu, 11 Dec Fri,
  12 Dec Sat, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed,
  17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 30 Dec Wed,
  11 Jan 2027 Mon — every pairing in the edition is consistent.
- **TO-FILL ×10**: 10 occurrences in the print text layer, 10 in
  `2026-w51-ru-de.text.md`, 10 in the core text — identical as a
  multiset. All unfilled placeholders; the three bare
  `[TO-FILL: счёт]` table cells are verbatim from the core.
- **150 keys, three-way** (my own registry dumps, fresh from the
  sources): registry vs core — only #150 differs, the Aufsatz label
  legitimately translated (`(Offene Aufgabe; Mustertext unten)` vs
  `(открытое задание, образец ниже)`); ex. 71 key `трилогия`
  unchanged. All 150 registry keys appear in the print text layer
  except the #150 label itself (by design — the printed line uses
  the German label); `p8.py compare` vs core is CLEAN with
  keydiff=[]. Keys 137/138/139: the printed P8 lines contain the full
  registry keys verbatim (`printed.startswith(registry key + " — ")`
  True for all three) — the three-way parser's split on the first
  ` — ` is the artifact, not a content defect. Text.md answers
  appendix: numbers 1–150, none missing.
- **F-MAIL / reader letters**: editor's examples verbatim from the core
  (`«Я катаюсь на коньках на ВДНХ!» — А. (пример от редакции)`,
  `«Я играю в GTA VI и спрашиваю у «Алисы» рецепт борща.» — Б. (пример
  от редакции)`); disclosure faithfully translated — core Russian
  `Настоящих писем не поступило: здесь примеры от редакции. Обещание —
  на VOL.9.` → edition German `Es sind keine echten Briefe
  eingegangen — das hier sind Beispiele der Redaktion. Das Versprechen
  gilt für VOL.9.` No invented reader letter.
- **German footer + `Seite N von 8`** on all 8 pages (each exactly
  once in the print text layer).
- **Model essay** line 706 of the text export is byte-identical to the
  core (SHA-256 `c7709a59afcb668d833cc9622129c53011f59ea502ba951d7a3139fb0bdd23eb`
  in both files; 86 words + the `Образец:` label token).
- **No internal labels** on any reader-facing page: `W51`,
  `2026-w51`, `ru-de`, `SOP`, `proofread`, `FIX-LOG`, `TODO`, `cover`,
  `lorem`, `PLACEHOLDER` — 0 occurrences each in the print text layer.
- **German explanation layer spot-checked** (glosses, instructions, P8
  key notes): correct German throughout; every gloss headword occurs
  in the article text (`check_core.py` gloss fails 0).
- **W50 ru-de reference**: same inherited P1 +16.7 px boxtitle item
  recorded there as 0 DEFECT / 1 OBSERVE; same P8 Morozko furniture
  pattern (keys end y=2246, image drawn below). No divergence from
  the W50 precedent.
- **Fresh fact spot-checks** (re-verified, not carried over): Kornev
  50 m butterfly 21.31 on 2 Dec / 100 m freestyle 44.66 on 3 Dec /
  100 m medley 49.96; Ovechkin goal 5 Dec in Calgary, 1600th NHL
  game; Dune world release 18 Dec vs Russian 17 Dec; Nutcracker
  Bolshoi from 17 Dec, Grigorovich 1966, tickets 5,000–50,000;
  palladium science 10 nmol/L ≈ 1 g per 1,000 t of water (Pd
  ~106 g/mol: 10 nmol/L ≈ 1.06 µg/L ≈ 1 g / ~1,000 t) — all
  consistent with the edition text.

## Issues

None.

**Verdict: FINAL — 0 issues.**
