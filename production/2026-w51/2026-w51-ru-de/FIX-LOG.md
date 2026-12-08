# FIX-LOG — 2026-w51-ru-de (fan-out build, 2026-12-07)

Russian target text is frozen from core-ru (FINAL, round 3, 0 issues). Every
fix below touches only the German explanation layer (or is documented as
inherited from the core and left untouched). No commit, no push in this round.

## 1. HEAD TOO WIDE — P1 `СЕЙЧАС ВЫ` (first build, before first render)

- First `run.py` run (scratch build-copy): 1 HEAD TOO WIDE —
  `СЕЙЧАС ВЫ　JETZT SIND SIE DRAN`, 466.2 px vs column 422.5 px.
- Fix: `СЕЙЧАС ВЫ　JETZT SIE DRAN` (393.0 px). Applied in `map.json`, the
  edition `content12.py`, and the build-copy. Rebuild: **0 FLOW OVERFLOW /
  0 HEAD TOO WIDE**, TOTAL 150.

## 2. Gate fixes after the first render (5 fixes, German appends too long)

First render (pre-fix SVGs) failed three gates; all five fixes shorten only
German explanation text. Applied in `map.json` + edition sources +
build-copy; old strings verified 0 remaining. Rebuild + re-render green.

1. Occlusion EDGE — `О ЧЁМ ПИШУТ　WORÜBER MAN SCHREIBT` past page edge
   (ink to 2009.95) → `О ЧЁМ ПИШУТ　DIE PRESSE`.
2. Occlusion TEXTX + boxtitle — `НЕДЕЛЯ В ЦИФРАХ　DIE WOCHE IN ZAHLEN`
   (+132.4 px; overlapped `День`/`катания`) → `НЕДЕЛЯ В ЦИФРАХ　DIE WOCHE`
   (390.7 px ≤ 404.5 px avail).
3. Boxtitle — `В ЭТОМ НОМЕРЕ　IN DIESER AUSGABE` (+88.4 px) →
   `В ЭТОМ НОМЕРЕ　AUSGABE` (126.7 px ≤ 175.6 px avail; `DIESE AUSGABE` at
   210.5 px measured too long).
4. Boxtitle — `ЗА И ПРОТИВ　Dafür und dagegen` (+10.4 px) →
   `ЗА И ПРОТИВ　Dafür & dagegen` (194.3 px ≤ 211.6 px avail).
5. Spill — P2 word-card note `eine kostenlose Postkarte auf dem Manegenplatz`
   wrapped to 2 lines in the fixed-height 150 px box (8.76 px below box bottom;
   the core Russian note was 1 line) →
   `Gratis-Postkarte auf dem Manegenplatz` (350.5 px ≤ 378.5 px avail, 1 line
   at 19 pt).

After the fixes: occlusion **0 flags**, spill **0 SPILL** (35 boxes, 200
candidates), boxtitle 1 DEFECT + 1 OBSERVE — both inherited (see §3).

## 3. Inherited from the core — NOT fixed (Russian text frozen)

- Boxtitle P5 `[TITLE] DEFECT over=+40.3 px (right) 'КТО'` — the title
  `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`. Running `boxtitle_check.py` on core-ru
  directly reports the identical DEFECT at identical SVG coordinates
  (КТО runs at x=1735.0/1853.3, y=738.5 in both core and edition). The tool's
  `core=-78.0` baseline in the edition report is a baseline-matching miss.
  Visually the title fits its box on the rendered P5 card. Must not be
  changed (core text frozen). Reported as: 0 new defects; 1 inherited core
  defect.
- Boxtitle P1 `[BODY] OBSERVE over=+16.7 px (right) '2026 '` — same
  observation in the W50 ru-de build; in a core-only run it shows as DEFECT.
  Inherited from the core.

## 4. D2 watch — no code port needed (analysis + measurement)

- Code check: the ko core's D2 fix (trailing-space runs advance by unkerned
  width) is already subsumed in the ru template — ru `svglib.py` `_run_w()`
  measures every run as the sum of single-char advances (W47 second spacing
  fix), and `Page.text()` uses `_run_w` (ko's uses kerned `_pil().getlength()`).
  No D2 code change made.
- Measurement on the rendered print PDF (PyMuPDF char bboxes):
  - v1 scan: 24 inter-script (Cyrillic↔Latin) space chars, min width
    2.64 pt, **0 collapsed, 0 marginal**.
  - v2 scan: 4,882 space chars in the whole issue, min inter-ink gap across
    a space 2.26 pt — no collapsed space anywhere.
  - (A v2 branch that compared adjacent non-space char advance boxes was
    discarded: advance boxes touch by construction inside a word, so it is
    not a measurement. The space-char measurements above are the valid ones.)
- Visual: all 8 cards read in proofread round 1; every Russian/German
  junction (glosses, notes, P8 keys) shows a normal space. **0 D2 defects.**

## 5. Other build notes

- `_D5_READER = "latin"` set in the edition sources (map entry added).
- NOTE_RIGHT inserted into `bslib4.py`: P8 title
  `ОТВЕТЫ — nach Seiten: suchen Sie die Aufgabennummer` and right note
  `Zu jeder Aufgabe eine kurze Erläuterung　✓ = Aufsatz`, verbatim from
  W50 ru-de.
- Render driver bug fixed during the build: the driver's `ls` line named
  ru-en PDF files; corrected to ru-de names with sed (scratch only).
- Three-way check parser note (not a content fix): `three_way_check.py`
  splits printed key lines on the FIRST ` — `, so the three Umformulieren
  keys that themselves contain ` — ` (137, 138, 139) parse as truncated
  (`Корнев`, …). The printed P8 lines contain the full registry keys
  verbatim — verified by prefix match (`printed.startswith(registry key +
  " — ")` for all three), registry keys byte-identical to the core, and the
  notes follow the core's ` — ` separator style (`«чемпион» — победитель` →
  `«чемпион» — Sieger`; ru-en happened to use `=` in these notes, which is
  why its parser passed). No content changed; the parser assumption is the
  artifact. Recorded here and in WEEKLY-KIT.md §Gates.

## 6. Cascade fix — P6 palladium date (2026-12-07, core fix round 2 cascaded)

- Basis: core-ru fix round 2 (same error, same wording). The independent
  round-1 proofreader of this edition had already flagged it
  (`proofread-round1-independent.md`, Palladium date section, excluded from
  that round's verdict); the core's round-4 independent proofread is FINAL
  0 issues.
- Change (`content56.py:130`, P6 lead paragraph, last sentence only):
  - OLD: «Работа вышла 2 декабря в журнале Nature Communications.»
  - NEW: «О работе сообщили 2 декабря: она вышла в журнале Nature
    Communications 11 сентября.»
  - Verified before editing: line 130 held the OLD sentence; the other two
    «2 декабря» in the edition are correct and untouched
    (`content34.py:18` Nutcracker dates, `content34.py:119` Kornev's 50 m
    butterfly gold, 2 Dec). After the edit: old sentence 0× in
    `content56.py`, in `2026-w51-ru-de.text.md`, and in the print/web text
    layer.
- Why: paper DOI 10.1038/s41467-026-77431-1, published in Nature
  Communications 11 September 2026; 2 December 2026 is the Skoltech /
  phys.org press-announcement date (see core FIX-LOG.md fix round 2).
- Key-dependency check (before editing): no exercise stem, key, or note
  asserts the journal-publication date. P6 exercises use «искать»,
  «показывает», «рассказывает», «готовят», «быстрее», «геном», «тысяче»
  only; P7 golden quote «Нейросеть нашла палладий» is from the
  paragraph's earlier clause, unchanged; P8 keys contain no palladium
  date. No key changes.
- Untouched as instructed: `svglib.py` (D2 fix already in the ru
  template — see §4); P5 title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` stays
  24 pt (`content56.py:51`, same as core); no other target-layer content.
- Re-render + gates (2026-12-07, all in scratch
  `scratch-cascade-ru-de-dec07/`, `run.py` never in the edition dir):
  - `run.py`: 0 FLOW OVERFLOW / 0 HEAD TOO WIDE, TOTAL 150 (A2 41 / B1 84
    / B2 25; by page 10/18/18/18/18/18/12/38; model essay 86 words).
  - SVG diff vs shipped: only `p6-razbor.svg` differs
    (`ef512af34bf9e37b`, was `f4569db8d0ef3f11`); the other 7 are
    byte-identical. Text-node diff of p6 shows ONLY the palladium
    sentence reflow. New p6 installed; `freeze.py baseline` on the
    pre-fix sources reproduces the shipped SVGs 8/8.
  - `checks.py` (fan-out scratch copy, points at this edition dir):
    PASS (8 PAGELINEs, 0 FORBIDDEN).
  - `check_core.py`: GOLDEN 8, BAD 0, gloss fails 0, orphan line-starts
    [], same-baseline collisions 0; P8 SVG text chars 9404.
  - `p8.py extract`: noted set 150/150, rc=0. `p8.py compare` vs core P8:
    CLEAN, keydiff=[].
  - `occlusion_audit.py`: selftest OK, **0 flags** (core 0, NEW vs core 0).
  - `boxtitle_check.py`: 1 DEFECT + 1 OBSERVE, both inherited and
    identical to a core-only run — P5 `[TITLE] DEFECT over=+40.3 px
    'КТО'` and P1 `[BODY] observe over=+16.7 px '2026 '`. 0 new defects.
    Core-only run shows the same two as 2 DEFECT at the same values.
  - `spill_sweep.py`: **0 SPILL** (35 boxes, 199 candidates, 199 OBSERVE;
    was 200/200 pre-fix — one fewer candidate after the P6 reflow).
  - `dump_cjk.py`: only U+3000 separators.
  - Render: lock claimed 19:55:26Z (attempt 57; first driver instance was
    killed by a runtime restart ~19:40Z and restarted 19:41:04Z; the lock
    rotated through zh-tw-ru (stale, holder PID dead but <30 min old, so
    not cleared), ru-ko, zh-tw-de, en-ko — no other holder's lock
    touched), `render.py` rc=0, lock released 19:56:21Z; re-claimed
    19:56:21Z, `webpdf.py` rc=0, lock released 19:57:24Z. Memory
    available 1,334 MB at render start (≥500 MB gate met).
  - Cards: only `p6-razbor.png` differs (832,662 B, sha
    `d8f3d7afbebc`, was 828,266 B); the other 7 are byte-identical.
  - `pdftotext` print vs web: byte-identical, raw 59,804 B and layout
    111,411 B. Old sentence 0× in the text layer. New sentence verified
    by fragment grep (the sentence wraps in the text layer, so no
    whole-sentence grep): «О работе сообщили» 1×, «Communications 11
    сентября» 1×; P6 reads «О работе сообщили 2 декабря: она / вышла в
    журнале Nature / Communications 11 сентября.»
  - P8 last key baseline (rendered card, NOT flow cursor): key 119
    `119. A — 11. Januar`, SVG baseline 2547.28 px, card ink rows
    2538–2546, no keys-region ink below — inside the 2560 guide. (The
    Morozko caption baseline 2567.41 px is image-block furniture of the
    shipped design, P8 SVG byte-identical; see KIT §Measured
    quantification.)
  - Cards visually checked 1 by 1 (8/8): P6 new sentence intact over
    three lines, no overflow/overlap; P1–P5, P7, P8 clean (P4 Kornev
    «2 декабря» gold line intact; P5 Prostokvashino title visually fits
    its box).
  - Text export regenerated (`ru_textmd.py`): 65,449 B, 150 exercises,
    288 blocks; new sentence 1×, old 0×, TO-FILL 10 occurrences, 0
    «14 дуэтов» / «Морозко» leaks.
- WEEKLY-KIT.md updated: Deliverables print/web/text SHAs + sizes, cards
  total, core fingerprint (live re-hash — core now fix-round-2 values),
  header core SHA/status, P6 Contents date line («Nature Communications,
  published 11 Sep 2026 (announced 2 Dec 2026)»), p6 SVG hash, text.md
  size, spill + text-bytes + P8-baseline gate lines.
- No commits, no pushes. Core dir untouched (live re-hash matches the
  core's own fix-round-2 FIX-LOG values).

## Measured outputs (cascade fix)

- `Lucerna-VOL8-ru-de.pdf` (print): 19,709,573 B, sha256
  `bf4aa1d14f09acdd95102dfb2994b952403b70c1950d4e8a3648f4036e99f81f`
  (was 19,709,539 B,
  `3d3f4de2729361a6c3922813bf78855cdd437425a2404ec88e5c569dbb76343f`).
- `Lucerna-VOL8-ru-de.web.pdf`: 2,789,752 B, sha256
  `f1d4cde425d2a55cfc6c6d1a66becace9e0ebe2c7872390a2ea5a6b250f7b9ee`
  (was 2,789,686 B,
  `436117184ec88c5da9e47369311da9e607374f60a05857342f5c4fbd4deeb2fc`).
- `2026-w51-ru-de.text.md`: 65,449 B, sha256
  `d34cce035946a87aa4a8739547e78cfa42445c93d75df62cdc75127bcf1b30c0`
  (was 65,399 B,
  `32dc3656eefc489c95e3126b28fcb0ec6f70ae22a62a283402ac175778495fb8`).
