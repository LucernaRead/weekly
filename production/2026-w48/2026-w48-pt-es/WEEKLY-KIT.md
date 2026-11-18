# WEEKLY-KIT — A Lucerna VOL.5 · PT fan-out, reader ES · 2026-W48

Edition: `2026-w48-pt-es` (target pt, reader native es).
Issue week: Mon 2026-11-23 – Sun 2026-11-29. VOL.5.
Core: `production/2026-w48/core-pt/` (formally final; independent
proofread round 2 concluded one full round with zero problems).
Target-language text, numbers, facts and answer keys are FROZEN from
the core — only the explanation layer is rewritten in Spanish.
Build: `hidden_files/w48/scratch-fanout-pt/` (transform.py +
tables_es.py + furniture.py + make_gates.py, W47 PT fan-out machinery).

## Deliverables (built + rendered 2026-11-17)

- Print PDF: `A-Lucerna-VOL5.pdf`, 13,539,034 bytes, 8 pages,
  sha256 `b08cc2fefb89aaf0f9c177b4e03e927cda08537e1f75bdb38c315d36776be674`.
- Web PDF: `2026-w48-pt-es.web.pdf`, 1,118,147 bytes, 8 pages,
  46,383 text bytes, sha256 `5786581a481d70ce2bcdd40020338647faa30aeacf6e7c60f7c99cd5be8e3a00`.
- Text: `2026-w48-pt-es.text.md`, 36,808 bytes, 536 lines,
  sha256 `0da7fa439b8f9ea49430f33d658af30457d5dea5039cfc38a7629264aab6a599`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: Spanish one-liner, no ASCII double quotes.

## Gate records (all measured 2026-11-17)

- `transform.py`: CJK 0 in all build sources (40 MISSING OVR warnings,
  all W47-only literals — Zumbi/Black Consciousness Day, W47 verb
  notes, VOL.3 disclosure, W47 bridges — expected, same as en/de/fr).
- `run.py`: exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS, 0 defects).
- `gates.py`: **16/16 PASS**, FAILURES: none.
- `boxtitle_check.py` (standing gate): **0 DEFECT, 0 OBSERVE**
  (26 titles, 261 body lines).
- `occlusion_audit.py`: selftest OK, **0 flags** on the first run
  (label shortened proactively, see §9 — no rebuild needed).
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] — the E translation answers, verified:
  137 "El viernes 27 de noviembre es el Black Friday. — Ver el
  titular de la página 1"; 138 "Brasil perdió 2–3 contra Japón. —
  perder para = perder contra".
- `freeze.py baseline`: **8/8 SVGs byte-identical**; core integrity OK.
- `textmd.py`: 536 lines, remaining CJK 0, changed 51 of 536,
  question numbers 1–150 present, missing [].
- `check_final.py`: pages print=8 web=8, words print=8593 web=8593,
  **multiset-diff 0**; P8 answer-region min size **9.75pt**
  (179 spans, 1,597 words) — meets the ≥ 9.75pt floor.
- §1.1 scan: paper #fbfaf6 ×8 (1 per page); gold/brick-red/
  near-black 0; "double" 0; badge colours all three present
  (A2 #5c6e30 ×45 / B1 #46581f ×500 / B2 #37402f ×37); VOL.5 ×9,
  VOL.4 ×2 (both inside the P7 disclosure, allowed); fullwidth-space
  U+3000 ×122. The 3 CJK chars in the SVGs are the moth logo's
  `<title>Lucerna 三色蛾</title>` metadata on P1 — inherited from the
  core (core P1 has the identical title), not rendered text.
- SVG-text scan: CJK 1 line (moth logo title only), no US-order
  dates, no colon-no-space, no double spaces, no English residue.
- Render: lock acquired on try 9 of the wait round (01:02:29 UTC
  2026-11-17, **900 MB available** — new ≥500 MB gate, coordinator
  rule 2026-11-16 22:21 UTC); render.py rc 0 at 01:03:04; lock
  released 01:03:04 immediately after render via the two-step release
  (rm owner.txt, then rmdir — verified: lock dir gone). webpdf rc 0
  at 01:03:22. (Wait history: fanout-en-pt 00:44–00:53,
  fanout-zh-cn-nl 00:53–00:57, ko-fanout-fix 00:57–01:02.)
- Visual inspection of all 8 cards (rendered pages, 2026-11-17
  ~01:04 UTC): no overflow, no collision, no missing image, no CJK
  residue. P1 numbers-box title "En cifras" inside its cream box;
  NESTA "En este número" fits; POUCAS "EN BREVE" fits; P7 "Errores"
  fits; P7 quotes all clear of the preview box (last translation
  baseline 2349.2, ~55 units clear); P2 day-box labels clear of the
  Atenção note (all 2 lines: "Jueves: Acción de Gracias" etc.); P7
  letters box shows the shortened label + ES disclosure verbatim; P8
  answer key dense but complete, model text note (99 palabras) +
  stadium photo present.
- 150 keys checked one by one from the P8 SVG
  (`scratch-fanout-pt/es/p8-keys-es.txt`); full `.text.md` read
  (536 lines) — zero problems.

## §9 — Build fixes (all layout-driven, meaning-preserving)

Shared mechanism (transform.py, carries to the other languages):
- Step 5b head-fit: any `f.head` whose advance exceeds CW steps
  down by 2 until it fits (floor 20).
- Step 5c box-title fit: numbers box takes the per-language proven
  `tsize` from furniture.py (W47 values; es 20); every other
  `f.box` title steps `tsize` down from 23 until its advance fits
  the box (CW − 18); the three `p.text` section titles (NESTA
  EDIÇÃO / EM POUCAS PALAVRAS / ERROS COMUNS) step down until the
  advance fits with a 12-unit margin (W47 precedents).
- Fullwidth-colon spacing: `：` → `': '` in the shared Latin
  punctuation map (verified 0 occurrences of `:` followed directly
  by a letter, clock times excepted).

Spanish tables (gen_tables_es.py → tables_es.py, SEG 275 / OVR 159):
- Base: W47 pt-es edition-dir tables_es.py verbatim + W48 NEW_SEG
  (53) + NEW_OVR (89 + 15 verb-note OVRs). No SEG/OVR OVERRIDE
  collisions with the W47 base.
- "官方答案" -> "la clave oficial" ("la clave" is W47 es for
  标准答案). Bare "官方答案" deliberately NOT a SEG — all W48
  occurrences are covered by whole-literal OVRs or by W47 es base
  fragments ("是到官方答案为止的工作日天数", "官方答案详解",
  "客观题官方答案", whole-literal OVR "错：官方答案由 Inep 公布，
  不是培训机构", whole-literal SEG "对：非官方答案只用来估计表现").
  OVR applies as substring replacement, longest-first, before SEG
  (transform.py step 4) — so the bare OVR "官方答案由 Inep 公布"
  and the longer W47 whole-literal OVRs coexist without conflict.
- "错：" is NOT in the W47 es base, so it is added as NEW_SEG
  ("Falso: "); "对：" -> "Verdadero: " is already W47 es SEG.
  The only 错： literal is covered by the W47 whole-literal OVR.
- "现在时" -> "presente", "过去时" -> "pretérito" added as NEW_SEG
  (W47 es base has only the colon forms: "现在时：" -> "presente: ",
  "过去时：" -> "pasado: ", "过去时复数：" -> "pasado, plural: " —
  the colon forms win longest-first where they apply, e.g. P8 key 64
  "foram — ser pasado, plural: foram"; verified by direct
  replication of the transform on the literal).
- Verb-note OVRs (15): SEG composition would produce malformed
  "ele forma" without commas; e.g. "comparar, presente, forma de
  você: compara" (W47 es comma style; "forma de ellos" for eles,
  cf. W47 "formar, pretérito, forma de ellos: formaram").
- Instructions in tú ("Escribe dos frases y envíalas", W47 es
  precedent); the P7 label keeps its own vosotros form ("Enviad",
  W47 label register).
- "博卡青年" via OVR "Boca Juniors" (W47 SEG "青年" -> "Juventud"
  would corrupt it); "官方答案由 Inep 公布" OVR; "等待结束了。"
  OVR "La espera ha terminado."; "周四 美国感恩节" shortened to
  "Jueves: Acción de Gracias" (2 lines; the PT label already says
  "nos EUA" — de precedent: a 3-line day-box label overlaps the
  Atenção note).

P7 label shortened PROACTIVELY (de/fr precedent, same defect class):
- LABEL.es was 3 sentences ("...Enviad vuestras cartas a la
  redacción, y las veréis en el próximo número.") — de and fr both
  needed the same shortening after occlusion flagged their P7 quotes,
  and Spanish is as long as French. Shortened before the first build
  to "Ejemplo de la redacción — no es una carta real. Enviad
  vuestras cartas a la redacción!" (first sentence unchanged so
  furniture `label_nospace` is unchanged; the "see them next issue"
  promise stays in the disclosure). disc-label.json LABEL.es updated
  to match exactly. **FIX 2026-11-17:** the space before `!` was
  French-style spacing, non-standard in Spanish — removed, see §10
  (same defect class as the pt-it label, already fixed).
- Result: occlusion 0 flags on the FIRST run; P7 col3 ends 1956.5
  (identical to fr's fixed build), last translation baseline 2349.2
  (~55 units clear of the preview box). No rebuild needed.

Resulting title sizes (all verified in the render): numbers box
"En cifras" tsize=20; NESTA "En este número" 24pt; POUCAS "EN BREVE"
22pt; P7 "Errores" 22pt.

## Accepted findings (not defects)

- Option flow wrapping is not a defect (whole-week ruling).
- No first-character drop cap is not a defect (whole-week ruling).
- P8 question font follows the core value, do not "align" it
  (whole-week ruling).
- Text.md §P7 header "A2 · A black friday" (lowercase) is verbatim
  from the core text.md — not a defect.
- P6 head gloss joins follow the core's text.md format.
- Text.md Q139 uses "salen" (furniture textmd_extra) and P8 Q139 uses
  "salen" (OVR) — consistent in es (unlike fr's sortent/paraissent
  split). Q140 "tiene" consistent in both places.
- P8 key 116 "Las notas individuales se publican en enero de 2027"
  (W47 es base) vs keys 69/88/139 "Los resultados individuales
  salen el 18 de enero de 2027" (W48 OVR) — same class as de's
  "individuellen"/"persönlichen" split; both correct Spanish.
- P8 key 64 "foram — ser pasado, plural: foram" and keys 96/105/106/
  107 "pasado" forms come from the W47 es colon-form SEG
  ("过去时：" -> "pasado: ") vs bare "过去时" -> "pretérito" in the
  verb-note OVRs; both correct Spanish, W47 base value stands.
- Spanish dates are day-month order ("el 27 de noviembre") — no
  US-order trap for es.
- "o título" glossed as "título" (identical spelling) and "pesar"
  glossed as "sopesar" follow the W47 es note pattern.

## Reproduction

```sh
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-pt-es
~/workspace/weekly-git/tools/venv/bin/python transform.py "$PWD" es
~/workspace/weekly-git/tools/venv/bin/python make_gates.py "$PWD" es
~/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150
~/workspace/weekly-git/tools/venv/bin/python gates.py         # expect 16/16
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/head_check.py <run.log>
cd ~/workspace/weekly-git && tools/venv/bin/python tools/boxtitle_check.py production/2026-w48/2026-w48-pt-es
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w48/2026-w48-pt-es/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w48/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w48/2026-w48-pt-es/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w48/2026-w48-pt-es/svg
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w48/2026-w48-pt-es --core-svg production/2026-w48/2026-w48-pt-es/svg --out <scratch>/es/freeze-es
# render (lock + ≥500 MB available first — see scratch-fanout-pt/es/wait_render_es.sh):
cd production/2026-w48/2026-w48-pt-es && ~/workspace/weekly-git/tools/venv/bin/python render.py
~/workspace/weekly-git/tools/venv/bin/python tools/webpdf.py svg 2026-w48-pt-es.web.pdf
```

## §10 — 返修记录（pt-es 标签 " !" 间距，2026-11-17）

Defect (same class as the pt-it label, already fixed): P7 readers'-letters
label carried French-style spacing, `a la redacción !` — non-standard in
Spanish. Fix: `redacción !` → `redacción!`, one label string only.

Source fix (it precedent — fix the generator + canonical label, rebuild):
- `hidden_files/w48/scratch-fanout-pt/gen_tables_es.py` NEW_OVR value
  (the label OVR) + `disc-label.json` LABEL.es; `tables_es.py` regenerated
  (SEG 275 / OVR 159 unchanged; diff vs pre-fix tables: exactly 1 line).
- Reproducibility check: fresh core-pt copy + fixed tables → transform.py +
  make_gates.py reproduced the edition sources byte-identically except
  `content7.py:104/110` (the label), proving core unchanged and the fix
  confined to one string. Applied to the edition dir; nothing else touched
  (no other pt edition, no core-pt, no answer keys).
- Only p7 SVG changed vs the original build (p1–p6, p8 byte-identical;
  p7 `21f45c518128f08e…` → `1045f369b69862dd…`).

Fix-round gates (all re-run 2026-11-17, ALL OK):
- `run.py`: rc=0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE;
  `head_check.py` PASS 0 defects; `gates.py` **16/16 PASS**, FAILURES: none.
- `boxtitle_check.py`: 26 titles, 261 body lines, 0 DEFECT, 0 OBSERVE.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `p8.py extract`: noted set **150/150**; `compare` vs core: **CLEAN**,
  missing=[] extra=0, keydiff=[137, 138] (expected E-translation answers).
- `freeze.py baseline`: **8/8 SVGs byte-identical**; direct sha256
  edition-svg vs freeze rebuild: 8/8 identical.
- `textmd.py`: 536 lines, CJK 0, questions 1–150, diff vs old text.md =
  L413 label line only (36,796 → 36,795 bytes).
- `check_final.py`: pages print=8 web=8, words print=8592 web=8592,
  multiset-diff 0; P8 answer-region min size **9.75pt** (179 spans,
  1,597 words). Word count 8593 → 8592 because `redacción!` is one
  pdftotext token where `redacción !` was two; print/web agree.
- Text layers: `pdftotext -layout` print 104,796 bytes = web 104,796
  bytes, diff 0 lines; 8/8 pages carry text in both PDFs. ` !` occurs
  0× in both extracted texts; `redacción!` 1×.
- Render: pre-check available 685 MB (≥500 MB gate); lock held by
  fanout-zh-cn-fix1 until 04:22, acquired try 4 at 04:22:48 UTC
  (available 1,152 MB at acquire); `render.py` rc=0; lock released
  04:23:36 (rm owner.txt + rmdir, verified gone); `webpdf.py` rc=0.
- Visual: all 8 cards viewed — no overflow, collision, missing image,
  or CJK residue; P7 letters box now reads `…Enviad vuestras cartas a
  la redacción!`; P8 answers complete, model text (99 palabras) +
  stadium photo present.
- Work log: `hidden_files/w48/scratch-fanout-pt-es-fix/FIX-LOG.md`.

## §11 — 返修记录（D1 text.md "(" 前缺空格，2026-11-17）

Defect (independent proofread,
`hidden_files/w48/scratch-proof-fanout-pt-es/PROOF-REPORT.md` D1, light,
text.md only): `2026-w48-pt-es.text.md` L118 (5 places) and L436–443
(8 gold-quote translation lines) had "(" directly after the preceding
word, e.g. `Advento(de Acción…`, `ofertas.(Página 1)`. The render layer
was already correct (P7 SVG gold-quote text is `ofertas. (Página 1)`),
so no SVG/PDF re-render was needed.

Source fix (shared exporter, carries to future re-exports):
`hidden_files/w48/scratch-fanout-pt/textmd.py` — after the PUNCT
conversion, Latin-script editions now run
`re.sub(r'(?<=\S)\(', ' (', t)`. Note: a '（'→' (' map alone would fix
only L118's 5 — the 8 gold-quote '(' are ASCII in the core itself
(core L436–443 carry `。(Página N)` verbatim), so the pass also covers
ASCII '(' inherited from the core. '(' already preceded by a space is
untouched; re-running the exporter reproduces the file byte-identically
(idempotency verified: second run SHA unchanged).

Re-export: only the pt-es text.md was re-exported (no other pt edition
touched; the same L118 defect in de/en/fr/it/nl/ru is left for the
coordinator to handle after their proofreads finish).

Verification (all re-run after the fix):
- New text.md: 36,808 bytes (+13 = 13 inserted spaces), 536 lines,
  sha256 `0da7fa439b8f9ea49430f33d658af30457d5dea5039cfc38a7629264aab6a599`
  (pre-fix 36,795 bytes,
  `d9d7b1387b02843254d460373aff8b112942a2c889eb495bb3edd32746d432f8`).
- Diff pre-fix vs post-fix: exactly 9 lines (L118 + L436–443), each +1
  space before "("; every other line byte-identical.
- Full-text grep: missing-space-before-"(" = 0 (218/218 "(" spaced);
  double-space-before-"(" = 0; fullwidth parens = 0.
- Exporter self-check: CJK 0, question numbers 1–150 present, changed
  lines vs core still 51.
- PDFs untouched (no re-render): print PDF sha256
  `b08cc2fefb89aaf0f9c177b4e03e927cda08537e1f75bdb38c315d36776be674`
  and web PDF sha256
  `5786581a481d70ce2bcdd40020338647faa30aeacf6e7c60f7c99cd5be8e3a00`
  unchanged.
- Work log: `hidden_files/w48/scratch-fanout-pt-es-fix2/FIX-LOG.md`.
