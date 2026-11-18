# WEEKLY-KIT — A Lucerna VOL.5 · PT × ZH-TW · 2026-W48

Edition: `2026-w48-pt-zh-tw` (target pt, reader native zh-tw, Traditional Chinese).
Issue week: Mon 2026-11-23 – Sun 2026-11-29. VOL.5.
Status: **COMPLETE — self-check zero problems** (build 2 is final).
Core: `~/workspace/weekly-git/production/2026-w48/core-pt/` (read-only, frozen;
print SHA-256 `21c0a1db1f2b525b94c6b78dc5db40202a91298ef8b18404fe8698b11631aa19`).
Work records: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-pt/zh-tw/`

## §0 — Final files

- print PDF `A-Lucerna-VOL5.pdf`: **15,307,766 bytes**,
  SHA-256 `64907bc1f245ef4639e695ee9ce7a6024cd402b4909067bf262cef236ee0c5ef`
- web PDF `2026-w48-pt-zh-tw.web.pdf`: **1,556,548 bytes** (43,687 text bytes),
  SHA-256 `1924b89b38972cd55517f70a9d400f9b4bd39ba1fb82d1fbd7774b22c12a1e22`
- text `2026-w48-pt-zh-tw.text.md`: **36,196 bytes**,
  SHA-256 `e64fcf30b2ee7e9cc2405bcf289c4903820bbb76b4669fc4658ff35f65778e35`
- `ABSTRACT.txt`: 330 bytes, Traditional Chinese, one line, no ASCII double quotes.
- Render: lock acquired try 7 at 2026-11-17 03:57:12 UTC, **709 MB available**
  (≥500 MB gate); render.py rc 0 at 03:57:50; lock released 03:57:50 (two-step);
  webpdf rc 0 at 03:58:24. Wait history: core-zh-cn-fix held the lock 03:42–03:57.

## §1 — Gates (build 2, all measured)

- transform: 40 MISSING OVR warnings, all W47-only literals (expected);
  simplified-only probe (175-char set): 0 remaining in edition build sources;
  **word-level s2tw idempotency: True for all 15 files** (7 build sources +
  text.md + 8 SVGs) — the real gate for zh-tw (see §9 fix 1).
- run.py: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
  By type: 完成句子 61, 單選 49, 詞彙配對 12, 造句 7, 判斷對錯 3,
  完形單選 13, 翻譯 4, 寫作 1.
- gates.py: **16/16 PASS**, FAILURES: none (P7 quotes max baseline 2202.67 —
  best margin of all 10 editions, ~201 units clear of the preview-box top 2404).
- head_check: PASS, 0 defects.
- boxtitle_check: 0 DEFECT, 0 OBSERVE, 0 marginal (30 titles, 360 body lines).
- freeze baseline: **8/8 SVGs byte-identical** (repointed files: none).
- p8.py extract: 150/150; compare vs core: **CLEAN**, missing=[] extra_count=0
  uncertain=[], keydiff=[137, 138] only (expected — E translation answers differ
  by design between core and fan-out).
- occlusion_audit: **0 flags** (selftest OK); P7 col3 ends 1956.5, label 2 lines.
- textmd.py: 150/150 question numbers, 48/536 lines changed (only PT-only
  changed line is L3 header); text.md 公佈 everywhere, 公布 0.
- check_final: pages 8/8, words 7038/7038, multiset-diff 0, diff sample [];
  P8 min 10.125pt (604 spans, 853 words — zh-tw uses the larger P8 key size,
  p8_keys_small=False).
- §1.1 scan (`s11.py`): paper #fbfaf6 ×8, gold/brick-red/near-black 0,
  "double" 0, VOL.5 ×9, VOL.4 ×2 (both inside the P7 disclosure, allowed),
  badges A2 ×45 / B1 ×496 / B2 ×37 (B1 is a text-run count),
  fullwidth-space U+3000 ×122, CJK 440 unique chars in SVGs — EXPECTED
  (explanation layer is Traditional Chinese, like ja's 262).
- SVG-text scan (2,654 lines): US-order dates 0, double spaces 0,
  "!" count 0, 「/」 count 0; 公布 0, 公佈 26.
- P1 top-strip gap (ru lesson): **113.7 units** with the real Noto Sans CJK SC
  font (gloss ends 1303.0 vs SEMANA x=1416.7) — plenty clear.
- P2 header gloss "購物週日程" short (it lesson); day-box labels 2 lines each.

## §2 — Self-check (zero problems)

- 150 keys checked one by one from the P8 SVG (`zh-tw/p8-keys-zh-tw2.txt`,
  986 text lines) — all correct Traditional Chinese. Key spots:
  137 "11月27日週五是黑色星期五。— 對照第1版頭條";
  138 "巴西2比3輸給了日本。— perder para = 輸給";
  139 "individual = 個人的"; 140 "tem = 有"; 149 "obrigado = 謝謝";
  150 "✓ 範文見本版H區（99詞）"; 145 "A — 馬內・加林查體育場"
  (・ per W47 precedent); 147 "格雷米歐衝擊第六冠"; 148 "門票在網路上出售";
  116 "個人成績 2027年1月公佈" (W47 base — no 日, same key-116 split class
  as the other 9 languages, tolerated); 81 "錯：官方答案由 Inep 公佈，不是補習班".
- Full `.text.md` read (536 lines) — zero problems. P1 subtitle
  "黑色星期五 · 11月27日週五 · 全年最大折扣日"; P7 letters box shows the
  3-sentence label + ZH-TW disclosure verbatim; P7 grammar notes in
  Traditional with 現在式/過去式/虛擬式未來.
- Build 1 vs build 2 diff: P8 keys differ in exactly ONE line (key 116 note
  月公布 → 月公佈); SVG text differs in exactly the same one line;
  text.md differs only at L493 (Q139 公布 → 公佈). The build-1 150-key
  check and full text.md read therefore stand for build 2.
- Visual check of all 8 rendered cards (2026-11-17 ~04:00 UTC):
  no overflow/collision/missing image/simplified residue; P1 top strip clear,
  "數字" + "本期目錄" + "快訊" fit; P2 header gloss clear of the right-side
  PT subtitle; P2 day-box labels clear of the Atenção note; P7 "常見錯誤"
  fits, quotes clear of the preview bar, letters box shows the 3-sentence
  label + ZH-TW disclosure verbatim; P8 key dense but complete, model text
  (99詞) + Garrincha stadium photo present.

## §3 — Tables (W48)

- `tables_zh_tw.py`: W47 pt-zh-tw edition-dir tables verbatim as base
  (SEG 222, OVR 54; no scratch copy exists) + W48 NEW_SEG/NEW_OVR;
  final **SEG 275, OVR 154**; zero SEG/OVR OVERRIDE collisions.
- Conversion method: NEW keys taken from `gen_tables_en.py` via ast parsing
  (same W48 literal set); values produced by OpenCC s2tw in scratch venv
  `.opencc-venv/` (`opencc-python-reimplemented`), then hand-fixed for
  Taiwan usage per the W47 pt-zh-tw precedent: tense names
  現在時/過去時/將來時/虛擬式將來 → 現在式/過去式/未來式/虛擬式未來;
  培訓機構 → 補習班; 點球(大戰) → 十二碼(大戰); 網上 → 網路上;
  巴西杯/南美杯 → 巴西盃/南美盃; 客觀題 → 選擇題.
- The 15 verb-note OVR keys were taken from `gen_tables_ja.py` via ast
  (filter `"形式：" in k` plus the two special keys
  "comparar：nós 形式 comparamos" / "em + 日期：em 27 de novembro",
  asserting exactly 15). The 5 date OVRs were dropped as already correct
  in the W47 base (fr/nl/ru/ja/ko precedent).
- W47 zh-tw base facts: 191 of 222 SEG entries non-identity
  (simplified→traditional), 46 of 54 OVR entries non-identity;
  '馬內·加林查' → '馬內・加林查' (katakana middle dot ・);
  '巴西杯' → '巴西盃'; '点球大战' → '十二碼大戰';
  '门票在网上出售' → '門票在網路上出售';
  '公布，不是培训机构' → '由 Inep 公布，不是補習班' (see §9 fix 1 —
  the W47 value itself carried simplified 公布).
- `furniture.py` FURN[zh_tw]: sub330_size 34, p8_keys_small False,
  disc_text = DISC.zh_tw '編輯部說明：上期（VOL.4）承諾的真實來信與最佳作文
  截稿時未收到，本期仍刊示例，順延至下期（VOL.6）。',
  label_nospace '編輯部示例，非真實來信' (matches LABEL.zh_tw first sentence),
  footer '葡萄牙語週報 VOL.5　正文葡萄牙語　講解繁體中文',
  textmd_extra 4 entries (model note 99 詞, P1 subtitle join, Q139/Q140).
  DISC.zh_tw / LABEL.zh_tw in `disc-label.json`: LABEL.zh_tw =
  '編輯部示例，非真實來信。真實來信請寄編輯部，下期見！' (3 sentences,
  compact Chinese — checked, NOT shortened; same reasoning as ja/ko).
- PUNCT={} for zh-tw (native punctuation kept). The 6 fullwidth ； in
  text.md (L52, L378 ×2, L386 ×2, L407) are native Traditional punctuation
  — NOT a defect; W47 zh-tw text.md has 4 ；, same class.

## §4 — Accepted findings (do not re-litigate)

- Key 116 "個人成績 2027年1月公布" (W47 base) vs keys 69/88/139
  "個人成績 2027年1月18日公佈" (W48 OVR) — same split class as de/es/it/
  nl/ru/ja/ko, both correct.
- Q139/Q140 text.md vs P8 wording split: text.md uses the furniture
  textmd_extra values while P8 key 139 uses the tables OVR value —
  same tolerated class as de/fr/es/it/nl/ru/ja/ko (do not churn
  furniture.py); the wording split is tolerated, the simplified character
  was not (fixed, §9).
- P1 subtitle text.md vs SVG wording split — same tolerated class.
- Text.md gloss joins follow the core's format (gloss appended directly
  after the PT head, no space) — not a defect.
- Text.md §P7 header "A2 · A black friday" lowercase is verbatim from
  core text.md — not a defect.
- The 6 fullwidth ； in text.md are native Traditional punctuation (§3).

## §9 — Fixes this edition (build 1 → build 2)

1. **Simplified 公布 → 公佈 (the open defect found in build 1).**
   Found during the build-1 text.md self-read: L493 Q139 read
   "“個人成績 2027 年 1 月 18 日公布。”" — 布 is the simplified form;
   Traditional is 公佈. Root cause: `furniture.py` FURN[zh_tw]['textmd_extra']
   Q139 value was authored with "公布". The P8 SVG key 139 was correct
   (tables OVR says 公佈) — only text.md was wrong. Why the probes missed
   it: OpenCC s2tw('布') == '布' (布 is a valid Traditional char on its own;
   only the WORD 公布 converts to 公佈), so the single-char simplified-only
   probe (175 chars, 0 remaining) is blind to this context-dependent
   conversion. **Lesson: for zh-tw, the word-level s2tw-idempotency check
   over the whole edition (build sources + text.md + SVG text) is the real
   gate; the single-char probe is necessary but not sufficient.**
   Audit of all W47 base values with whole-value s2tw found the SAME defect
   class in 8 W47 base entries (a W47 defect that shipped — the W47
   shipped edition has 公布 1× in text.md, 7× in the p8 SVG; W47 files are
   read-only, so the fix lives only in the W48 gen script): 6 SEG + 2 OVR
   (listed in the gen script's CORRECT lines). Impact on W48 build 1: exactly
   ONE 公布 in the P8 SVG (key 116's note, from the base SEG
   '个人成绩 2027 年 1 月公布') + one in text.md L493.
   Fix: (a) `gen_tables_zh_tw.py` correction pass after loading the W47 base —
   every base SEG/OVR value containing 公布 gets 公佈 (8 entries, printed
   as CORRECT lines); (b) `furniture.py` textmd_extra Q139 value 公布 → 公佈.
   Rebuilt from a fresh core copy; build 2 verified: 公布 0 everywhere,
   公佈 26; s2tw-idempotent True for all 15 files; P8 keys differ from
   build 1 in exactly one line.
2. **textmd.py filename fix (shared tool, zh-tw only, found during build 1).**
   `textmd.py` line 63 built the output filename as
   `f"2026-w48-pt-{LANG}.text.md"` with LANG='zh_tw' → wrong name
   `2026-w48-pt-zh_tw.text.md` (first run wrote 36,196 bytes under that name;
   the W47 edition has the correct `2026-w47-pt-zh-tw.text.md`). Fixed with
   `LANG.replace('_', '-')` for the filename only (tables import and FURN
   lookup still use 'zh_tw'). Re-ran textmd.py; deleted the wrongly-named
   file. `check_final.py` (derives LANG from the dir basename) and
   `webpdf.py` (explicit out path) are not affected.

## Reproduction

```bash
SCR=~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-pt
ED=~/workspace/weekly-git/production/2026-w48/2026-w48-pt-zh-tw
T=~/workspace/weekly-git/tools
$SCR/.opencc-venv/bin/python $SCR/gen_tables_zh_tw.py   # writes tables_zh_tw.py
rm -rf $ED; cp -a ~/workspace/weekly-git/production/2026-w48/core-pt $ED
rm -f $ED/2026-w48-pt-zh-cn.text.md $ED/2026-w48-pt-zh-cn.web.pdf
python3 $SCR/transform.py $ED zh_tw
python3 $SCR/make_gates.py $ED zh_tw
cd $ED && python3 run.py && python3 gates.py
python3 $T/head_check.py $SCR/zh-tw/run-zh-tw2.log
python3 $T/boxtitle_check.py $ED
$T/venv/bin/python $T/freeze.py baseline --build $ED --core-svg $ED/svg --out $SCR/zh-tw/freeze-zh-tw2
$T/venv/bin/python $T/p8.py extract --p8 $ED/svg/p8-avaliacao.svg --total 150
$T/venv/bin/python $T/p8.py compare --core-p8 ~/workspace/weekly-git/production/2026-w48/core-pt/svg/p8-avaliacao.svg --edition-p8 $ED/svg/p8-avaliacao.svg --total 150
$T/venv/bin/python $T/occlusion_audit.py $ED/svg
python3 $SCR/textmd.py ~/workspace/weekly-git/production/2026-w48/core-pt/2026-w48-pt-zh-cn.text.md $ED zh_tw
# render under the lock (500MB gate, 2-min poll, owner.txt, two-step release):
bash $SCR/zh-tw/wait_render_zh-tw.sh
$T/venv/bin/python $SCR/check_final.py $ED zh-tw
```
