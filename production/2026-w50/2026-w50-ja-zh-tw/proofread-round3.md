# PROOFREAD ROUND 3 — 2026-w50-ja-zh-tw (VOL.7, Dec 7–13)

**Round:** 3 (post-fill-sync re-proof; round 2 FINAL 2026-12-05 is expired by the fill).
**Proofreader:** independent of the sync builder (ja-family-sync-dec06) and of the M1 fix agent.
**Date:** 2026-12-06, ~12:49–13:35 EST (17:49–18:35 UTC).
**Scope:** the PRE-M1-fix product, as rendered by the ja family sync (17:39–17:42 UTC).
**Verdict: NOT FINAL — 1 issue** (stale future tense for the Dec 1–3 events; §3).
Everything else judged on the merits: 0 further issues.

## 0. Baseline SHAs — re-measured, MATCH

| Product | Size | SHA-256 | Baseline |
|---|---|---|---|
| print `Lucerna-VOL7-JA-ZH-TW.pdf` | 19,995,174 B | `e1746bd2f4c571425e5c94e6f2052077c61c8f0c12884fc4fe3c51cbed9d8cdd` | match |
| web `Lucerna-VOL7-JA-ZH-TW-web.pdf` | 2,715,288 B | `b45acc2912c1cbdcfcf2a096c846287505d187de99e407fe9632be1337243443` | match |
| text `2026-w50-ja-zh-tw.text.md` | 52,113 B, 4676 lines | `de5ebfe5d27ad3c4b8d54075bbeec202c78bfd272b5a672444c7f42231dbcbed` | match |

Re-checked again at the end of this round: all three SHAs unchanged (the M1 fix+sync
agent had not yet re-rendered this edition). No source edits, no commits, no lint
runs by this round. Work dir:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-zh-tw-round3/`
(`verify_r3.py`, `verify-r3.txt`, `run-gates-r3.sh`, `gates-zh-tw.log`, gate JSONs,
print/web `pdftotext` extracts).

## 1. Fill strings — all 8 edits present and correct vs core-ja

Core reference = `2026-w50-ja-zh-cn` (byte-identical to the filled core: print
`5a9283c4…`, text `d84253a0…`). Joined-text counts (whitespace-stripped) in
**source / SVG / text.md / print PDF-raw / web PDF-raw / core** — every fill
string matches core exactly:

| # | Fill string | tw counts (all 5 layers) | core |
|---|---|---|---|
| F1 | headline `2026年のことば、大賞は『りくりゅう』` | ×1 | ×1 |
| F2 | P1 para 2 top-10 list (`あかり、信じてるからな` … `ボンボンドロップシール（ボンドロ）`) | ×1 | ×1 |
| F3 | best-10 list `ベスト10は、ギュられる、ドパる、…宮都です。` | ×2 (P1 mini-feature + P7 B1) | ×2 |
| F4 | P1 J1 brief `FC東京が川崎Fに1-0で勝ち、首位を守りました。` | ×1 | ×1 |
| F5 | FNS para (past tense; 桑田佳祐『神々の襷』『人誑し』、スピッツ『見知らぬ糸』、Mrs. GREEN APPLE『GOOD DAY』『本と彗星』、M!LK『ザッツ！超常』、モナキ『ほんまやで☆なんでやねん☆しらんけど』) | ×1 | ×1 |
| F6 | M-1 para (`準決勝の結果は、3日の夜に決まりました。…9組は、ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、ダンビラムーチョ、ミキ、真空ジェシカ、アインシュタインです。敗者復活の1組は、12月20日の敗者復活戦で決まります。`) | ×1 | ×1 |
| F7 | P7 B1 para 2 (same best-10 list; two ノミネート sentences dropped, bridge gloss deleted) | ×1 | ×1 |
| F8 | J1 strip, all 10 results (`FC東京1-0川崎F、千葉3-2鹿島、浦和0-0名古屋、東京V1-0京都、C大阪1-1水戸、長崎2-2清水、広島0-1神戸、G大阪0-0横浜FM、柏1-0福岡、町田1-1岡山`) | ×1 | ×1 |

`verify-fill.py zh-tw`: **problems=0**. Source diff vs pre-sync backups
(`scratch-ja-sync-dec06/backups/zh-tw/`): exactly the 8 fill edits (+ D1
re-application, net 0 lines in content8.py); nothing else touched.
text.md diff vs pre-fill round-2 re-export (`fcaae2e2…`): 95 changed lines,
all on P1 (27) / P3 (13) / P4 (30) / P5 (18) / P7 (7); **P2, P6, P8 zero
changes**. P7 B1 deletion confirmed: the two dropped sentences
(`『ノミネート』は、候補に選ばれることです。30語がノミネートされました。`)
and the bridge gloss are gone (0 hits in every layer).

## 2. Fixes survived — re-verified by grep from scratch

| Fix | Check | Result |
|---|---|---|
| D1 (FIX1-LOG) | `シリーズポイント＝2場比賽的合計積分 a` | source content8.py:85 ×1, SVG ×1, text.md ×1 (word-split, line 4628), print ×1, web ×1; old Simplified `…2场比赛的合计积分 a` ×0 everywhere in this edition (×1 in core only, as expected) |
| core FIX1 | `2戦の合計点` | ×2 in source/SVG/text.md/print/web and in core; `6戦` / `6场` ×0 everywhere |
| core FIX4 | Q51 stem `NHK杯で、千葉百音は何位ですか。` | ×1 in source content34.py / SVG / text.md / print / web and in core; card P4目视确认, options A.2位 B.1位 C.3位, key A |
| Q139 (Traditional) | `流行語提名在11月5日發表。` | ×1 in source/SVG/print/web/text.md; ×0 in core (expected — Simplified there) |
| P7 B1 bridge-gloss deletion | `流行語 流行语 新語 新词 ノミネート 提名` (either form) | ×0 in every layer |

## 3. ISSUE 1 — Stale future tense: Dec 1 announcements and the Dec 3 M-1 semi-final still described as upcoming

The filled results are printed in past tense (F2/F5/F6), but the surrounding
prose still announces the same events as upcoming. Ten locations, all in
Japanese body text or exercise stems that mirror it:

| # | Location (source) | Stale sentence (as printed) |
|---|---|---|
| 1 | content12.py:27 — P1 kicker | `12月1日（火）午後2時、東京會舘で発表されます。` |
| 2 | content12.py:40 — P1 para 1 | `流行語の大賞は、1日（火よう日）に発表されます。` |
| 3 | content12.py:40 — P1 para 1 | `トップテンと大賞は、12月1日（火よう日）午後2時に、東京會舘で発表されます。` |
| 4 | content12.py:42 — P1 para 3 | `三省堂の『今年の新語2026』も、1日の夜7時に発表されます。` |
| 5 | content12.py:127 — P1 mini-feature | `三省堂の『今年の新語2026』は、12月1日（火よう日）の夜7時に発表されます。` |
| 6 | content56.py:17 — P5 M-1 para 1 | `16時から、東京のNEW PIER HALLで開かれます。全国98館のイオンシネマでライブビューイングもあります。` |
| 7 | content7.py:33 — P7 B1 para 1 | `12月1日に、両方が発表されます。` |
| 8 | content12.py:54 — ex. 1 (A2 fill-in) | `流行語の大賞は12月 ___ 日に発表されます。` |
| 9 | content12.py:58 — ex. 3 (A2 fill-in) | `三省堂の新語は12月1日の夜 ___ 時に発表されます。` |
| 10 | content12.py:151 — ex. 7 (P1 flash quiz) | `流行語の大賞はいつ発表されますか。` |
| — | content7.py:116 — P7 金句 quote | `「流行語の大賞は、1日（火よう日）に発表されます。」` (verbatim quote of #2; follows the P1 fix) |

Internal contradictions, visible on the cards: P1 para 1 says the award
"will be announced" in the same paragraph that already says `ノミネート30語は、11月5日に発表されました`
(past — correct); P5 para 1 says the semi-final "will be held" directly above
para 3, which reports the results (`決まりました`, past — correct). The P7
reader letter gets it right (`1日には、流行語の発表を見ました` — past),
which makes the stale sentences stand out further.

**Corroboration (independent):** the M1 fix agent has already fixed exactly
these 10 sentences at core level — `core-ja/content12.py`, `content56.py`,
`content7.py` modified 17:49 UTC (after this edition's 17:42 render), each
changed to past tense (`発表されました` / `開かれました` / `ありました` /
`発表されましたか`), and core SVG re-rendered 17:53 UTC. My `verify_c.py`
re-run therefore reports exactly these 10 as PROBLEMS (expected = past-tense
core, live = future-tense edition) plus the 1 known D1 allowlist item
(problems=11 total). The freeze-diff delta vs the sync log (added CJK 882
now vs 870 at sync) is fully explained by that core-side re-render (the
diff's added/removed string pairs are exactly the されます/されました pairs).

**Observation for M1 to adjudicate (not counted as a separate issue):**
content12.py:76, P1 trend box — `M-1準決勝 — 3日（木）31組が挑む`.
`挑む` also presents the Dec 3 semi-final as upcoming, but the M1 core fix
left this line unchanged. If the M1 scope is "every Dec 1–3 sentence", this
line needs a decision; if headline-style trend labels are intentionally left
as-is, no action. Flagged here so the decision is recorded, not assumed.

**Not flagged (genuinely future, verified):** Dec 10 bonus average
(`平均の支給額は、12月10日に発表されます。`, content12.py:173,
content56.py:133); Dec 14 今年の漢字 (content34.py:21, content7.py:48/52/56,
content12.py:64 ex. 6); GPファイナル Dec 10–12 (content34.py:121/178);
Dec 20 敗者復活戦/決勝 (content56.py:19); Dec 9 FNS第2夜; Dec 31 紅白;
P3 `歌われます` / `出ます` for the Dec 9 second night.

**Disposition:** this is the known M1 defect, already fixed at core, pending
sync + re-render into this edition. No source edits made by this round.
Post-M1-fix re-proof required before FINAL.

## 4. Facts — freshly verified (independent web checks, 2026-12-06)

- **Slot 1 流行語大賞** — confirmed: 大賞 `りくりゅう`, top 10 exactly as
  printed (`あかり、信じてるからな` / `AI暴走` / `言語化` / `酷暑日` /
  `消費税1％` / `好きすぎて滅！` / `ちいかわ（現象）` / `ナフサ` /
  `ボンボンドロップシール（ボンドロ）`), announced Dec 1 14:00, 30 nominees
  Nov 5. Sources: ABEMA TIMES, resemom (2026-12-01).
- **Slot 2 三省堂新語** — confirmed: 大賞 `ギュられる`, ranking exactly as
  printed (2 ドパる, 3 フレネミー, 4 マイクロアグレッション, 5 重だるい,
  6 フィジカルAI, 7 予後, 8 トクリュウ, 9 お盆玉, 10 宮都), Dec 1,
  2,527 entries, ドパガキ excluded. Sources: Kyodo PR Wire (汐塾),
  Real Sound.
- **Slot 3 M-1** — confirmed: 9組 in announcement order exactly as printed
  (ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、
  ダンビラムーチョ、ミキ、真空ジェシカ、アインシュタイン), semi-final
  Dec 3, NEW PIER HALL, 31組, 12,663 entries, loser revival Dec 20 15:00,
  final Dec 20 18:30. Sources: Nikkan Sports, Oricon.
- **Slot 4 J1第18節** — confirmed all 10 results exactly as printed,
  including Dec 6 finals (広島0-1神戸, G大阪0-0横浜FM, 柏1-0福岡,
  町田1-1岡山); table confirms FC東京 41 pts, 柏 37 — the P1 brief's
  `首位を守りました` is correct. Sources: Jリーグ公式, Soccer King.
- **Slot 5 FNS第1夜** — confirmed: all named songs match the official
  timetable (桑田佳祐「神々の襷」21時台 + 「人誑し」22時台,
  スピッツ「見知らぬ糸」, Mrs. GREEN APPLE「GOOD DAY」+「本と彗星」,
  M!LK「ザッツ！超常」, モナキ 20時台), broadcast Dec 2 18:30–23:18.
  Source: Natalie timetable.
- **Q51 (FIX4):** 千葉百音 214.57点, NHK杯 2位 — consistent with P4 article
  and results box (マリニン 305.31優勝, シン・ジア 220.84優勝, 千葉百音
  214.57で2位). Key A (2位) correct.
- **Q143 (D1):** `シリーズポイント＝2場比賽的合計積分 a` — consistent with
  P6 chart (`シリーズポイント – 2戦の合計点`); Q52/53 (島田麻央 30点,
  千葉百音 28点) match the P4 GP table.

## 5. Exercises — all 150 re-derived

- `p8.py extract`: **150/150** from `svg/p8-tesuto.svg`.
- `p8.py compare` vs core: **CLEAN**, keydiff **[137, 138, 139, 140]** only
  (E-section translation answers, expected Traditional-vs-Simplified
  difference); self-compare CLEAN, keydiff [].
- Answer keys **identical round 2 → round 3** (0 diffs across all 150) —
  the fill moved no key.
- Spot re-derivations: ex. 1 key `1` (Dec 1 ✓), ex. 3 key `7` (7時 ✓),
  ex. 7 key `A` (12月1日 ✓ — the P1 flash quiz; note: exercise **27** is
  a P2 matching item 年賀状→b, not the flash quiz, so the extract's
  `27: 'b'` is correct and caused no issue), ex. 51 key `A` (2位 ✓),
  ex. 126 key `C` (31組 ✓), ex. 137–140 Traditional translation answers
  present and correct in the P8 answer layer.
- `ex_audit.py`: TOTAL 150 (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38;
  model chars 175), zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- `checks.py`: golden phrases BARE 2× each (8 phrases), KINSOKU 0, P6 chart
  rects present. `bandscan` OK, `sweep` 0 flags, `wrap-check` R4 0 remaining.
  MCQ distribution A24/B23/C17 (unchanged).

## 6. Gates re-run (this round, `run-gates-r3.sh`, lock-free)

All green **except** `verify_c.py`, which fails only on the §3 tense lines
(see §3 for the explanation — expected, pending M1 sync):

| Gate | Result |
|---|---|
| ex_audit | TOTAL 150, RC=0 |
| freeze baseline | 8/8 SVG, RC=0 |
| freeze diff vs core | added CJK 882 / Latin 0 (sync log: 870; +12 = M1 core re-render, §3) |
| p8 extract / compare / self | 150/150, CLEAN keydiff [137–140], self CLEAN |
| occlusion selftest + audit | 0 flags |
| checks.py / bandscan / sweep / wrap-check | BARE 2, KINSOKU 0, 0 flags, R4 0 |
| lines | 1153 |
| pdf-check print vs web | per-page identical, total 21075; P8 spans 1368, min 9.975 pt, 0 below 9.75 |
| boxtitle | 35 titles / 489 lines, 0 DEFECT |
| spill | 36 boxes / 123 OBSERVE, 0 SPILL |
| verify_c.py | problems=11 = 10 × §3 tense lines + 1 known D1 allowlist item (no other problem) |
| pdftotext 3-mode print vs web | default 49,146 / -layout 87,203 / -raw 48,176 bytes — byte-identical |
| verify-fill.py | problems=0 |

## 7. Visual — cards目检 (P1/P3/P4/P5/P7/P8)

- **P1:** clean. Headline, top-10 para, mini-feature best-10, J1 brief, trend
  box, Q1–Q10 all present; no overflow/occlusion. Stale-tense sentences
  visible in place (§3 #1–5, #8–10).
- **P3:** clean. FNS para in correct past tense; Dec 9 second-night items
  correctly future. No overflow.
- **P4:** clean. J1 strip with all 10 results; the `G | 大阪` line break
  (line 1 ends `…神戸、G`, line 2 starts `大阪0-0横浜FM`) is a legal
  Latin→CJK break, readable, as documented in FILL-LOG. Q51 stem + options
  present. No overflow.
- **P5:** clean. M-1 para 3 with 9組; narrowed TO-FILL bridge renders as its
  own line below the para (intended). Para 1's stale future (§3 #6) sits
  directly above the past-tense results para — the contradiction is visible
  on the page.
- **P7:** clean. B1 para 2 with the 10-word list, bridge gloss gone, column
  ends with clearance above the quotes section; Q101–112 present. Stale
  sentences visible (§3 #7 + quote).
- **P8:** clean. All answers 1–150 present; D1 answer 143, Q139 Traditional
  sentence, model essay 175字, red-leaf photo all in place. No overflow.

## 8. Open TO-FILL — correctly marked, not defects

Exactly **2** TO-FILL markers, in source / SVG / text.md / print / web
(`___` count 76, identical in core and this edition):

1. `content12.py:174` — slot 6, 国家公務員冬のボーナス平均額 (announced
   Dec 10; bridge intact).
2. `content56.py:20` — M-1 敗者復活の1組 (decided Dec 20; narrowed bridge
   intact).

Neither filled, neither flagged. The P2 bonus article correctly keeps its
`___ 円` blank and its Dec 10 future tense.

## 9. Disposition

- **NOT FINAL — 1 issue** (§3, stale future tense, 10 locations + 1 quote
  + 1 observation for M1 on the trend-box `挑む`).
- The fix already exists at core (M1 agent, 17:49 UTC); this edition needs
  the M1 sync + re-render, then a post-fix re-proof (round 4) before FINAL.
- Everything else in this round is clean: fills correct and fact-checked,
  D1/FIX1/FIX4 survived, all 150 exercises re-derived with 0 key drift,
  all mechanical gates green except the expected verify_c tense delta,
  print/web text layers byte-identical, geometry 0 flags, all 6 viewed pages
  clean.
