# WEEKLY-KIT — A Lucerna VOL.5 · PT fan-out, reader DE · 2026-W48

Edition: `2026-w48-pt-de` (target pt, reader native de).
Issue week: Mon 2026-11-23 – Sun 2026-11-29. VOL.5.
Core: `production/2026-w48/core-pt/` (formally final; independent
proofread round 2 concluded one full round with zero problems).
Target-language text, numbers, facts and answer keys are FROZEN from
the core — only the explanation layer is rewritten in German.
Build: `hidden_files/w48/scratch-fanout-pt/` (transform.py +
tables_de.py + furniture.py + make_gates.py, W47 PT fan-out machinery).

## Deliverables (fix round 2 re-rendered 2026-11-17 ~09:51 UTC — see §9 fix round 2)

- Print PDF: `A-Lucerna-VOL5.pdf`, 13,543,677 bytes, 8 pages,
  sha256 `33b9af91769c153f70871cd024d9034db6d09563fb2d9592e8c05b2d32db5402`.
- Web PDF: `2026-w48-pt-de.web.pdf`, 1,122,813 bytes, 8 pages,
  47,226 text bytes, sha256 `226e19e9b3f2a0f8373ad6ccabdf41704378933074f5a87c856085d86c74bb5a`.
- Text: `2026-w48-pt-de.text.md`, 37,123 bytes, 536 lines,
  sha256 `595450bc7d9f2dbb567eb0a1e7efd2899355e1914574ad4524bd0923f386cf47`
  (unchanged by fix round 2 — the two D sentences are not in text.md).
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: German one-liner, no ASCII double quotes.
- SUPERSEDED fix round 2026-11-17 ~06:54 UTC: print 13,543,659 bytes
  sha256 `720578f9d3bfb5ac916f027c00558688240548ba75e2498d23235dcebab451b1`;
  web 1,122,787 bytes sha256
  `60ad8b141065cf6967b4ad21d01683a0a0de784f06ba1ca56ecf4cc8e5cd4d41`;
  text.md 37,123 bytes sha256 `595450bc7d9f2dbb567eb0a1e7efd2899355e1914574ad4524bd0923f386cf47`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: German one-liner, no ASCII double quotes.
- SUPERSEDED 2026-11-16 build (pre-fix): print 28,202,722 bytes
  sha256 `49a0ad2bf5c687f4eb5f590ef1620b6692bc33d49995399be62a7bc4c8a9ebed`;
  web 1,122,787 bytes sha256 `e7cb5be6ae478ed23d6fc5acd67a7615f82753a16554ee520e8fcf599d2a0848`;
  text.md 37,112 bytes sha256 `46a0a949e307a13a0f02f32a0500dd2361b65cfbb2055671161d9f698b39dea7`.
  Note: the new print PDF (13,543,659 B) is ~half the old one's size, but
  matches every sibling Latin edition (~13.5 MB); the old de print was the
  outlier. Text content verified identical-in-substance via check_final
  (words 8438/8438, multiset-diff 0) + pdftotext print/web diff 0 lines.

## Gate records (fix round 2 re-measured 2026-11-17; fix round records below)

- `run.py`: exit 0, TOTAL 150 (A2 48 / B1 71 / B2 31; by page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS).
- `gates.py`: **16/16 PASS** (16 `[PASS]` lines), FAILURES: none
  (P7-quote gate: all 8 quotes count 2×).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE (26 titles, 269 body lines).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent), **0 flags**.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline`: **8/8 SVGs byte-identical**; direct sha256 re-run
  check also 8/8 stable.
- `text.md`: NOT re-exported in fix round 2 — the two D sentences do not
  occur in text.md (it lists only the Portuguese stems + key letters);
  text SHA unchanged `595450bc7d9f…`. No textmd.py run, no "(" spacing
  change taken in.
- `check_final.py`: pages print=8 web=8, words print=8438 web=8438,
  **multiset-diff 0**; P8 answer-region min size **9.75pt**
  (197 spans, 1,461 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 47,226 bytes each; `-layout` 104,559 bytes
  each, **diff 0 lines**.
- P8 key lines verified in print + web PDF text layers (p. 8): "84. B —
  Die offiziellen Lösungen sind am 3. Arbeitstag / herausgekommen" and
  "115. B — Die offiziellen Lösungen sind am Mittwoch, 18. November, /
  herausgekommen" (each wraps to 2 lines); old "84. B … kommen" /
  "115. B … kommen" 0×. P7 gold quote 2 still past tense
  ("sind am Mittwoch, dem 18., herausgekommen") 1× in print + web p. 7.
  Note: sorted-line diff of the new print text vs the fix-round build
  shows exactly the 2 intended key lines changed + reflow blank lines
  in the P8 key columns (the longer "herausgekommen" lines rewrap);
  word count unchanged (8438).
- Render (fix round 2): lock acquired 09:49:40 UTC (943 MB available at
  grab, ≥500 MB gate) after one 5 s-poll window (~6 min; lock held by
  fanout-es-fix, then proof-core-zh-tw-r5; memory below the 500 MB gate
  for the first ~2 min); render.py rc 0, webpdf.py rc 0; lock released
  immediately after webpdf (rm owner.txt, then rmdir — verified: lock
  dir gone).
- Visual inspection of all 8 cards (fix-round-2 render, 2026-11-17
  ~09:52 UTC): contact sheet + P7 lower-half crop — no overflow, no
  collision, no missing image; P7 gold quote 2 reads "Die offiziellen
  Lösungen sind am Mittwoch, dem 18., herausgekommen. (Página 1)";
  readers' corner label reads "Schicken Sie Ihre Briefe ein!" (Sie),
  box complete with disclosure; footer "Seite 7 von 8".

### Fix round records (2026-11-17 ~06:54 UTC, superseded)

### 2026-11-16 records (pre-fix build, superseded)

- `transform.py`: CJK 0 in all build sources.
- `run.py`: exit 0, TOTAL 150 (A2 48 / B1 71 / B2 31; by page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS).
- `gates.py`: **16/16 PASS**, FAILURES: none.
- `boxtitle_check.py` (standing gate): **0 DEFECT**, 0 OBSERVE
  (26 titles, 269 body lines).
- `occlusion_audit.py`: selftest OK, **0 flags** (first run: 7 flags —
  6 on P7 quotes vs preview box + 1 on P2 day-box label; fixed by
  the shortenings in §9, re-run 0 flags).
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] — the E translation answers, verified:
  137 "Freitag, 27. November, ist Black Friday. — Siehe die
  Titelgeschichte auf Seite 1"; 138 "Brasilien hat mit 2:3 gegen
  Japan verloren. — perder para = verlieren gegen".
- `freeze.py baseline`: **8/8 SVGs byte-identical**; core integrity OK.
- `textmd.py`: 536 lines, remaining CJK 0, changed 51 of 536,
  question numbers 1–150 present, missing [].
- `check_final.py`: pages print=8 web=8, words print=8437 web=8437,
  **multiset-diff 0**; P8 answer-region min size **9.75pt**
  (196 spans, 1,461 words) — meets the ≥ 9.75pt floor.
- §1.1 scan: paper #fbfaf6 ×8 (1 per page); gold/brick-red/
  near-black 0; "double" 0; badge colours all three present
  (A2 #5c6e30 ×45 / B1 #46581f ×500 / B2 #37402f ×37); VOL.5 ×9,
  VOL.4 ×2 (both inside the P7 disclosure, allowed); fullwidth-space
  U+3000 ×122. The 3 CJK chars in the SVGs are the moth logo's
  `<title>Lucerna 三色蛾</title>` metadata on P1 — inherited from the
  core (core P1 has the identical title), not rendered text.
- SVG-text scan: CJK 0, no US-order dates, no colon-no-space,
  no double spaces, no English residue (the "was"/"for" hits are
  German "was" and the PT verb form "for").
- Render: lock acquired on the 1st try of the 3rd wait round
  (21:00:42 UTC, 1,823 MB available ≥ 1.2 GB gate); render.py rc 0;
  lock released 21:02:09 immediately after render. (Two earlier wait
  rounds: 1st killed by SIGTERM mid-wait; 2nd ran all 24 tries —
  lock acquired 9 times but available memory stayed 491–913 MB,
  never reaching the 1.2 GB gate.)
- Visual inspection of all 8 cards: no overflow, no collision,
  no missing image, no CJK residue. P7 quotes all clear of the
  preview box; P1 numbers-box title inside its cream box; P2
  day-box labels clear of the Atenção note.
- 150 keys checked one by one from the P8 SVG
  (`scratch-fanout-pt/de/p8-keys-de.txt`); full `.text.md` read
  (536 lines) — zero problems.

## §9 — Build fixes (all layout-driven, meaning-preserving)

### Fix round 2 2026-11-17 (independent proofread round 2, PROOF-REPORT.md D1+D2)
- **D1 (Q84.B tense):** `content56.py:202` + tables OVR
  `官方答案在第 3 个工作日公布`: "Die offiziellen Lösungen kommen am
  3. Arbeitstag heraus" → "**sind** am 3. Arbeitstag **herausgekommen**"
  (the Portuguese stem is past tense "saiu").
- **D2 (Q115.B tense):** `content8.py:20` + tables OVR
  `官方答案 11 月 18 日周三公布`: "Die offiziellen Lösungen kommen am
  Mittwoch, 18. November, heraus" → "**sind** am Mittwoch, 18. November,
  **herausgekommen**" (same sentence as P7 gold quote 2, already past
  tense — P8 must match). Both edits applied to the edition tables file
  and the scratch tables file. text.md untouched (neither sentence
  occurs in it). NOT changed (ruled legal): Q2/Q8/Q65 (stems themselves
  present-tense "sai"), the 2027-01-18 items, "Der Black Friday kommt
  aus den USA" and gold quote 8 "Weihnachten kommt mit dem Licht"
  (generic statements), and the "(" no-space artifact (13 places,
  deferred to a post-family unified re-export; textmd.py not touched).
  Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py
  16/16, freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138],
  occlusion 0 flags, boxtitle 0 DEFECT, check_final 8/8 +
  multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical.
  Work log: `hidden_files/w48/scratch-fanout-pt-fix2/FIX-LOG.md`.

### Fix round 2026-11-17 (independent proofread, PROOF-REPORT.md D1+D2)
- **D1 (P7 gold quote 2 tense):** `content7.py:121` + tables OVR
  `官方答案周三 18 日公布。`: "Die offiziellen Lösungen kommen am
  Mittwoch, dem 18., heraus." → "**sind** am Mittwoch, dem 18.,
  **herausgekommen**." (past tense — gabarito published Wed 18 Nov;
  clinic row "kamen am 18. November heraus" and quote 3 "Japan hat mit
  3:2 gewonnen" already past tense). text.md line 437 same change.
- **D2 (address Sie/ihr):** P7 readers' corner label `content7.py:104,110`
  + tables_de.py:332: "Schickt eure Briefe ein!" → "**Schicken Sie Ihre
  Briefe ein!**" (Sie, matching all E VOCÊ prompts). Label is 5 chars
  longer; P7 geometry re-verified: occlusion 0 flags, quotes clear of
  preview box, visual crop confirms the label fits the box. text.md
  line 413 same change.
- Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py
  16/16 (quotes still 2×), freeze 8/8, p8 150/150 + compare CLEAN
  keydiff=[137, 138], occlusion 0 flags, check_final 8/8 +
  multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical.
  Work log: `hidden_files/w48/scratch-fanout-pt-fix/FIX-LOG.md`.
  (Exercise-option strings "…kommen am Mittwoch, 18. November, heraus"
  in Q2/Q65/Q115 notes deliberately unchanged — P7-only D1 scope; see
  KIT "Accepted findings" below and FIX-LOG §1.)

Shared mechanism (transform.py, carries to the other 9 languages):
- Step 5b head-fit: any `f.head` whose advance exceeds CW steps
  down by 2 until it fits (floor 20). W48 de: AGORA VOCÊ head
  25→23 (W47 de precedent, hand-set 23).
- Step 5c box-title fit: numbers box takes the per-language proven
  `tsize` from furniture.py (W47 values; de 20, en 19); every other
  `f.box` title steps `tsize` down from 23 until its advance fits
  the box (CW − 18); the three `p.text` section titles (NESTA
  EDIÇÃO / EM POUCAS PALAVRAS / ERROS COMUNS) step down until the
  advance fits with a 12-unit margin (W47 precedents).
- Fullwidth-colon spacing: `：` → `': '` in the shared Latin
  punctuation map (en fix, carries to all Latin editions).

German tables (gen_tables_de.py → tables_de.py, SEG 274 / OVR 161):
- Numbers box: long gloss reverted to the W47 short gloss —
  "Die Woche in Zahlen" → "In Zahlen" (the long gloss spilled
  +166.5px past the cream box; boxtitle DEFECT).
- "本期目录" → "Diese Ausgabe" (W47 *edition* value; the W47
  scratch copy's "In dieser Ausgabe" spilled +24.1px — the one
  entry where scratch and edition tables differ).
- P7 label shortened 4→2 lines: "…Schickt eure Briefe an die
  Redaktion, und lest sie in der nächsten Ausgabe!" →
  "…Schickt eure Briefe ein!" (the "read them next issue" promise
  stays in the disclosure; disc-label.json LABEL.de updated to
  match exactly). Saves 58 units in the letters box.
- P7 err1 correction note 3→2 lines: "…sind am 18. November
  herausgekommen…" → "…kamen am 18. November heraus…".
  Saves 29.5 units in the ERROS box.
- P7 quote 8 translation 2→1 line: "Vergleichen Sie erst die
  Preise, bewahren Sie die Werbung auf und kaufen Sie dann in
  Ruhe." → "Vergleichen Sie Preise, bewahren Sie Werbung auf,
  kaufen Sie in Ruhe." (Sie-register kept; 724.5 units vs 867 colw).
  Together the three shortenings pull fy down ~87 units: the P7
  quotes had run into the preview box (last translation baseline
  2454 vs box top 2404; 6 occlusion flags), now all clear.
- P2 day-box label 3→2 lines: "Donnerstag: Amerikanischer
  Thanksgiving" → "Donnerstag: Thanksgiving" (the PT label already
  says "nos EUA"; the 3rd line overlapped the Atenção note by 5.6px).
- Verb-note OVRs (W47 de has only the singular `ele` forms):
  "empatar, Vergangenheit, eles-Form: empataram",
  "conferir, Futur, eles-Form: conferirão".
- "Die persönlichen Ergebnisse" unified for Q69/Q116 (the W47
  "Einzelergebnisse" in Q116's note replaced; Q69's wording kept).
- P1 36% box line shortened: "…die Abwesenheitsquote am zweiten
  Enem-Tag, 36 %" → "…die Abwesenheitsquote am 2. Tag, 36 %"
  (2 lines not 3 — the box missed fitting in col 1 by 3 units,
  slid to col 2 and overflowed P1 by 70).

Resulting title sizes (all verified in the render): numbers box
tsize=20; P2 "Die Merkregel" tsize=22; POUCAS "IN KÜRZE" 20pt;
P7 "Häufige Fehler" 22pt; NESTA "Diese Ausgabe" 24pt;
AGORA VOCÊ head 23pt.

## Accepted findings (not defects)

- "Rabatttag" (P1 subtitle, "Der größte Rabatttag des Jahres"):
  triple-t is correct German compounding (Rabatt + Tag).
- "am Mittwoch, 18. November" (P8 key 2) vs "am Mittwoch, dem 18."
  (P7 quote 2): both correct German; the P8 form carries the month,
  the quote form does not. No change.
- "Die offiziellen Lösungen kommen am Mittwoch, 18. November,
  heraus" (Q2/Q65/Q115 note) vs the P7 quote "…kommen am Mittwoch,
  dem 18., heraus": same fact, different sentence shapes. No change.
- Text.md §P7 header "A2 · A black friday" (lowercase) is verbatim
  from the core text.md — not a defect.
- The P6 head "O QUE O GABARITO DIZ, was die Lösungen sagen:" and
  the text.md "(…)" gloss joins follow the core's text.md format
  (gloss appended directly after the PT head, no space).

## Reproduction

```sh
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-pt-de
~/workspace/weekly-git/tools/venv/bin/python transform.py "$PWD" de
~/workspace/weekly-git/tools/venv/bin/python make_gates.py "$PWD" de
~/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150
~/workspace/weekly-git/tools/venv/bin/python gates.py         # expect 16/16
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/head_check.py <run.log>
cd ~/workspace/weekly-git && tools/venv/bin/python tools/boxtitle_check.py production/2026-w48/2026-w48-pt-de
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w48/2026-w48-pt-de/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w48/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w48/2026-w48-pt-de/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w48/2026-w48-pt-de/svg
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w48/2026-w48-pt-de --core-svg production/2026-w48/2026-w48-pt-de/svg --out <scratch>/de/freeze-de
# render (lock + ≥1.2 GB available first — see scratch-fanout-pt/de/wait_render_de.sh):
cd production/2026-w48/2026-w48-pt-de && ~/workspace/weekly-git/tools/venv/bin/python render.py
~/workspace/weekly-git/tools/venv/bin/python tools/webpdf.py svg 2026-w48-pt-de.web.pdf
```
