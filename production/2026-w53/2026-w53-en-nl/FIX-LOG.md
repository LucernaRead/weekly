# FIX LOG — 2026-w53-en-nl .text.md export (2026-12-22)

Scope: export layer only. No print layout change, no PDF re-render, no
publish/insert/commit/push, index.json untouched. Fixer self-check only,
not FINAL; a fresh independent proofread round over the changed .text.md
is still required before FINAL (SOP §8.4). Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix-en-nl/`
(pre-fix text text-before-fix.md, pre-fix exporter
export_text.py.before-fix, registry.json copy).

## Defect

Old .text.md carried en-family build-log / internal fragments from the
scratch exporter collecting every string literal: 8 build-log lines
(`P1`–`P7 saved, exercises so far:`, `P8 saved, TOTAL exercises:`),
`MODEL words:`, `P2 col3 ends`, flow tags (`middle`/`end`,
`P1-headline`, `P1-clocks`, `P1-quiz`, `P2-feature`, `P2-ex`, `P3-main`,
`P4-main`, `P5-main`, `P6-main`, `P7-main`, `P8-battery`, `P8-keys`),
the font name `UnifrakturMaguntia`, and registry fragments after the
ANSWERS header (`page`, `— Pagina`, `key`, `note`, `note`, `type`,
`Verbeter de fout`, `Grafieken lezen`, `note`).

## Method

Extended the exporter (scratch-fix-en-nl/export_text.py) with
AST-context filtering instead of value filtering (en-pt precedent),
because `page`, `Verbeter de fout` and `Grafieken lezen` also occur as
legitimate standalone reader lines:
- all string literals inside print() calls excluded (build log);
- registry subscript keys e["page"]/e["key"]/e["note"]/e["type"] excluded;
- condition (If/While/IfExp test) string literals excluded;
- every literal in the P8 answers-printing `for … in groupby(REG)` loop
  excluded (printed answers export from registry.json instead);
- flow-tag/font value filter: `middle`/`end`, `^P\d+-[a-z-]+$`,
  `^P\d+ .*ends$`, font names, hex colours.
Then clean re-export with the tools venv python. Exporter output:
bytes 62855, registry 150, answers lines 150, 8 golden sentences ×2,
TO-FILL markers 8.

## Diff old vs new

Deletions only, zero additions/changes: 45 content lines + 45 blank
separators removed (the lines listed under Defect); 2,605 → 2,515
lines; 63,417 → 62,855 B (−562 B). Legitimate standalone lines
preserved: `page` ×1, `Verbeter de fout` ×4, `Grafieken lezen` ×6.
Header/answers preamble unchanged.

## Whole-file rescan (all 0)

saved, / exercises so far / TOTAL exercises / MODEL words /
FLOW OVERFLOW / TOO WIDE / font names (Unifraktur/Newsreader/
Noto Serif/Noto Sans) / hex colours #[0-9a-fA-F]{6} / standalone
serif/sans/middle/end/key/note/type/— Pagina / flow tags
(^P[0-9]-[a-z-]+, ^P[0-9].*ends).

## No-loss checks (old vs new counts identical)

Gatentekst 9/9, Dialoog 6/6 (cloze/dialogue stems intact), TO-FILL 8/8,
level badges [A2] 61 / [B1] 69 / [B2] 22, Uitleg — 12/12; TOC
(IN THIS ISSUE, p.2–p.8 with level badges) intact; golden sentences
8 ×2 each with Dutch attributions; ANSWERS header now followed
directly by the answers list; registry answers 150 lines.

## Four SHA (recomputed after fix)

- text: 62,855 B
  f6667a04f5399ab3e754b2ee9f62ac50b3608325957660bf0c5a3dd62f36c50d
  (was 63,417 B
  c5d54baba5436805abce4c3afc739db8064e9251c603a7d5b4d7ec5fc7dc12ee)
- print: 810,072 B
  98921692f7941f16bf4e2fd75373a7bc561c3730f968a7595e321ae947ebe422
  (unchanged)
- web: 360,114 B
  727f0cf928c5a1fa1442091be39cf943baa85d229c5559174e6f151ac1aae8ab
  (unchanged)
- ABSTRACT: 497 B
  1602c2f84a5dfd10d11fa13990792f1068e92be280d9eddd58b58778f3f394b3
  (unchanged)

WEEKLY-KIT.md synced to the measured text bytes/SHA. No render was
needed (export layer only), so no render lock was taken.

## Header/preamble cleanup (2026-12-22, later same day)

Scope: .text.md header/answers-preamble lines only, following the
cleaned en-pt header form (en-ko answers heading form). Body zero
changes; print/web/ABSTRACT untouched; no publish/insert/commit/push.

Changes (3 hunks, old 5 lines → new 3 lines, net −2 lines, −328 B;
2,515 → 2,513 lines):
- L1 title: dropped internal week code `(2026-W53, …)` →
  `# The Lucerna — Engels weekblad VOL.10 (28 december 2026 tot en met 3 januari 2027)`.
- L3 edition slug line (`Edition \`2026-w53-en-nl\` — … Target: …
  Reader language: Dutch (nl). …`) replaced by reader-facing Dutch:
  `Teksten in het Engels, uitleg in het Nederlands. Niveaus A2–B2. 150 oefeningen.`
- L5 exporter preamble (`Source manuscript export: … build source
  files (content12.py, …). Answers appended from the exercise
  registry.`) deleted with its blank separator.
- Answers heading `## Answers (Page 8, from the exercise registry)`
  → `## Antwoorden (pagina 8)`.

Diff vs pre-cleanup text confirms only these header/preamble lines
changed; everything else byte-identical.

Internal-semantics rescan (whole file): proofread 0, lint 0,
scratch 0, registry 0, content*.py 0, export 0, manuscript 0,
build source 0, 2026-w53/2026-W53 0, Edition 0, Target: 0,
word-boundary SOP 0. Substring `sop` hits ×2 are the legitimate
body word `zonsopgang` (sunrise; L1129 stem, L2351 answer 69) —
adjudicated legitimate, kept.

Four SHA after cleanup:
- text: 62,527 B
  b185378c21d34d45c3f266ac5eece966d1df2648872660f31ce0ef7fba5437e6
  (was 62,855 B
  f6667a04f5399ab3e754b2ee9f62ac50b3608325957660bf0c5a3dd62f36c50d)
- print: 810,072 B
  98921692f7941f16bf4e2fd75373a7bc561c3730f968a7595e321ae947ebe422
  (unchanged)
- web: 360,114 B
  727f0cf928c5a1fa1442091be39cf943baa85d229c5559174e6f151ac1aae8ab
  (unchanged)
- ABSTRACT: 497 B
  1602c2f84a5dfd10d11fa13990792f1068e92be280d9eddd58b58778f3f394b3
  (unchanged)

WEEKLY-KIT.md synced to the measured text bytes/SHA.

## Fix2 round (2026-12-22, proofread-round-final NOT FINAL, 4 groups)

Scope: fix + self-check only. No insert/commit/push, index.json untouched.
English body frozen. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix2-en-nl/`
(text-before-fix2.md, content8.py.before, export_text.py.before,
p8-before.svg, svg-before.sha, run/dump/render/gate logs, qc/).

1. Flow tags: exporter (scratch-fix-en-nl/export_text.py) filter extended
   to `^P\d+-[a-z0-9-]+$`, re-exported; P3/P4/P5/P6/P7-col3 lines + blank
   separators deleted, nothing else changed by this item.
2. Golden sentences: each source tag expanded to the full Dutch form
   `—— Van pagina N van dit nummer.` (N = 1,2,3,4,5,6,1,3, as in the PDF);
   orphan fragment lines `—— Van pagina` / `van dit nummer.` deleted.
3. Cloze/dialogue fragments: standalone `. [` deleted;
   `Niveaus:` + `[A2]` restored to `Niveaus: 145–149 [A2]`
   (range derived from registry Dialoog entries in the exporter).
   Exporter also baked in the cleaned header/answers heading so a
   re-export no longer reverts the header cleanup.
4. Q150: content8.py key `open question — see the writing box; model text
   in the box` → `geen eenduidig antwoord — zie het schrijfblok;
   voorbeeldtekst in het blok` (note `beoordeeld op inhoudspunten` kept).
   Rebuilt (run.py TOTAL 150, MODEL 94, P8-keys 2552/2560; P1–P7 SVGs
   byte-identical, only P8 changed) and re-rendered under the shared
   render lock (atomic mkdir + owner.txt self-verified, own lock released;
   claimed after 2103 waits, available 1,978 MB ≥ 500 MB).

Text diff old vs new: exactly the four groups above (5 flow-tag lines,
8 golden attributions + 2 orphans, `. [` + Niveaus, Q150 in body +
answers) — no other line changed.

Gates (self-run): p8.py compare CLEAN, noted 73/150 = core 73,
missing=[], extra_count=0, uncertain=[], keydiff=[150] (the adjudicated
Dutch Q150; all other keys identical); occlusion_audit selftest OK,
0 flags; boxtitle 29 titles 0 DEFECT/0 OBSERVE; spill 45 boxes 0 SPILL;
style_check rc=0 (badges 121); pdf_edge_scan 0 TOUCH/0 NEAR;
pdftotext print vs web byte-identical, 51,580 B each; P8 card visually
checked (Q150 Dutch fits, above footer). .text.md internal-semantics
grep all 0 (flow tags incl. col3, saved,/exercises so far/TOTAL/MODEL
words, standalone serif/sans/middle/end/key/note/type, hex, font names,
registry/export/manuscript/proofread/lint/scratch/content*.py/build
source/2026-w53/Edition/Target:/SOP, open question, `. [` fragment);
golden attributions 8, answers 150, TOC p.2–p.8, TO-FILL 8.

Four SHA after fix2:
- text: 62,744 B
  77a02a103b6298af534edb8eb40faa49853162b0e0db8c7b0a5e52ce5033eebf
  (was 62,527 B
  b185378c21d34d45c3f266ac5eece966d1df2648872660f31ce0ef7fba5437e6)
- print: 809,967 B
  320061da377a6512544f30854452b0d3e696a2ba7e24bd1f118f63f6d9196828
  (was 810,072 B
  98921692f7941f16bf4e2fd75373a7bc561c3730f968a7595e321ae947ebe422)
- web: 360,016 B
  a065fa8a77d3b7a7f79f04df793b99a259f09f75dd793811e608f785cd6ac264
  (was 360,114 B
  727f0cf928c5a1fa1442091be39cf943baa85d229c5559174e6f151ac1aae8ab)
- ABSTRACT: 497 B
  1602c2f84a5dfd10d11fa13990792f1068e92be280d9eddd58b58778f3f394b3
  (unchanged)

WEEKLY-KIT.md synced to the measured bytes/SHA. Fixer self-check only,
not FINAL; a fresh full independent proofread round is still required
(SOP §8.4).

## Fix3 round (2026-12-22, proofread-round3-independent NOT FINAL, 1 item)

Scope: ABSTRACT.txt closing clause only. No insert/commit/push,
index.json untouched, no re-render (ABSTRACT is not in the page
SVGs or the .text.md export — grep for the old/new abstract
phrases in svg/ and 2026-w53-en-nl.text.md: 0 hits; no .py build
source references ABSTRACT, so ABSTRACT.txt itself is the source).
Fixer self-check only, not FINAL; a fresh full independent
proofread round is still required (SOP §8.4).

Change (verbatim per coordinator adjudication, count-asserted
replace, prefix byte-identical):
- Old closing: "— 150 Engelse oefeningen voor leerlingen op niveau
  A2 tot B2, Engels leren met Nederlandse uitleg en antwoorden op
  pagina 8."
- New closing: "— 150 oefeningen bij de onderwerpen van deze week,
  niveaus A2–B2, met Nederlandse uitleg en antwoorden op pagina 8."
- Rest of ABSTRACT unchanged: Dutch, single line, no ASCII double
  quote, VOL.10, dates and topics retained.

Self-check: new framework phrase exactly 1 occurrence in
ABSTRACT.txt; old closing 0 residual (also "Engelse oefeningen
voor leerlingen" / "Engels leren met" 0); full ABSTRACT read
through — Dutch semantics/spelling clean; TO-FILL still 8 in
.text.md (sequence T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8),
untouched.

Four SHA after fix3:
- text: 62,744 B
  77a02a103b6298af534edb8eb40faa49853162b0e0db8c7b0a5e52ce5033eebf
  (unchanged)
- print: 809,967 B
  320061da377a6512544f30854452b0d3e696a2ba7e24bd1f118f63f6d9196828
  (unchanged)
- web: 360,016 B
  a065fa8a77d3b7a7f79f04df793b99a259f09f75dd793811e608f785cd6ac264
  (unchanged)
- ABSTRACT: 490 B
  bf16f872d4cbb62b1881f16536c446a436ca66704beafca2e3e277afd95262fd
  (was 497 B
  1602c2f84a5dfd10d11fa13990792f1068e92be280d9eddd58b58778f3f394b3)

WEEKLY-KIT.md synced to the measured ABSTRACT bytes/SHA.
