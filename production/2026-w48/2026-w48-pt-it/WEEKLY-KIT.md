# WEEKLY-KIT — 2026-W48 pt-it (Portuguese target, Italian reader)

- Week: 2026-11-23..2026-11-29, VOL.5, 150 exercises
- Edition dir: `production/2026-w48/2026-w48-pt-it/`
- Scratch: `hidden_files/w48/scratch-fanout-pt/it/` (gates-it3.out, run-it3.log, freeze-it3.out, p8-compare-it3.out, occlusion-it3.out, textmd-it3.out, s11-it3.out, svg-text-it3.txt, p8-keys-it3.txt, render-it.log, check-final-it.out)
- Status: COMPLETE — self-check zero problems (2026-11-17)

## Frozen core (verified, read-only)

- Print PDF `core-pt/A-Lucerna-VOL5.pdf`, 15,253,358 bytes, SHA-256 `21c0a1db1f2b525b94c6b78dc5db40202a91298ef8b18404fe8698b11631aa19`
- Web PDF `core-pt/2026-w48-pt-zh-cn.web.pdf`, 1,454,361 bytes, SHA-256 `550cb317645ebf228fdfd12db370ba3f4fc3a5205748b835e70d7b02186f17d5`
- Manuscript `core-pt/2026-w48-pt-zh-cn.text.md`, 36,224 bytes, SHA-256 `92fd856117bd343bbe1255e7b7aa412459280d30aa36816a12aa675f4b764a69`
- Core formally final: independent proofread round 2, one full round zero problems.

## Final files (build 3; fix round 2 re-rendered 2026-11-17 ~10:08 UTC — see §9 item 5)

- Print PDF `A-Lucerna-VOL5.pdf`: 13,536,837 bytes, SHA-256 `dca7ec8be3d3e0061a3d24ec47e83913e7490913039d2e4c1d9301030f4fecba`
- Web PDF `2026-w48-pt-it.web.pdf`: 1,115,970 bytes (46,225 text bytes), SHA-256 `47ed55013f252c9a4bcbb6c9e304bca1d0bd9bce1bb8480853760b112f6f0931`
- Text `2026-w48-pt-it.text.md`: 36,844 bytes, SHA-256 `41ed326629156b245ddb60a889d583f4e7c547b13b47f01548aedcebc873699d` (unchanged by fix round 2 — the two D sentences are not in text.md)
- `ABSTRACT.txt`: 371 bytes, Italian one-liner (rewritten after rebuild; the fresh core copy carries the core's Chinese abstract).
- SUPERSEDED fix round 2026-11-17 ~08:16 UTC: print 13,536,830 bytes SHA-256 `a9f8506c774cad65d333e2927dc62380390742c2d2634c397c377d319a247817`; web 1,115,958 bytes SHA-256 `2eb49791c0da2de6448a8f2189af917d2bfca1eb3aed61443cd4d64ed58cfe72`; text 36,844 bytes SHA-256 `41ed326629156b245ddb60a889d583f4e7c547b13b47f01548aedcebc873699d`.
- `ABSTRACT.txt`: 371 bytes, Italian one-liner (rewritten after rebuild; the fresh core copy carries the core's Chinese abstract).

## Build

- `gen_tables_it.py` → `tables_it.py`: W47 pt-it edition-dir tables verbatim as base (SEG 222, OVR 54) + W48 NEW_SEG (53) + NEW_OVR (89 + 15 verb-note OVRs); final SEG 275, OVR 159; no SEG/OVR OVERRIDE collisions.
- DISC/LABEL OVR values verified verbatim against `disc-label.json` (DISC match True, LABEL match True); furniture disc match True; `label_nospace` matches the first sentence.
- Italian tables notes (probed W47 it): `数字` → "In cifre"; `本期目录` → "Questo numero"; `等待` → "l'attesa"; `青年` → "Giovani" (Boca trap — whole-literal OVR covers it); `官方答案` → "la soluzione ufficiale" (bare form deliberately NOT a SEG; all occurrences covered by whole-literal OVRs / W47 fragments); `标准答案` → "la soluzione"; `现在时` → "presente", `过去时` → "passato" (W47 base has only the colon forms); `将来时` → "futuro", `虚拟式将来` → "futuro del congiuntivo"; `谢谢` → "grazie"; `错：` added as NEW_SEG "Falso: "; `对：` → "Vero: "; `译注` → "Nota"; `讲解` → "Parole chiave"; `葡萄牙语周报` → "Settimanale portoghese"; `未来` → "il futuro". Verb notes in W47 it comma style with "forma di X" (e.g. "abrir, presente, forma di elas: abrem"). Instructions in tu ("Scrivi due frasi e inviale"); label keeps its voi form ("Mandate le vostre lettere…", W47 label register). `周四 美国感恩节` shortened to "Giovedì: Giorno del Ringraziamento" (2 lines; PT label already says "nos EUA" — de precedent on 3-line day-box labels). `讲新加坡那场球用过去时` → "usa il passato (pretérito perfeito)" (generic "il passato" like fr's "le passé").

## Gates (build 3, all measured)

- transform: CJK 0 in all build sources (40 MISSING OVR warnings are all W47-only literals — expected, same as en/de/fr/es).
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- gates.py: 16/16 PASS (FAILURES: none). P7 quotes max baseline 2378.67 (~25 units clear of the preview-box top at 2404); P7 col3 ends 1986.0.
- head_check.py: PASS, 0 defects.
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 265 body lines — see §9 note on the 24-vs-26 count).
- freeze.py baseline: 8/8 SVGs byte-identical; core integrity: shipped core SVGs unchanged.
- p8.py extract: 150/150; compare vs core: CLEAN, missing=[] extra_count=0 uncertain=[], keydiff=[137, 138] only (E translation answers, differ by design).
- occlusion_audit.py: 0 flags (selftest OK).
- textmd.py: CJK 0, 150/150 question numbers, 51/536 lines changed.
- §1.1 scan (s11.py): paper #fbfaf6 ×8, gold/brick-red/near-black 0, "double" 0, VOL.5 ×9, VOL.4 ×2 (both inside the P7 disclosure, allowed), badges A2 ×45 / B1 ×500 / B2 ×37, U+3000 ×122, CJK 3 (moth logo `<title>Lucerna 三色蛾</title>` metadata on P1 only — inherited from the core).
- SVG-text scan: 1 CJK line (moth logo title only); no US-order dates; no English residue.
- check_final.py: pages 8/8, words 8495/8495, multiset-diff 0, P8 min font 9.75pt (184 spans, 1,549 words).

### Gates — fix round 2026-11-17 (D1+D2, see §9 item 4)
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- gates.py: 16/16 PASS (FAILURES: none; gold quotes still 2×).
- freeze.py baseline: 8/8 SVGs byte-identical.
- p8.py extract: 150/150; compare vs core: CLEAN, missing=[] extra_count=0, keydiff=[137, 138] (expected).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE (24 titles, 265 body lines).
- check_final.py: pages 8/8, words 8496/8496 (was 8495, +1 from "è uscita"), multiset-diff 0, P8 min font 9.75pt (184 spans, 1,549 words).
- pdftotext: raw 46,215/46,215 bytes, layout 106,290/106,290 bytes, diff 0 lines. "La soluzione ufficiale è uscita mercoledì 18." 1× in print + 1× in web; the 4 remaining "esce mercoledì 18" hits are exercise items (2.quarta, 65.B, 8.B, 115.B), deliberately unchanged (P7-only D1 scope). D2 label "Manda le tue lettere alla redazione!" present in text.md line 413 and the P7 SVG (pdftotext wraps it over two lines, so the single-line grep reads 0 — verified by grep on the wrapped lines).

### Gates — fix round 2 2026-11-17 (D1+D2, see §9 item 5)
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- gates.py: 16/16 PASS (FAILURES: none; gold quotes still 2×).
- freeze.py baseline: 8/8 SVGs byte-identical; direct sha256 re-run check also 8/8 stable.
- p8.py extract: 150/150; compare vs core: CLEAN, missing=[] extra_count=0, keydiff=[137, 138] (expected).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE (24 titles, 265 body lines).
- check_final.py: pages 8/8, words 8498/8498 (was 8496, +2 — "è uscita" is 2 words vs "esce" 1, ×2 lines), multiset-diff 0, P8 min font 9.75pt (184 spans, 1,551 words).
- pdftotext: raw 46,225/46,225 bytes, layout 106,296/106,296 bytes, diff 0 lines. P8 key lines in print + web text layers: "84. B — La soluzione ufficiale è uscita il terzo giorno lavorativo" 1× each, "115. B — La soluzione ufficiale è uscita mercoledì 18 novembre" 1× each; old "esce il terzo giorno lavorativo" 0×, old "115. B … esce" 0×. The remaining "esce mercoledì 18 novembre" hits are the legal exercise items (2.quarta, 8.B, 65.B — stems present-tense "sai"). P7 gold quote 2 still past tense ("è uscita mercoledì 18") 1× in print + web p. 7. Sorted-line diff vs the fix-round build: exactly the 2 intended key lines changed, nothing else. text.md NOT re-exported (D sentences not in text.md; SHA unchanged). No edition tables file exists for it — the OVR edit lives in the scratch tables_it.py only.

## Self-check (zero problems)

- 150 keys checked one by one from the P8 SVG (`it/p8-keys-it3.txt`, byte-identical to the build-2 extraction — the label fix touched only P7). Verified in particular: 137 "Venerdì 27 novembre è il Black Friday. — Vedi il titolo di pagina 1"; 138 "Il Brasile ha perso 2–3 contro il Giappone. — perder para = perdere contro"; 139 "A nota individual sai em 18 de janeiro de 2027. — individual = individuale"; 140 "O Advento tem quatro domingos. — tem = avere"; 149 "A — obrigado = grazie"; 150 model-text note (99 parole). Q139/Q140 consistent between text.md and P8 ("escono"/"ha quattro domeniche" both sides).
- Full `.text.md` read (536 lines) — zero problems. P1 subtitle "Black Friday · Venerdì 27 novembre · Il giorno di sconti più grande dell'anno"; P2/P3/P4/P5 "E você?" prompts in Italian tu-imperative; P5 plan steps in Italian; P6 "Completa con le parole del riquadro" + "O que o gabarito diz, che cosa dice la soluzione:" gloss join follows core format; P7 A2/B1/B2 bridges in Italian; P7 Erros comuns corrections in Italian; P7 letters box shows the shortened label + IT disclosure verbatim; P7 header "A2 · A black friday" lowercase is verbatim from core text.md — not a defect.
- Visual check: all 8 rendered cards viewed 2026-11-17 ~01:40 UTC — no overflow/collision/missing image/CJK residue. P1 "In cifre" + "Questo numero" + "IN BREVE" fit inside their boxes; P2 header gloss "la settimana degli acquisti" clear of the right-side PT subtitle; P2 day-box labels clear of the Atenção note; P7 "Errori frequenti" fits, quotes clear of the preview bar, letters box shows the fixed label + IT disclosure; P8 key dense but complete, model text (99 parole) + Garrincha stadium photo present.

## Render

- Wait script `it/wait_render_it.sh` (500MB gate, 2-min poll, 48 tries, owner.txt on claim, rm owner.txt then rmdir on release). Started 2026-11-17 01:28:03 UTC.
- Lock acquired try 5 at 01:36:03 UTC, **805 MB available** (≥500MB gate).
- render.py rc 0 at 01:36:27; lock released 01:36:27 via two-step release. (Lock re-claimed 01:36:31 by nl-fanout-builder — not mine, not touched.)
- webpdf.py rc 0 at 01:36:52; check_final rc 0 at 01:36:54.

### Render — fix round 2026-11-17
- Lock grabbed by tight 5 s foreground polling at 08:14:50 UTC, **782 MB available** (≥500 MB gate); render.py rc 0 at 08:15:26; webpdf rc 0 at 08:15:45; lock released 08:15:53 (rm owner.txt, then rmdir — verified: lock dir gone).
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~08:17 UTC): all 8 pages clean, no overflow/collision/missing image. P7 quote 2 reads "La soluzione ufficiale è uscita mercoledì 18. (Página 1)" (past tense); readers' corner label "Manda le tue lettere alla redazione!" fits the box; footer "Pagina 7 di 8".

### Render — fix round 2 2026-11-17
- Lock grabbed immediately (first 5 s-poll try) at 10:07:48 UTC, **945 MB available** (≥500 MB gate); render.py rc 0; webpdf rc 0 (absolute tools path); lock released immediately after webpdf (rm owner.txt, then rmdir — verified: lock dir gone).
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~10:09 UTC): all 8 pages clean, no overflow/collision/missing image. P7 quote 2 reads "La soluzione ufficiale è uscita mercoledì 18. (Página 1)" (past tense); readers' corner label "Manda le tue lettere alla redazione!" fits the box; footer "Pagina 7 di 8".

## §9 fix list (build history)

1. **P2 header-gloss collision (build 1, gates 15/16).** `same-baseline ink collisions = 1`: the P2 section header line "A SEMANA DE COMPRAS, DIA A DIA" + gloss "la settimana degli acquisti, giorno per giorno" (44 chars) ran into the right-side PT subtitle "Do Dia de Ação de Graças ao Advento" at y=1594. Fix in `gen_tables_it.py`: `购物周日程` → "la settimana degli acquisti" (26 chars; the PT title already says DIA A DIA). Rebuilt from a fresh core copy; gates 16/16. Lesson (it precedent): keep P2 section-header glosses short — a long gloss collides with the right-side PT subtitle. Carries to nl/ru/ja/ko/zh-tw.
2. **P7 label shortened PROACTIVELY (before build 1, de/fr/es precedent).** LABEL.it was 3 sentences → "Esempio della redazione — non una vera lettera. Mandate le vostre lettere alla redazione!" (first sentence unchanged so furniture `label_nospace` is unchanged; the "see them next issue" promise stays in the disclosure). `disc-label.json` LABEL.it updated to match exactly. Result: occlusion 0 flags on the first run; P7 col3 1986.0, P7 quotes max baseline 2378.67 (~25 units clear of 2404).
3. **Label " !" typo (build 2 → build 3).** Full self-read caught "Mandate le vostre lettere alla redazione !" (space before "!") in the P7 letters box — French-style spacing, non-standard in Italian. Cause: my NEW_OVR label value in `gen_tables_it.py` (and the matching `disc-label.json` LABEL.it) was authored with " !". Fix: " !" → "!" in both files; rebuilt from a fresh core copy (build 3); all gates re-run green; P8 keys byte-identical to build 2, so the 150-key check stands. **Same quirk exists in the already-COMPLETE pt-es label ("a la redacción !")** — flagged for the coordinator; fr's " !" is correct French typography and stays. Lesson: check punctuation spacing in NEW_OVR label values, not just wording — the gates label check is nospace-based and cannot catch it.
4. **Fix round 2026-11-17 (independent proofread, PROOF-REPORT.md D1+D2).** **D1:** P7 gold quote 2 `content7.py:121` + tables OVR `官方答案周三 18 日公布。`: "La soluzione ufficiale esce mercoledì 18." → "**è uscita** mercoledì 18." (past tense — gabarito published Wed 18 Nov). text.md line 437 same change. **D2:** P7 readers' corner label `content7.py:104,110` + scratch tables_it.py:333: "Mandate le vostre lettere alla redazione!" (voi) → "**Manda le tue lettere alla redazione!**" (tu, matching all E VOCÊ prompts). Label is 5 chars shorter; P7 geometry re-verified: occlusion 0 flags, visual crop confirms the label fits the box. text.md line 413 same change. Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16 (quotes still 2×), freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion 0 flags, check_final 8/8 + words 8496/8496 + multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical. Work log: `hidden_files/w48/scratch-fanout-pt-fix/FIX-LOG.md`. (Exercise-option strings "…esce mercoledì 18 novembre" in Q2.quarta/Q65.B/Q8.B/Q115.B deliberately unchanged — P7-only D1 scope; see FIX-LOG §1.)
5. **Fix round 2 2026-11-17 (independent proofread round 2, PROOF-REPORT.md D1+D2).** **D1:** Q84.B `content56.py:202` + scratch tables OVR `官方答案在第 3 个工作日公布`: "La soluzione ufficiale esce il terzo giorno lavorativo" → "**è uscita** il terzo giorno lavorativo" (the Portuguese stem is past tense "saiu"). **D2:** Q115.B `content8.py:20` + scratch tables OVR `官方答案 11 月 18 日周三公布`: "La soluzione ufficiale esce mercoledì 18 novembre" → "**è uscita** mercoledì 18 novembre" (same sentence as P7 gold quote 2, already past tense — P8 must match). No edition tables file exists for it, so the OVR edit lives in the scratch tables_it.py only. text.md untouched (neither sentence occurs in it). NOT changed (ruled legal): Q2/Q8/Q65 (stems themselves present-tense "sai"), the 2027-01-18 items, and the "(" no-space artifact (13 places, deferred to a post-family unified re-export; textmd.py not touched). Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16, freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion 0 flags, boxtitle 0 DEFECT, check_final 8/8 + words 8498/8498 + multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical. Work log: `hidden_files/w48/scratch-fanout-pt-fix2/FIX-LOG.md`.

## Accepted / observed (not defects)

- Key 116 "I voti individuali escono a gennaio 2027" (W47 it base) vs keys 69/88/139 "I risultati individuali escono il 18 gennaio 2027" (W48 OVR) — same class as de's split, both correct Italian.
- Key 64 "foram — ser passato, plurale: foram" from the W47 colon-form SEG `过去时复数：` → "passato, plurale: ".
- boxtitle 24 titles / 265 body lines vs 26 / 261 for es and 26 / 265–263 for fr, with 0 DEFECT, 0 OBSERVE, 0 marginal, and gates "page-frame ink crossings = 0" passed. The count difference is a classification quirk of the heuristic (title-classified elements), not a spill; stable across builds 2 and 3.
- P6 "antecipar in anticipo" mirrors fr's "anticipar en avance" and en's "in advance" construction.
- P6 head gloss joins and text.md gloss joins follow the core's format (gloss appended directly after the PT head, no space) — not a defect.

## Reproduction

```sh
S=~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-pt
V=~/workspace/weekly-git/tools/venv/bin/python
ED=~/workspace/weekly-git/production/2026-w48/2026-w48-pt-it
python3 $S/gen_tables_it.py            # tables_it.py SEG 275 OVR 159
$V $S/transform.py "$ED" it            # CJK 0
$V $S/make_gates.py "$ED" it
cd "$ED" && $V run.py                  # TOTAL 150, 0 overflow
$V gates.py                            # 16/16
$V ~/workspace/weekly-git/tools/head_check.py $S/it/run-it3.log
cd ~/workspace/weekly-git && tools/venv/bin/python tools/boxtitle_check.py production/2026-w48/2026-w48-pt-it
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w48/2026-w48-pt-it --core-svg production/2026-w48/2026-w48-pt-it/svg --out $S/it/freeze-it3
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w48/2026-w48-pt-it/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w48/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w48/2026-w48-pt-it/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w48/2026-w48-pt-it/svg
$V $S/textmd.py ~/workspace/weekly-git/production/2026-w48/core-pt/2026-w48-pt-zh-cn.text.md "$ED" it
$V $S/s11.py "$ED" it
bash $S/it/wait_render_it.sh           # lock + 500MB gate, render.py, webpdf.py, check_final.py
```
