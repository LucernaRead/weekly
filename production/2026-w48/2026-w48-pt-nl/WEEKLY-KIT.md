# WEEKLY-KIT — 2026-W48 pt-nl (Portuguese target, Dutch reader)

- Week: 2026-11-23..2026-11-29, VOL.5, 150 exercises
- Edition dir: `production/2026-w48/2026-w48-pt-nl/`
- Scratch: `hidden_files/w48/scratch-fanout-pt/nl/` (gates-nl.out, run-nl.log, freeze-nl.out, p8-compare-nl.out, occlusion-nl.out, textmd-nl.out, s11-nl.out, svg-text-nl.txt, p8-keys-nl.txt, render-nl.log, check-final-nl.out)
- Status: COMPLETE — self-check zero problems (2026-11-17). First build, no rebuild needed.

## Frozen core (verified, read-only)

- Print PDF `core-pt/A-Lucerna-VOL5.pdf`, 15,253,358 bytes, SHA-256 `21c0a1db1f2b525b94c6b78dc5db40202a91298ef8b18404fe8698b11631aa19`
- Web PDF `core-pt/2026-w48-pt-zh-cn.web.pdf`, 1,454,361 bytes, SHA-256 `550cb317645ebf228fdfd12db370ba3f4fc3a5205748b835e70d7b02186f17d5`
- Manuscript `core-pt/2026-w48-pt-zh-cn.text.md`, 36,224 bytes, SHA-256 `92fd856117bd343bbe1255e7b7aa412459280d30aa36816a12aa675f4b764a69`
- Core formally final: independent proofread round 2, one full round zero problems.

## Final files (first build; fix round 2 re-rendered 2026-11-17 ~10:14 UTC — see §9 item 3)

- Print PDF `A-Lucerna-VOL5.pdf`: 13,539,923 bytes, SHA-256 `9d18e1da4a5a54b15605031c0a59a5a7e04ae929bb84108757650717fb5767ea`
- Web PDF `2026-w48-pt-nl.web.pdf`: 1,119,048 bytes (46,560 text bytes), SHA-256 `09cbcea1f4c8d34e8a18fd9896401fde22c78e829c3eda0c649ec9b0b043714c`
- Text `2026-w48-pt-nl.text.md`: 36,974 bytes, SHA-256 `359931d5fca4ee31ac7f7cbc287274b21d278911495026387225616ee22f8453` (unchanged by fix round 2 — the two D sentences are not in text.md)
- `ABSTRACT.txt`: 384 bytes, Dutch one-liner (rewritten after build; the fresh core copy carries the core's Chinese abstract).
- SUPERSEDED fix round 2026-11-17 ~08:19 UTC: print 13,539,918 bytes SHA-256 `7a9bed17932dff7bb4edfeb39938974bb09502ca9304e4d0422861734ae99a37`; web 1,119,033 bytes SHA-256 `39ae465bf3c91cf5a32ffb60efcc73f33fb4cccdf5ee502dd2f762eb08e2b122`; text 36,974 bytes SHA-256 `359931d5fca4ee31ac7f7cbc287274b21d278911495026387225616ee22f8453`.
- `ABSTRACT.txt`: 384 bytes, Dutch one-liner (rewritten after build; the fresh core copy carries the core's Chinese abstract).

## Build

- `gen_tables_nl.py` → `tables_nl.py`: W47 pt-nl edition-dir tables verbatim as base (SEG 222, OVR 54) + W48 NEW_SEG (53) + NEW_OVR (84 + 15 verb-note OVRs, 5 date OVRs skipped — see below); final SEG 275, OVR 154; no SEG/OVR OVERRIDE collisions.
- DISC/LABEL OVR values verified verbatim against `disc-label.json` (DISC match True, LABEL match True); furniture disc match True; `label_nospace` matches the first sentence (sans trailing period).
- 5 date OVRs SKIPPED (fr precedent): the W47 nl base already has them correct in day-month order ("黑五在 11 月 27 日" → "Black Friday is op 27 november", "巴西杯决赛在 12 月 6 日", "决赛在 12 月 6 日", "高考分 8 日和 15 日两个周日", "周末和假日不计入工作日").
- Dutch tables notes (probed W47 nl): `数字` → "In cijfers"; `本期目录` → "In dit nummer"; `等待` → "het wachten"; `青年` → "Jongeren" (Boca trap — whole-literal OVR covers it); `官方答案` → "de officiële antwoorden" (bare form deliberately NOT a SEG; all occurrences covered by whole-literal OVRs / W47 fragments); `标准答案` → "antwoordmodel"; `现在时` → "tegenwoordige tijd", `过去时` → "verleden tijd" (W47 base has only the colon forms: "tegenwoordige tijd: ", "verleden tijd: ", "verleden tijd, meervoud: "); `将来时` → "toekomende tijd", `虚拟式将来` → "toekomende tijd van de aanvoegende wijs"; `谢谢` → "dank je"; `错：` added as NEW_SEG "Fout: " (W47 nl precedent: whole-literal OVRs "错：官方答案由…" → "Fout: …"); `对：` → "Juist: " (already W47 nl SEG); `译注` → "Toelichting"; `讲解` → "Trefwoorden"; `葡萄牙语周报` → "Portugees Weekblad"; `未来` → "de toekomst". Verb notes in W47 nl comma style with "vorm van X" (e.g. "abrir, tegenwoordige tijd, vorm van elas: abrem"; "vorm van eles" for eles). Instructions in informal je ("Schrijf twee zinnen en stuur ze op", "Vul … in"); label keeps its je form ("Stuur je brieven…"). `周四 美国感恩节` shortened to "Donderdag: Thanksgiving" (2 lines; PT label already says "nos EUA" — de precedent on 3-line day-box labels). P2 header gloss kept short per the it lesson: `购物周日程` → "de winkelweek, dag voor dag" (27 chars; PT title already says DIA A DIA). NOTE the W47 nl base fragment `官方答案由` → "De officiële antwoorden, van" would corrupt the bare literal, so `官方答案由 Inep 公布` is a whole-literal NEW_OVR (OVR applies longest-first, before SEG) → "De officiële antwoorden worden door Inep gepubliceerd".
- W47 nl base is rich in verb-note whole-literal OVRs (abrir elas present, abrir ele past, aproveitar você present, aproveitar:nós, cair ele present, decidir eles present, …) — none of the 15 W48 verb-note OVRs collide with them; all 15 added.

## Gates (all measured, first build)

- transform: CJK 0 in all build sources (40 MISSING OVR warnings are all W47-only literals — expected, same as en/de/fr/es/it).
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- gates.py: 16/16 PASS (FAILURES: none). P7 quotes max baseline 2320.17 (~84 units clear of the preview-box top at 2404 — best margin of the six editions so far, thanks to the short label); P7 col3 ends 1927.5.
- head_check.py: PASS, 0 defects.
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE, 0 marginal (26 titles, 261 body lines — same as es; the it 24-count was it-specific).
- freeze.py baseline: 8/8 SVGs byte-identical; core integrity: shipped core SVGs unchanged.
- p8.py extract: 150/150; compare vs core: CLEAN, missing=[] extra_count=0 uncertain=[], keydiff=[137, 138] only (E translation answers, differ by design).
- occlusion_audit.py: 0 flags (selftest OK).
- textmd.py: CJK 0, 150/150 question numbers, 51/536 lines changed.
- §1.1 scan (s11.py): paper #fbfaf6 ×8, gold/brick-red/near-black 0, "double" 0, VOL.5 ×9, VOL.4 ×2 (both inside the P7 disclosure, allowed), badges A2 ×45 / B1 ×500 / B2 ×37, U+3000 ×122, CJK 3 (moth logo `<title>Lucerna 三色蛾</title>` metadata on P1 only — inherited from the core).
- SVG-text scan: 1 CJK line (moth logo title only); no US-order dates; no English residue.
- check_final.py: pages 8/8, words 8584/8584, multiset-diff 0, P8 min font 9.75pt (191 spans, 1,563 words).

### Gates — fix round 2026-11-17 (D1, see §9 item 2)
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- gates.py: 16/16 PASS (FAILURES: none; gold quotes still 2×).
- freeze.py baseline: 8/8 SVGs byte-identical.
- p8.py extract: 150/150; compare vs core: CLEAN, missing=[] extra_count=0, keydiff=[137, 138] (expected).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE (26 titles, 261 body lines).
- check_final.py: pages 8/8, words 8584/8584, multiset-diff 0, P8 min font 9.75pt (191 spans, 1,563 words).
- pdftotext: raw 46,562/46,562 bytes, layout 105,139/105,139 bytes, diff 0 lines. "De officiële antwoorden verschenen op woensdag 18." 1× in print + 1× in web; the 4 remaining "verschijnen op woensdag 18" hits are exercise items (2.quarta, 115.B, 8.B, 65.B), deliberately unchanged (P7-only D1 scope).

### Gates — fix round 2 2026-11-17 (D1+D2, see §9 item 3)
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- gates.py: 16/16 PASS (FAILURES: none; gold quotes still 2×).
- freeze.py baseline: 8/8 SVGs byte-identical; direct sha256 re-run check also 8/8 stable.
- p8.py extract: 150/150; compare vs core: CLEAN, missing=[] extra_count=0, keydiff=[137, 138] (expected).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE (26 titles, 261 body lines).
- check_final.py: pages 8/8, words 8584/8584, multiset-diff 0, P8 min font 9.75pt (191 spans, 1,563 words).
- pdftotext: raw 46,560/46,560 bytes, layout 105,137/105,137 bytes, diff 0 lines. P8 key lines in print + web text layers: "84. B — De officiële antwoorden verschenen op de derde werkdag" 1× each, "115. B — De officiële antwoorden verschenen op woensdag 18 / november" (wraps to 2 lines) 1× each; old "verschijnen op de derde werkdag" 0×, old "115. B … verschijnen" 0×. The remaining "verschijnen op woensdag 18 november" hits are the legal exercise items (2.quarta, 8.B, 65.B — stems present-tense "sai"). P7 gold quote 2 still past tense ("verschenen op woensdag 18") 1× in print + web p. 7. Sorted-line diff vs the fix-round build: exactly the 2 intended key lines changed, nothing else. text.md NOT re-exported (D sentences not in text.md; SHA unchanged). No edition tables file exists for nl — the OVR edit lives in the scratch tables_nl.py only.

## Self-check (zero problems)

- 150 keys checked one by one from the P8 SVG (`nl/p8-keys-nl.txt`). Verified in particular: 137 "Vrijdag 27 november is het Black Friday. — Zie de kop van pagina 1"; 138 "Brazilië verloor met 2–3 van Japan. — perder para = verliezen van"; 139 "A nota individual sai em 18 de janeiro de 2027. — individual = individueel"; 140 "O Advento tem quatro domingos. — tem = hebben"; 149 "A — obrigado = dank je"; 150 model-text note (99 woorden). P5 section D uses the W47 nl "Waar of niet waar?" gloss on Q80–82 ("Verdadeiro — Juist: …" / "Falso — Fout: …") — W47 nl precedent, confirmed in the render.
- Full `.text.md` read (536 lines) — zero problems. P1 subtitle "Black Friday · Vrijdag 27 november · De grootste kortingsdag van het jaar"; P2/P3/P4/P5 "E você?" prompts in Dutch je-form; P5 plan steps in Dutch; P6 "Vul de woorden uit het kader in" + "O que o gabarito diz, wat de antwoorden zeggen:" gloss join follows core format; P7 A2/B1/B2 bridges in Dutch; P7 Erros comuns corrections in Dutch; P7 letters box shows the shortened label + NL disclosure verbatim; P7 header "A2 · A black friday" lowercase is verbatim from core text.md — not a defect.
- Visual check: all 8 rendered cards viewed 2026-11-17 ~01:55 UTC — no overflow/collision/missing image/CJK residue. P1 "In cijfers" + "In dit nummer" + "KORTOM" fit inside their boxes; P2 header gloss "de winkelweek, dag voor dag" clear of the right-side PT subtitle; P2 day-box labels clear of the Atenção note; P7 "Fouten" fits, quotes clear of the preview bar, letters box shows the fixed label + NL disclosure; P8 key dense but complete, model text (99 woorden) + Garrincha stadium photo present.

## Render

- Wait script `nl/wait_render_nl.sh` (500MB gate, 2-min poll, 48 tries, owner.txt on claim, rm owner.txt then rmdir on release). Started 2026-11-17 01:50:14 UTC; lock was free.
- Lock acquired try 1 at 01:50:14 UTC, **893 MB available** (≥500MB gate).
- render.py rc 0 at 01:50:48; lock released 01:50:48 via two-step release (verified: lock dir gone).
- webpdf.py rc 0 at 01:51:04; check_final rc 0 at 01:51:05.

### Render — fix round 2026-11-17
- Lock grabbed by tight 5 s foreground polling at 08:18:11 UTC, **1,185 MB available** (≥500 MB gate); render.py rc 0 at 08:18:31; webpdf rc 0 at 08:18:46; lock released 08:18:56 (rm owner.txt, then rmdir — verified: lock dir gone).
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~08:20 UTC): all 8 pages clean, no overflow/collision/missing image. P7 quote 2 reads "De officiële antwoorden verschenen op woensdag 18. (Página 1)" (past tense); readers' corner box complete; footer "Pagina 7 van 8".

### Render — fix round 2 2026-11-17
- Lock grabbed by tight 5 s foreground polling at 10:13:54 UTC, **848 MB available** (≥500 MB gate; one ~1.5 min window, lock held by fix-fanout-fr (de)); render.py rc 0; webpdf rc 0 (absolute tools path); lock released immediately after webpdf (rm owner.txt, then rmdir — verified: lock dir gone).
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~10:15 UTC): all 8 pages clean, no overflow/collision/missing image. P7 quote 2 reads "De officiële antwoorden verschenen op woensdag 18. (Página 1)" (past tense); readers' corner box complete; footer "Pagina 7 van 8".

## §9 fix list

1. **P7 label shortened PROACTIVELY (before the first build, de/fr/es/it precedent).** LABEL.nl was 3 sentences → "Voorbeeld van de redactie — geen echte brief. Stuur je brieven naar de redactie!" (first sentence unchanged so furniture `label_nospace` is unchanged; the "see them next issue" promise stays in the disclosure; NO space before "!" — it lesson). `disc-label.json` LABEL.nl updated to match exactly. Result: occlusion 0 flags on the first run, P7 col3 1927.5, P7 quotes max baseline 2320.17. No rebuild needed.

2. **Fix round 2026-11-17 (independent proofread, PROOF-REPORT.md D1).** P7 gold quote 2 `content7.py:121` + tables OVR `官方答案周三 18 日公布。`: "De officiële antwoorden verschijnen op woensdag 18." → "**verschenen** op woensdag 18." (past tense — gabarito published Wed 18 Nov). text.md line 437 same change. Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16 (quotes still 2×), freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion 0 flags, check_final 8/8 + words 8584/8584 + multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical. Work log: `hidden_files/w48/scratch-fanout-pt-fix/FIX-LOG.md`. (Exercise-option strings "…verschijnen op woensdag 18 november" in Q2.quarta/Q115.B/Q8.B/Q65.B deliberately unchanged — P7-only D1 scope; see FIX-LOG §1.)

3. **Fix round 2 2026-11-17 (independent proofread round 2, PROOF-REPORT.md D1+D2).** **D1:** Q84.B `content56.py:202` + scratch tables OVR `官方答案在第 3 个工作日公布`: "De officiële antwoorden verschijnen op de derde werkdag" → "**verschenen** op de derde werkdag" (the Portuguese stem is past tense "saiu"). **D2:** Q115.B `content8.py:20` + scratch tables OVR `官方答案 11 月 18 日周三公布`: "De officiële antwoorden verschijnen op woensdag 18 november" → "**verschenen** op woensdag 18 november" (same sentence as P7 gold quote 2, already past tense — P8 must match). No edition tables file exists for nl, so the OVR edit lives in the scratch tables_nl.py only. text.md untouched (neither sentence occurs in it). NOT changed (ruled legal): Q2/Q8/Q65 (stems themselves present-tense "sai"), the 2027-01-18 items, and the "(" no-space artifact (13 places, deferred to a post-family unified re-export; textmd.py not touched). Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16, freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion 0 flags, boxtitle 0 DEFECT, check_final 8/8 + words 8584/8584 + multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical. Work log: `hidden_files/w48/scratch-fanout-pt-fix2/FIX-LOG.md`.

## Accepted / observed (not defects)

- Key 116 "Individuele uitslagen verschijnen in januari 2027" (W47 nl base) vs keys 69/88/139 "De individuele uitslagen verschijnen op 18 januari 2027" (W48 OVR) — same class as de/es/it splits, both correct Dutch.
- Key 64 "foram — ser verleden tijd, meervoud: foram" from the W47 colon-form SEG `过去时复数：` → "verleden tijd, meervoud: ".
- Q139/Q140 text.md vs P8 wording split (de/fr precedent — furniture `textmd_extra` vs tables OVR; do not churn furniture.py): text.md Q139 "De individuele scores komen op 18 januari 2027." vs P8 "De individuele uitslagen verschijnen op 18 januari 2027."; text.md Q140 "De advent heeft vier zondagen." (lowercase advent — correct Dutch common-noun spelling) vs P8 "De Advent heeft vier zondagen." Both wordings are correct Dutch.
- Key 97 "prazo — prazo = deadline": "deadline" is a naturalized Dutch loanword (Van Dale) — correct.
- Key 70 "gabarito — gabarito = antwoordmodel": W47 nl precedent (标准答案 → antwoordmodel).
- P5 section D heading "VERDADEIRO OU FALSO?" with "Waar of niet waar?" glosses: W47 nl precedent (W46 pt-nl reference).
- P2 "PARA NÃO ERRAR Ezelsbruggetje": W47 nl base gloss ("ezelsbruggetje" = little mnemonic) — proven.
- P6 "antecipar vervroegen", P5 "pesar afwegen": Dutch glosses chosen for the TRI/weighing sense — correct.
- P6 head gloss joins and text.md gloss joins follow the core's format (gloss appended directly after the PT head, no space) — not a defect.

## Reproduction

```sh
S=~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-pt
V=~/workspace/weekly-git/tools/venv/bin/python
ED=~/workspace/weekly-git/production/2026-w48/2026-w48-pt-nl
python3 $S/gen_tables_nl.py            # tables_nl.py SEG 275 OVR 154
$V $S/transform.py "$ED" nl            # CJK 0
$V $S/make_gates.py "$ED" nl
cd "$ED" && $V run.py                  # TOTAL 150, 0 overflow
$V gates.py                            # 16/16
$V ~/workspace/weekly-git/tools/head_check.py $S/nl/run-nl.log
cd ~/workspace/weekly-git && tools/venv/bin/python tools/boxtitle_check.py production/2026-w48/2026-w48-pt-nl
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w48/2026-w48-pt-nl --core-svg production/2026-w48/2026-w48-pt-nl/svg --out $S/nl/freeze-nl
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w48/2026-w48-pt-nl/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w48/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w48/2026-w48-pt-nl/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w48/2026-w48-pt-nl/svg
$V $S/textmd.py ~/workspace/weekly-git/production/2026-w48/core-pt/2026-w48-pt-zh-cn.text.md "$ED" nl
$V $S/s11.py "$ED" nl
bash $S/nl/wait_render_nl.sh           # lock + 500MB gate, render.py, webpdf.py, check_final.py
```
