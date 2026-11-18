# WEEKLY-KIT — A Lucerna VOL.5 · PT → JA fan-out · 2026-W48

Edition: `2026-w48-pt-ja` (target pt, reader native ja).
Issue week: Mon 2026-11-23 – Sun 2026-11-29. VOL.5. 150 exercises.
Core: `~/workspace/weekly-git/production/2026-w48/core-pt/` (frozen, proofread round 2 zero problems).
Edition dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-pt-ja/`.
Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-pt/ja/`.
Tables: `gen_tables_ja.py` → `tables_ja.py` (W47 pt-ja edition-dir tables verbatim as base, SEG 222 / OVR 55, + W48 NEW_SEG 53 / NEW_OVR 99; final SEG 275 / OVR 154; one deliberate OVR OVERRIDE — the W48 LABEL.ja from disc-label.json replaces the W47 ja label OVR line 296). There is no W47 scratch tables_ja.py — the edition-dir copy is the only (and authoritative) base.
First build, no rebuild needed.

## §1 Final files (first build; fix round 2 re-rendered 2026-11-17 ~10:36 UTC — see §8)
- Print PDF `A-Lucerna-VOL5.pdf`: 16,568,115 bytes, SHA-256 `774a850e98532548661bc66817df7ebb236a38494438c00d43ce99177364725c`.
- Web PDF `2026-w48-pt-ja.web.pdf`: 1,490,539 bytes (48,113 text bytes), SHA-256 `7368489501b39514b4e7cea33260d4b49a86d1482e573ebf9fa2dd7664606a48`.
- Text `2026-w48-pt-ja.text.md`: 37,615 bytes, SHA-256 `9a66ff6d43eb7383716d463a4a08aa411957a809641efc2e907b88e37a834196` (unchanged by fix round 2 — the two D sentences are not in text.md).
- `ABSTRACT.txt`: Japanese one-liner, 425 bytes.
- SUPERSEDED fix round 2026-11-17 ~08:28 UTC: print 16,568,110 bytes SHA-256 `0bc6fd6cce444e8a0232fe2434934f8b12699e889b561655df8ee74e44d8b5e5`; web 1,490,537 bytes SHA-256 `19c004d80fe44b2c3aac773e3924d2b1b26180a29f61dd9abf48d382a8cb5cba`; text 37,615 bytes SHA-256 `9a66ff6d43eb7383716d463a4a08aa411957a809641efc2e907b88e37a834196`.
- Render: lock acquired try 4 at 02:39:09 UTC, **953 MB available** (≥500 MB gate); render.py rc 0 at 02:39:43; lock released 02:39:43 via two-step release (rm owner.txt, then rmdir); webpdf rc 0 at 02:40:18.
- check_final: pages 8/8, words 6938/6938, multiset-diff 0, P8 min font 10.125pt (635 spans, 754 words — ja uses the larger P8 key size, p8_keys_small=False).
- Render (fix round): lock grabbed by tight 5 s foreground polling at 08:27:21 UTC, **927 MB available** (≥500 MB gate); render.py rc 0 at 08:27:45; webpdf rc 0 at 08:28:10; lock released 08:28:21 (rm owner.txt, then rmdir — verified: lock dir gone).
- Render (fix round 2): lock grabbed by tight 5 s foreground polling at 10:35:04 UTC, **619 MB available** (≥500 MB gate; ~3 min wait, lock held by proof-fanout-es-r2); render.py rc 0; webpdf rc 0 (absolute tools path); lock released immediately after webpdf (rm owner.txt, then rmdir — verified: lock dir gone).
- Print PDF is 16.5 MB (vs ~13.5 MB for the Latin editions) because the embedded CJK font subsets are larger; the core print PDF is 15,253,358 bytes, so this is in range. The web PDF (1.49 MB) is well under the 7 MB push limit.

## §2 Gates (all measured 2026-11-17)
- transform: 40 MISSING OVR warnings, all W47-only literals — expected. (No CJK-0 line for ja: the transform's CJK assert is skipped for CJK reader languages, since Japanese text itself contains CJK chars. The coverage check for ja is the full text.md read + 150-key check + the simplified-only-character probe below.)
- run.py: TOTAL 150 (by page 10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE. — **CORRECTION (fix round 2026-11-17): the first build DID warn** `!! FLOW OVERFLOW [P8-keys] col 3 y=2566 need 16 bottom 2560` (row 150 baseline y=2573.5, ~13.5 units past the flow bottom); the "0 FLOW OVERFLOW" recorded here was wrong. Fixed in the fix round (content8.py:140 key rows `lh=1.16` → `lh=1.10`); the fix-round rebuild reports 0 warnings — see §2b/§8.
- head_check.py: PASS, 0 defects.
- gates.py: 16/16 PASS (P7 quotes max baseline 2349.67).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE, 0 marginal (30 titles, 384 body lines).
- freeze.py baseline (tools/venv/bin/python): 8/8 SVGs byte-identical; core integrity re-hashed OK. (Plain python3 ABORTS: wrong Pillow — always use the venv.)
- p8.py extract: 150/150; compare vs core P8 SVG: CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137,138] only (expected E-translation answers).
- occlusion_audit.py: 0 flags first run (selftest OK).
- textmd.py: 150/150 question numbers, 51/536 lines changed; header in Japanese.
- §1.1 scan (s11.py): paper #fbfaf6 ×8, gold/brick-red/near-black 0, "double" 0, VOL.5 ×9, VOL.4 ×2 (both inside the P7 disclosure, allowed), badges A2 45 / B1 493 / B2 37 (B1 is a text-run count — it scales with wrapped lines), fullwidth-space U+3000 ×122, CJK 262 chars in SVGs — EXPECTED: the explanation layer is Japanese (kanji/kana), so CJK chars are the content, not residue.
- SVG-text scan (2,412 lines): US-order dates 0; halfwidth-colon-no-space 0; double spaces 0; 0 lines containing simplified-only probe characters (说话读让给还从为对个们时发国会来东对) — no untranslated Chinese residue detectable.
- P7 geometry: label is 2 lines (baselines 1662.59 / 1690.99), FRASES head at 1997.0 — same as the fixed fr/es builds. The 3-sentence label did NOT need shortening (Japanese is compact).
- P1 top-strip gap (ru lesson): measured 113.8 units with the real Noto Sans CJK font — plenty clear.
- 150 keys checked one by one from the P8 SVG (`ja/p8-keys-ja.txt`) — all correct Japanese. 137 "11月27日金曜日はブラックフライデーです。— 1ページの見出しを見よう"; 138 "ブラジルは日本に2対3で負けました。— perder para = 負ける"; 139 "individual = 個人の"; 140 "tem = ある"; 149 "obrigado = ありがとう"; 150 model text (99語).
- Full `.text.md` read (536 lines) — zero problems. Visual check: all 8 cards viewed 2026-11-17 ~02:45 UTC — no overflow/collision/missing image/Chinese residue; P1 top strip clear, "数字" + "今号の内容" + "短報" fit; P2 header gloss clear of the right-side PT subtitle; P2 day-box labels clear of the Atenção note; P7 "よくある間違い" fits, quotes clear of the preview bar, letters box shows the 3-sentence label + JA disclosure verbatim; P8 key dense but complete, model text (99語) + stadium photo present.

### §2b Gates — fix round 2026-11-17 (D1 P8-keys + D1 P7 tense + D3, see §8)
- run.py: TOTAL 150, **0 FLOW OVERFLOW, 0 HEAD TOO WIDE** (`flow[P8-keys] ended col 3/3 y=2470 (bottom 2560)`).
- gates.py: 16/16 PASS (FAILURES: none; gold quotes still 2×).
- freeze.py baseline: 8/8 SVGs byte-identical.
- p8.py extract: 150/150; compare vs core P8 SVG: CLEAN, missing=[] extra=0, keydiff=[137, 138] (expected).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE (30 titles, 384 body lines).
- check_final.py: pages 8/8, words 6938/6938, multiset-diff 0, P8 min font 10.125pt (635 spans, 754 words).
- pdftotext: raw 48,107/48,107 bytes, layout 107,576/107,576 bytes, diff 0 lines. "公式の解答は11月18日水曜日に発表されました" 1× in print + 1× in web; the 9 remaining "発表されます" hits are exercise items (Q115.B, 2.quarta, 116.A, 8.B, 84.B, … — other sentences, e.g. individual scores in Jan 2027), deliberately unchanged (P7-only D1 scope). Fullwidth "；" 0× in print + web; fixed gloss "特売、割引、割引商品" 1× each.
- Visual (contact sheet + P7 lower-half crop + P8 bottom crop + P1 word-box crop, 2026-11-17 ~08:29 UTC): all 8 pages clean, no overflow/collision/missing image. P7 quote 2 reads "公式の解答は11月18日水曜日に発表されました。(Página 1)" (past tense); P8 row 150 "150. ✓ 模範文はこのページのHの部分にあります (99語）" fully visible with clear footer clearance; P1 word box reads exactly "a oferta = 特売、割引、割引商品。"; footer "7ページ（全8ページ）".

### §2c Gates — fix round 2 2026-11-17 (D1+D2, see §8)
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE (P8-keys `lh=1.10` fix from round 1 intact — content8.py:140).
- gates.py: 16/16 PASS (FAILURES: none; gold quotes still 2×).
- freeze.py baseline: 8/8 SVGs byte-identical; direct sha256 re-run check also 8/8 stable.
- p8.py extract: 150/150; compare vs core P8 SVG: CLEAN, missing=[] extra=0, keydiff=[137, 138] (expected).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 0 OBSERVE (30 titles, 384 body lines).
- check_final.py: pages 8/8, words 6938/6938, multiset-diff 0, P8 min font 10.125pt (635 spans, 754 words).
- pdftotext: raw 48,113/48,113 bytes, layout 107,581/107,581 bytes, diff 0 lines. P8 key lines in print + web text layers: "84. B — 公式の解答は平日で数えて3日目に発表されました" 1× each, "115. B — 公式の解答は11月18日水曜日に発表されました" 1× each; old "平日で数えて3日目に発表されます" 0×, old "115. B … 発表されます" 0×. The remaining "発表されます" hits are the legal items (Q2 vocab, Q8.B, Q65.B — stems present-tense "sai"; Q69.B/Q88.B/Q116.A/Q139 — 2027-01-18, future). P7 gold quote 2 still past tense ("発表されました") 1× in print + web p. 7. Sorted-line diff vs the fix-round build: exactly the 2 intended key lines changed, nothing else. text.md NOT re-exported (D sentences not in text.md; SHA unchanged). NOTE: the ja P8 SVG splits key-line text into word-level <text> nodes, so the SVG check reads the joined node text, not a whole-string grep. NOTE 2: the shared apply script's "new string must not already exist" assertion tripped on the ja Q115 OVR edit — the P7 gold OVR (tables_ja.py:408) legitimately contains the same sentence with a trailing "。" — the edition + scratch OVRs (:374 Q115, :403 Q84) were fixed manually by exact line/key, and a re-run of run.py produced byte-identical SVGs (the content*.py values are authoritative at render time).
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~10:37 UTC): all 8 pages clean, no overflow/collision/missing image. P7 quote 2 reads "公式の解答は11月18日水曜日に発表されました。(Página 1)" (past tense); readers' corner box complete; footer "7ページ（全8ページ）".

## §3 Japanese tables notes
- `官方答案` → "公式の解答" ("模範解答" is W47 ja for 标准答案 — the same split as de/ru). Bare `官方答案` deliberately NOT a SEG: all W48 occurrences covered by whole-literal OVRs or W47 ja base fragments. NOTE the W47 ja base fragment `官方答案由` → "公式の解答は" would corrupt the bare literal, so `官方答案由 Inep 公布` is a whole-literal NEW_OVR → "公式の解答を発表するのは Inep です".
- `錯：` added as NEW_SEG "間違い：" (W47 ja has it only inside whole-literal OVRs); `対：` → "正しい：" already W47 ja SEG.
- `现在时` → "現在形", `过去时` → "過去形" added as NEW_SEG (W47 ja has only the colon forms "現在形：" / "過去形：" / "過去形、複数：" — the colon forms win longest-first, e.g. P8 key 64 "foram — ser 過去形、複数：foram").
- `将来时` / `虚拟式将来` already in the W47 ja base with identical values (harmless duplicates in NEW_SEG).
- Verb notes in W47 ja comma style with "、" and "Yの形：" (15 OVRs; the W47 ja base already holds many other verb-note whole-literal OVRs, none colliding).
- Instructions in polite です/ます form ("2 文書いて送ってください", "〜で補おう"); label keeps its polite form.
- Japanese keeps native punctuation (transform PUNCT={} for ja), so NEW values use fullwidth ：、。 where the source does. Scores use the Japanese form (3対2, 2対3). Advent is アドベント (katakana, widely understood); the wreath is アドベントリース (リース).
- `周四 美国感恩节` shortened to "木曜日：感謝祭" (2 lines; PT label already says "nos EUA" — de precedent). P2 header gloss kept short per the it lesson (`购物周日程` → "買い物の週").
- 5 date OVRs SKIPPED (fr/nl/ru precedent): the W47 ja base already has them correct in day-month order.

## §4 P7 label (NOT shortened — checked, not assumed)
LABEL.ja stays at 3 sentences ("編集部の作例です。実際の手紙をお待ちしています。次号でご紹介します。") — Japanese is compact (~40 chars, 2 lines in the letters box), P7 col3 geometry matches the fixed fr/es builds, and occlusion is 0 flags on the first run. The de/fr/es/it/nl/ru shortening rule applies to long-form Latin/Cyrillic labels; it does not transfer to Japanese. The W48 LABEL.ja from disc-label.json is authoritative (it differs from the W47 ja label OVR line 296, which is overridden).

## §5 Accepted findings (not defects)
- Key 116 "個人の成績は2027年1月に発表されます" (W47 ja base) vs keys 69/88/139 "個人の成績は2027年1月18日に発表されます" (W48 OVR) — same class as the de/es/it/nl/ru splits, both correct.
- Key 68 "正解の数は得点ではありません，TRI 成績を決めます" and key 81 "公式の解答を発表するのは Inep です。予備校ではありません" are W47 ja base renderings — kept verbatim (note the halfwidth "," in key 68 is in the W47 ja base value itself).
- Key 70 "gabarito = 模範解答" (W47 ja precedent for 标准答案); key 97 "prazo = 締め切り"; key 99 "coerência = 一貫性"; key 100 "chute = あてずっぽうの答え".
- Q139/Q140 text.md vs P8 wording split (de/fr precedent — furniture textmd_extra vs tables OVR): text.md Q140 uses "待降節には4つの主日があります。" (待降節 is the correct Catholic term for Advent) while the P8 key 140 uses "アドベント" — both correct Japanese for Advent, the exercise works either way; do not churn furniture.py. Text.md Q139 "個人の成績は2027年1月18日に発表されます。" matches the P8 key 139.
- P1 subtitle text.md "1年で最大の割引の日" (furniture textmd_extra) vs SVG "一年でいちばん割引が大きい日" (tables OVR) — same tolerated split class.
- P7 header "A2 · A black friday" lowercase is verbatim from core text.md — not a defect.
- P6 "O que o gabarito diz, 解答が言っていること:" gloss join follows the core's text.md format.
- P5 note "pesar はかりにかける" and P4 note "o título 優勝/タイトル" are W47 ja base values — kept verbatim.
- B1 badge-colour count 493 (vs 500 for the Latin editions) is a text-run count, not a badge count — it scales with wrapped lines.
- boxtitle 30 titles / 384 body lines (vs 24–26 / 261–269 for the Latin editions) — same cause (more wrapped lines in Japanese); 0 DEFECT, 0 OBSERVE.

## §6 F-MAIL
No real letters arrived. P7 prints the labeled editor example + the JA disclosure verbatim (VOL.4 → VOL.6 carry). No letter fabricated, no email checked.

## §7 Reproduction
```
cd scratch-fanout-pt
python3 gen_tables_ja.py            # tables_ja.py SEG 275 / OVR 154
ED=~/workspace/weekly-git/production/2026-w48/2026-w48-pt-ja
rm -rf $ED && cp -a ~/workspace/weekly-git/production/2026-w48/core-pt $ED
rm -f $ED/2026-w48-pt-zh-cn.text.md $ED/2026-w48-pt-zh-cn.web.pdf
cp tables_ja.py transform.py furniture.py make_gates.py $ED/
python3 transform.py $ED ja        # 40 MISSING OVR (W47-only, expected)
cd $ED && python3 make_gates.py $ED ja && python3 run.py   # TOTAL 150
python3 ~/workspace/weekly-git/tools/head_check.py <run.log>
python3 gates.py                    # 16/16
python3 ~/workspace/weekly-git/tools/boxtitle_check.py $ED
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/freeze.py baseline --build $ED --core-svg $ED/svg --out <scratch>/ja/freeze-ja
python3 ~/workspace/weekly-git/tools/p8.py extract --p8 svg/p8-avaliacao.svg --total 150
python3 ~/workspace/weekly-git/tools/p8.py compare --core-p8 <core>/svg/p8-avaliacao.svg --edition-p8 svg/p8-avaliacao.svg --total 150
python3 ~/workspace/weekly-git/tools/occlusion_audit.py ./svg
python3 <scratch>/textmd.py <core>/2026-w48-pt-zh-cn.text.md $ED ja
python3 <scratch>/s11.py $ED ja
# render under the lock (wait_render_ja.sh: 500MB gate, 2-min poll, owner.txt, two-step release), then webpdf + check_final
```

## §8 Fix list (fix round 2026-11-17, independent proofread PROOF-REPORT.md)
1. **P8-keys FLOW OVERFLOW (D1).** First build warned `!! FLOW OVERFLOW [P8-keys] col 3 y=2566 need 16 bottom 2560` — row 150 ("150. ✓ 模範文はこのページのHの部分にあります (99語）") baseline y=2573.5, ~13.5 units past the flow bottom 2560 (core max content y=2535.6, ko 2548.7, both in range). The row was fully visible with footer clearance, so no content was lost, but per SOP §7 a warning must be fixed, not ignored. Fix: `content8.py:140` key rows `lh=1.16` → `lh=1.10`, font size unchanged 13.5u (=10.125pt). Rebuild: `flow[P8-keys] ended col 3/3 y=2470 (bottom 2560)`, 0 warnings; P8 still 150/150, min font still 10.125pt; row 150 confirmed visually with footer clearance. **KIT correction:** this KIT's §2 first-build line wrongly claimed "0 FLOW OVERFLOW" — corrected above to record the warning honestly.
2. **P7 gold quote 2 tense (D1).** `content7.py:121` + tables OVR `官方答案周三 18 日公布。`: "公式の解答は11月18日水曜日に発表されます。" → "**発表されました。**" (past tense — gabarito published Wed 18 Nov). text.md line 437 same change.
3. **Fullwidth ； → 、 (D3).** Two gloss lines: `content12.py:112` (P1 word box) "特売、割引；割引商品。" → "特売、割引、割引商品。"; `content7.py:90,96` (P7 word box) "割引商品、特売；ブラックフライデー：…" → "…、特売、ブラックフライデー：…"; plus 2 new OVR entries in tables_ja.py mapping the core Chinese lines → fixed Japanese, for text.md lines 52/407. Verified 0 "；" in any ja SVG and in print/web text; P1 box reads exactly "a oferta = 特売、割引、割引商品。".
- Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16 (quotes still 2×), freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion 0 flags, check_final 8/8 + words 6938/6938 + multiset-diff 0 + P8 min 10.125pt, pdftotext print/web identical. Work log: `hidden_files/w48/scratch-fanout-pt-fix/FIX-LOG.md`. (Exercise-option strings "…発表されます" in Q115.B/Q2.quarta/Q116.A/Q8.B/Q84.B/… deliberately unchanged — P7-only D1 scope; see FIX-LOG §1.)

4. **Fix round 2 2026-11-17 (independent proofread round 2, PROOF-REPORT.md D1+D2).** **D1:** Q84.B `content56.py:202` + tables OVR `官方答案在第 3 个工作日公布` (edition tables_ja.py:403 + scratch tables_ja.py:403): "公式の解答は平日で数えて3日目に発表されます" → "**発表されました**" (the Portuguese stem is past tense "saiu"). **D2:** Q115.B `content8.py:20` + tables OVR `官方答案 11 月 18 日周三公布` (edition tables_ja.py:374 + scratch tables_ja.py:374): "公式の解答は11月18日水曜日に発表されます" → "**発表されました**" (same sentence as P7 gold quote 2, already past tense — P8 must match). P8-keys `lh=1.10` fix from round 1 intact (content8.py:140). text.md untouched (neither sentence occurs in it). NOT changed (ruled legal): Q2/Q8/Q65 (stems themselves present-tense "sai"), the 2027-01-18 items (Q69.B/Q88.B/Q116.A/Q139, future event), and the "(" no-space artifact (deferred to a post-family unified re-export; textmd.py not touched). Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16, freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion 0 flags, boxtitle 0 DEFECT, check_final 8/8 + words 6938/6938 + multiset-diff 0 + P8 min 10.125pt, pdftotext print/web identical. Work log: `hidden_files/w48/scratch-fanout-pt-fix2/FIX-LOG.md`.
