# WEEKLY-KIT — A Lucerna VOL.5 · PT → RU fan-out · 2026-W48

Edition: `2026-w48-pt-ru` (target pt, reader native ru).
Issue week: Mon 2026-11-23 – Sun 2026-11-29. VOL.5. 150 exercises.
Core: `~/workspace/weekly-git/production/2026-w48/core-pt/` (frozen, proofread round 2 zero problems).
Edition dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-pt-ru/`.
Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-pt/ru/`.
Tables: `gen_tables_ru.py` → `tables_ru.py` (W47 pt-ru edition-dir tables verbatim as base, SEG 222 / OVR 55, + W48 NEW_SEG 55 / NEW_OVR 100; final SEG 275 / OVR 155; no SEG/OVR OVERRIDE collisions except the deliberate top-strip fix below). There is no W47 scratch tables_ru.py — the edition-dir copy is the only (and authoritative) base.
Build 2 is the final build (build 1 had one real defect, fixed; see §9).

## §1 Final files (build 2; fix round 2 re-rendered 2026-11-17 ~10:22 UTC — see §9 item 5)
- Print PDF `A-Lucerna-VOL5.pdf`: 13,725,974 bytes, SHA-256 `406987d320db75893f732aadfb05413fed12adcc06dd08fade3bd442980a9041`.
- Web PDF `2026-w48-pt-ru.web.pdf`: 1,265,304 bytes (54,171 text bytes), SHA-256 `9e8be2eff2cc2f1f8e382a6f9d6e8623ab0b7f05e58764a267791e7654fc60f4`.
- Text `2026-w48-pt-ru.text.md`: 38,985 bytes, SHA-256 `64f63bb207a7309dd90de74c6cff8840c706398447c11c136c2158a5e69eba95` (unchanged by fix round 2 — the two D sentences are not in text.md).
- `ABSTRACT.txt`: Russian one-liner, 578 bytes (rewritten after the rebuild; the rebuild restores the core's Chinese ABSTRACT).
- SUPERSEDED fix round 2026-11-17 ~08:23 UTC: print 13,725,965 bytes SHA-256 `0882d2182b96aea1c9749f45cee087c1b4874030a6821516b045baa4c3f9e537`; web 1,265,286 bytes SHA-256 `8ae0bdc06039b4a61499e5bfe8af68d209f905dfe85998da08fc981c65baafff`; text 38,985 bytes SHA-256 `64f63bb207a7309dd90de74c6cff8840c706398447c11c136c2158a5e69eba95`.
- Render: lock acquired try 2 at 02:21:41 UTC, **1,257 MB available** (≥500 MB gate); render.py rc 0 at 02:22:03; lock released 02:22:03 via two-step release (rm owner.txt, then rmdir); webpdf rc 0 at 02:22:19.
- check_final: pages 8/8, words 8145/8145, multiset-diff 0, P8 min font 9.75pt (600 spans, 1,353 words).
- Render (fix round): lock grabbed by tight 5 s foreground polling at 08:21:59 UTC, **1,058 MB available** (≥500 MB gate); render.py rc 0 at 08:22:27; webpdf rc 0 at 08:22:57; lock released 08:23:07 (rm owner.txt, then rmdir — verified: lock dir gone).
- Render (fix round 2): lock grabbed at first 5 s-poll try at 10:21:40 UTC, **1,389 MB available** (≥500 MB gate); render.py rc 0; webpdf rc 0 (absolute tools path); lock released immediately after webpdf (rm owner.txt, then rmdir — verified: lock dir gone).

## §2 Gates (build 2, all measured)
- transform: CJK 0 in all build sources (40 MISSING OVR warnings, all W47-only literals — expected).
- run.py: TOTAL 150 (by page 10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- head_check.py: PASS, 0 defects.
- gates.py: 16/16 PASS (P7 quotes max baseline 2378.67).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE, 0 marginal (36 titles, 543 body lines — Russian wraps more; the count scales with text runs, not a defect).
- freeze.py baseline (tools/venv/bin/python): 8/8 SVGs byte-identical; core integrity re-hashed OK. (Plain python3 ABORTS: wrong Pillow — always use the venv.)
- p8.py extract: 150/150; compare vs core P8 SVG: CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137,138] only (expected E-translation answers).
- occlusion_audit.py: 0 flags (selftest OK).
- textmd.py: CJK 0, 150/150 question numbers, 51/536 lines changed.
- §1.1 scan (s11.py): paper #fbfaf6 ×8, gold/brick-red/near-black 0, "double" 0, VOL.5 ×9, VOL.4 ×2 (both inside the P7 disclosure, allowed), badges A2 45 / B1 592 / B2 37 (B1 is a text-run count, not a badge count — it scales with wrapped lines; core P1 has 63 vs ru 79 for the same reason), fullwidth-space U+3000 ×122, CJK 3 (moth logo `<title>Lucerna 三色蛾</title>` only, inherited from the core).
- SVG-text scan (3,233 lines): CJK 1 line (moth logo title only); US-order dates 0; colon-no-space 0; double spaces 0; space-before-"!" 0 (the one hit in build 1 was a false positive from the dump separator; verified 0 text elements contain " !").
- 150 keys checked one by one from the P8 SVG (`ru/p8-keys-ru.txt`, byte-identical to build 1) — all correct Russian. 137 "Пятница, 27 ноября, — это Чёрная пятница. — Смотри заголовок на странице 1"; 138 "Бразилия проиграла Японии 2:3. — perder para = проиграть"; 139 "individual = индивидуальный"; 140 "tem = иметь"; 149 "obrigado = спасибо"; 150 model text (99 слов).
- Full `.text.md` read (536 lines) — zero problems. Visual check: all 8 cards viewed 2026-11-17 ~02:25 UTC — no overflow/collision/missing image/CJK residue; P1 top strip fixed (see §9); P2 header gloss clear of the right-side PT subtitle; P7 "Ошибки" fits, quotes clear of the preview bar, letters box shows the shortened label + RU disclosure verbatim; P8 key dense but complete, model text (99 слов) + Garrincha stadium photo present.

### §2b Gates — fix round 2026-11-17 (D1+D2, see §9 item 4)
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- gates.py: 16/16 PASS (FAILURES: none; gold quotes still 2×).
- freeze.py baseline: 8/8 SVGs byte-identical.
- p8.py extract: 150/150; compare vs core P8 SVG: CLEAN, missing=[] extra=0, keydiff=[137, 138] (expected).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE (36 titles, 543 body lines).
- check_final.py: pages 8/8, words 8145/8145, multiset-diff 0, P8 min font 9.75pt (600 spans, 1,353 words).
- pdftotext: raw 54,179/54,179 bytes, layout 111,178/111,178 bytes, diff 0 lines. "Официальные ответы вышли в среду, 18-го." 1× in print + 1× in web; old "выходят в среду, 18-го" 0×. D2 label "Присылай свои письма в редакцию!" 1× each, old "Присылайте…" 0×; prompt "Есть ли у тебя дома…" 1× each, old "у вас" 0×.
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~08:24 UTC): all 8 pages clean, no overflow/collision/missing image. P7 quote 2 reads "Официальные ответы вышли в среду, 18-го. (Página 1)" (past tense); readers' corner label "Присылай свои письма в редакцию!" fits the box; footer "Страница 7 из 8".

### §2c Gates — fix round 2 2026-11-17 (D1+D2, see §9 item 5)
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- gates.py: 16/16 PASS (FAILURES: none; gold quotes still 2×).
- freeze.py baseline: 8/8 SVGs byte-identical; direct sha256 re-run check also 8/8 stable.
- p8.py extract: 150/150; compare vs core P8 SVG: CLEAN, missing=[] extra=0, keydiff=[137, 138] (expected).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE (36 titles, 543 body lines).
- check_final.py: pages 8/8, words 8145/8145, multiset-diff 0, P8 min font 9.75pt (600 spans, 1,353 words).
- pdftotext: raw 54,171/54,171 bytes, layout 111,172/111,172 bytes, diff 0 lines. P8 key lines in print + web text layers: "84. B — Официальные ответы вышли на третий рабочий день" 1× each, "115. B — Официальные ответы вышли в среду, 18 ноября" 1× each; old "выходят на третий рабочий день" 0×, old "115. B … выходят" 0×. The remaining "выходят в среду, 18 ноября" hits are the legal exercise items (2.quarta, 8.B, 65.B — stems present-tense "sai"). P7 gold quote 2 still past tense ("вышли в среду, 18-го") 1× in print + web p. 7. Sorted-line diff vs the fix-round build: exactly the 2 intended key lines changed, nothing else. text.md NOT re-exported (D sentences not in text.md; SHA unchanged). NOTE: the ru P8 SVG splits key-line text into word-level <text> nodes, so the SVG check reads the joined node text (84.B/115.B both past tense "вышли"), not a whole-string grep.
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~10:24 UTC): all 8 pages clean, no overflow/collision/missing image. P7 quote 2 reads "Официальные ответы вышли в среду, 18-го. (Página 1)" (past tense); readers' corner label "Присылай свои письма в редакцию!" fits the box; footer "Страница 7 из 8".

## §3 Russian tables notes
- `官方答案` → "официальные ответы" ("ключи ответов" is W47 ru for 标准答案 — the same split as de). Bare `官方答案` deliberately NOT a SEG: all W48 occurrences covered by whole-literal OVRs or W47 ru base fragments. NOTE the W47 ru base fragment `官方答案由` → "Официальные ответы, от" would corrupt the bare literal, so `官方答案由 Inep 公布` is a whole-literal NEW_OVR → "Официальные ответы публикует Inep".
- `错：` added as NEW_SEG "Неверно: " (W47 ru has it only inside whole-literal OVRs); `对：` → "Верно: " already W47 ru SEG.
- `现在时` → "настоящее время", `过去时` → "прошедшее время" added as NEW_SEG (W47 ru has only the colon forms "настоящее время: " / "прошедшее время: " / "прошедшее время, множественное число: " — the colon forms win longest-first, e.g. P8 key 64 "foram — ser прошедшее время, множественное число: foram").
- `将来时` / `虚拟式将来` already in the W47 ru base with identical values (harmless duplicates in NEW_SEG).
- Verb notes in W47 ru comma style with "форма X" (15 OVRs; the W47 ru base already holds many other verb-note whole-literal OVRs, none colliding).
- Instructions in informal ты ("Напиши два предложения и пришли нам", "Дополни ...", "Заполни ..."); label keeps its вы form ("Присылайте ...", W47 label register).
- `周四 美国感恩节` shortened to "Четверг: День благодарения" (2 lines; PT label already says "nos EUA" — de precedent). P2 header gloss kept short per the it lesson (`购物周日程` → "неделя покупок").
- Scores in Russian prose use the colon form (3:2, 2:3 — Russian sports convention); the P1 numbers-line parenthetical keeps "3–2" to match the frozen "3–2 —" prefix.
- 5 date OVRs SKIPPED (fr/nl precedent): the W47 ru base already has them correct in day-month order.

## §4 P7 label (proactive shortening, de/fr/es/it/nl precedent)
LABEL.ru was 3 sentences ("...Присылайте свои письма в редакцию — и читайте их в следующем номере!") → "Пример редакции — не настоящее письмо. Присылайте свои письма в редакцию!" (first sentence unchanged so furniture `label_nospace` = `Примерредакции—ненастоящееписьмо` is unchanged; the "see them next issue" promise stays in the disclosure; NO space before "!" — it lesson). `disc-label.json` LABEL.ru updated to match exactly. Result: occlusion 0 flags on the FIRST run; P7 col3 ends 1986.0 (build 1; same as it), P7 quotes max baseline 2378.67.

## §5 Accepted findings (not defects)
- Key 116 "Личные результаты публикуются в январе 2027 года" (W47 ru base) vs keys 69/88/139 "Личные результаты выйдут 18 января 2027 года" (W48 OVR) — same class as the de/es/it/nl splits, both correct Russian.
- Key 68 "Число правильных ответов — не оценка, TRI определяет оценку" and key 81 "официальные ответы публикует Inep, а не курсы" are W47 ru base renderings — kept verbatim.
- Key 70 "gabarito = ключи ответов" (W47 ru precedent for 标准答案); key 97 "prazo = крайний срок"; key 100 "chute = ответ наугад".
- Q139/Q140 text.md vs P8 wording split (de/fr precedent — furniture textmd_extra vs tables OVR): text.md "Индивидуальные результаты выходят 18 января 2027 года." / "В Адвенте четыре воскресенья." vs P8 "individual = индивидуальный" / "tem = иметь" — both correct, do not churn furniture.py.
- P7 header "A2 · A black friday" lowercase is verbatim from core text.md — not a defect.
- P6 "O que o gabarito diz, что говорят ответы:" gloss join follows the core's text.md format.
- B1 badge-colour count 592 (vs 500 for the Latin editions) is a text-run count, not a badge count — it scales with wrapped lines; verified per-page against the core (core P1 63 vs ru 79).
- boxtitle 36 titles / 543 body lines (vs 24–26 / 261–269 for the Latin editions) — same cause (more wrapped lines in Russian); 0 DEFECT, 0 OBSERVE.

## §6 F-MAIL
No real letters arrived. P7 prints the labeled editor example + the RU disclosure verbatim (VOL.4 → VOL.6 carry). No letter fabricated, no email checked.

## §7 Reproduction
```
cd scratch-fanout-pt
python3 gen_tables_ru.py            # tables_ru.py SEG 275 / OVR 155
ED=~/workspace/weekly-git/production/2026-w48/2026-w48-pt-ru
rm -rf $ED && cp -a ~/workspace/weekly-git/production/2026-w48/core-pt $ED
rm -f $ED/2026-w48-pt-zh-cn.text.md $ED/2026-w48-pt-zh-cn.web.pdf
cp tables_ru.py transform.py furniture.py make_gates.py $ED/
python3 transform.py $ED ru        # CJK 0
cd $ED && python3 make_gates.py $ED ru && python3 run.py   # TOTAL 150
python3 ~/workspace/weekly-git/tools/head_check.py <run.log>
python3 gates.py                    # 16/16
python3 ~/workspace/weekly-git/tools/boxtitle_check.py $ED
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/freeze.py baseline --build $ED --core-svg $ED/svg --out <scratch>/ru/freeze-ru2
python3 ~/workspace/weekly-git/tools/p8.py extract --p8 svg/p8-avaliacao.svg --total 150
python3 ~/workspace/weekly-git/tools/p8.py compare --core-p8 <core>/svg/p8-avaliacao.svg --edition-p8 svg/p8-avaliacao.svg --total 150
python3 ~/workspace/weekly-git/tools/occlusion_audit.py ./svg
python3 <scratch>/textmd.py <core>/2026-w48-pt-zh-cn.text.md $ED ru
python3 <scratch>/s11.py $ED ru
# render under the lock (wait_render_ru.sh: 500MB gate, 2-min poll, owner.txt, two-step release), then webpdf + check_final
```

## §8 Superseded build 1 files
Build 1 (rendered 2026-11-17 02:11–02:12 UTC, 1,101 MB available): print `A-Lucerna-VOL5.pdf` 13,726,015 bytes, SHA-256 `544f7c317d16a952add6b2270f3d5b46e18e99265276a5dd6b508c1a4fce8749`; web `2026-w48-pt-ru.web.pdf` 1,265,318 bytes (54,204 text bytes), SHA-256 `16a55a812816b021001a5bbc5d23d647049904f06b008f35dde47593a24caf89`. Superseded by build 2 — same text.md (byte-identical), same P8 keys, only the P1 top strip differs.

## §9 Fix list
1. **P1 top-strip gloss collision (build 1 → build 2, the only rebuild cause).** Build 1 visual check caught it: the W47 SEG `'读巴西人正在读的葡萄牙语'` → "Португальский, читаемый в Бразилии" (35 chars) is 6.3 units too long at W48's 17pt letter-spacing 1.7 — its tail "Бразилии" (ends 1423.0) overlaps the "S" of "SEMANA DE 23 A 29 DE NOVEMBRO DE 2026" (x=1416.7); confirmed on a 4× zoomed crop of the card (the "и" and "S" merge). All gates missed it ("same-baseline ink collisions = 0" passed — the gates check does not cover the top strip). In W47 the same gloss shipped fine (letter-spacing 1.0, ~20-unit gap). The other 6 completed editions were measured the same way and all have 28–70 units of clearance — ru-specific (Cyrillic is wider). Fix: NEW_SEG override → "Португальский из Бразилии" (natural Russian, keeps the Brazil sense; full line "Каждую неделю Португальский из Бразилии"). Build 2 gap measured 44.4 units and confirmed clean on the zoomed card. Lesson: the P1 top-strip gloss needs a numeric gap check like the P2 header gloss (it lesson) — the gates' collision check is blind to it.
2. **P7 label shortened proactively** (see §4) — no rebuild needed, occlusion 0 flags first run.
3. **"!" spacing checked** (it lesson): 0 text elements contain " !" in the SVGs; the label is "редакцию!" with no space.
4. **Fix round 2026-11-17 (independent proofread, PROOF-REPORT.md D1+D2).** **D1:** P7 gold quote 2 `content7.py:121` + tables OVR `官方答案周三 18 日公布。`: "Официальные ответы выходят в среду, 18-го." → "**вышли** в среду, 18-го." (past tense — gabarito published Wed 18 Nov). text.md line 437 same change. **D2:** P7 readers' corner label `content7.py:104,110` + tables_ru.py:334: "Присылайте свои письма в редакцию!" (вы) → "**Присылай свои письма в редакцию!**" (ты, matching all other E VOCÊ prompts); one prompt `content34.py:49,55` + tables_ru.py:340: "Есть ли у вас дома…?" → "**у тебя** дома…?". text.md lines 413 (label) and 173 (prompt) same changes. Label is 2 chars shorter; P7 geometry re-verified: occlusion 0 flags, visual crop confirms the label fits the box. Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16 (quotes still 2×), freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion 0 flags, check_final 8/8 + words 8145/8145 + multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical. Work log: `hidden_files/w48/scratch-fanout-pt-fix/FIX-LOG.md`. (No exercise-option strings carried the old forms in Russian — old-string counts are 0× everywhere, unlike the Latin editions; see FIX-LOG §1.)

5. **Fix round 2 2026-11-17 (independent proofread round 2, PROOF-REPORT.md D1+D2).** **D1:** Q84.B `content56.py:202` + tables OVR `官方答案在第 3 个工作日公布` (edition tables_ru.py:404 + scratch tables_ru.py:404): "Официальные ответы выходят на третий рабочий день" → "**вышли** на третий рабочий день" (the Portuguese stem is past tense "saiu"). **D2:** Q115.B `content8.py:20` + tables OVR `官方答案 11 月 18 日周三公布` (edition tables_ru.py:375 + scratch tables_ru.py:375): "Официальные ответы выходят в среду, 18 ноября" → "**вышли** в среду, 18 ноября" (same sentence as P7 gold quote 2, already past tense — P8 must match). text.md untouched (neither sentence occurs in it). NOT changed (ruled legal): Q2/Q8/Q65 (stems themselves present-tense "sai"), the 2027-01-18 items, and the "(" no-space artifact (deferred to a post-family unified re-export; textmd.py not touched). Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16, freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion 0 flags, boxtitle 0 DEFECT, check_final 8/8 + words 8145/8145 + multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical. Work log: `hidden_files/w48/scratch-fanout-pt-fix2/FIX-LOG.md`.
