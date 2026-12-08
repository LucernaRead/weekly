# Proofread round 3 — 2026-w51-ja-zh-cn (independent, fresh eyes)

Edition: `production/2026-w51/2026-w51-ja-zh-cn/` (Japanese target, Simplified Chinese readers, VOL.8, Dec 14–20, 2026).
Source: `production/2026-w51/core-ja/`, independent round-7 FINAL — 0 issues (`**Verdict: FINAL — 0 issues.**`, line 198 of `core-ja/proofread-round7.md`).
This round: on the rendered product (8 cards + print PDF + web PDF + .text.md + ABSTRACT.txt), 2026-12-07 ~23:20–23:55 UTC.
Scope of this round: verify the round-2 fix (ABSTRACT.txt rewritten from Japanese to Simplified Chinese) and re-verify the round-2 clean findings on disk instead of trusting them. This proofer did NOT build the edition or the fix.
Method: every builder/fix-agent claim re-measured on disk; all 8 cards read visually; character-level programmatic scans of the new abstract; P3 photo re-cropped at 2×; P5 worst D2 junction re-viewed; dates re-checked with `date -d`.

## 1. SHA / size verification — all match the fix agent's claims

| File | Claimed SHA | On-disk SHA | Size |
|---|---|---|---|
| `ABSTRACT.txt` (NEW) | `23f2b6b7…75155e8` | `23f2b6b7afe8e21e7d34847eb61b86398d81c541b355b36c9e807e22275155e8` | 323 B |
| print `Lucerna-VOL8-ja-zh-cn.pdf` | `472de928…b39b09b` | `472de928eb304fef66d8bbd0d758c6365109b22e7afb838352b1c0e17b39b09b` | 930,374 B |
| web `Lucerna-VOL8-ja-zh-cn-web.pdf` | `efdd28ce…117b20f` | `efdd28ce3832e2d8632b54d6ede4b29ebb927c8884910f09b9a9830d5117b20f` | 2,626,489 B |
| `2026-w51-ja-zh-cn.text.md` | `17e95fec…a109ad` | `17e95fec8fd6d94e947c106706dd0897fa7144b49238fce87c51eef257a109ad` | 52,425 B |

Print / web / .text.md SHAs are identical to the round-2 values — byte-identical to the round-2 versions, no silent re-render. Only `ABSTRACT.txt` changed (old SHA `b23c37b3…76be9a`, 428 B). File mtimes agree: PDFs 23:06–23:07, .text.md 23:05, cards 23:05, SVGs 20:32 — all before the fix (23:17); only `ABSTRACT.txt` (23:17) and the kit/log records (23:18) are newer. Core print PDF `core-ja/Lucerna-VOL8.pdf` SHA `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c` — matches the claimed core reference.

## 2. The fix — new ABSTRACT.txt verified character by character

New text (137 chars, 323 B, single line + trailing newline, verified by byte inspection):
> Lucerna日语周报VOL.8：以150道A2–B2练习读日语——电影《VIVANT》上映3天票房58亿日元创日本纪录、双子座流星雨14日夜极大、今年的汉字14日在清水寺发表、日本银行12月17–18日或加息、M-1决赛与高中接力赛20日、红白歌会、年末奖金与年末巨奖。

Programmatic checks (script in `scratch-proof-ja-zh-cn-r3-dec07/check_abstract.py`):
- **Zero kana**: 0 characters in U+3040–U+30FF.
- **Zero Traditional characters**: 0 hits against a Traditional-only candidate set （讓這們從來對關點寫廣廠產區萬歲雙單樂學會龜讀練語報週價發現場時實義頭麼發）.
- **Single line + trailing newline**: 1 `\n`, file ends with it.
- **Practice-framed**: contains 「以150道A2–B2练习读日语」 verbatim, as round 2's suggested fix required.
- **SOP §9** (verified in `SOP.md` line 187: abstract must be 「用读者母语原生撰写的一段摘要（单行、无 ASCII 双引号），写进本期真实主题/关键词…并含刊名、目标语名、A2–B2 分级与题数」): satisfied — no ASCII double quotes, real topic names, 刊名 Lucerna日语周报, 目标语名 日语, A2–B2, 150道题.
- **No internal labels/codes/week numbers**: no `2026-w51`, `W51`, `ja-zh-cn`, `SOP`. (`VOL.8` is the printed volume number, same as in the sibling abstract and on every page footer — not an internal code.)
- **Topic accuracy** (each clause checked against the edition): VIVANT 3天58亿创日本纪录 (P1: 公开3日で58億円を超えました、日本史上最高の記録）; 双子座流星雨14日夜极大 (P1/P7: 14日23時ごろ極大）; 今年的汉字14日清水寺发表 (P3: 12月14日に発表、場所は京都の清水寺）; 日本银行12月17–18日或加息 (P6: 12月17日・18日に金融政策決定会合、1.25%→1.5%へ引き上げる方針を政府に伝えました — 「或」 is the correct hedge, the decision is still pending); M-1决赛与高中接力赛20日 (P4/P5: both Dec 20); 红白歌会 (P3: 12月31日放送）; 年末奖金与年末巨奖 (P2: 年末調整・年末ジャンボ宝くじ）.
- **Structural parity with sibling** `2026-w51-ja-zh-tw` (Traditional Chinese, already correct): identical frame — 「Lucerna日語週報VOL.8：以150道A2–B2練習讀日語——…」 vs 「Lucerna日语周报VOL.8：以150道A2–B2练习读日语——…」. The wording differences are legitimate localisations, not drift （电影《VIVANT》上映3天票房58亿日元 vs 『VIVANT』公開3日58億日圓；日本银行…或加息 vs 日銀…可望升息）.
- Sibling zh-cn editions `2026-w51-en-zh-cn` / `2026-w51-ru-zh-cn` are likewise in Simplified Chinese — this edition now matches the family.

## 3. Old Japanese abstract — gone from all live files

Distinctive old-abstract fragments searched across the whole edition directory (excluding `__pycache__`):
- 「日本語で読む週刊新聞」: 0 hits in any live file. Only in `proofread-round2.md` (quoting the old abstract as evidence of the defect) and in `FIX-LOG.md:64` (a sentence describing that leakage check — audit record, same class as round 2). Not a finding.
- 「今年の漢字は12月14日に清水寺で発表」「ふたご座流星群14日夜に極大」: 0 hits anywhere.
- 「公開3日で58億円」 / 「利上げへ」: hits exist, but every one is the edition's own Japanese source text, verified by context — P1 headline 「『VIVANT』、公開3日で58億円！」 (`content12.py:26,34`), P6 headline 「日銀、利上げへ」 (`content56.py`, `p6-fukayomi.svg`, `.text.md`), exercises and the `ja-core-checks.py` quote list. These strings are also in the FINAL core; they are not the abstract.
- 「日本語版VOL.8」: only in `WEEKLY-KIT.md:58` / `FIX-LOG.md:49`, describing the old abstract's prefix as part of the fix record — audit text, not live content.
- PDF text layers (`pdftotext` print and web): 0 hits for 「日本語で読む週刊新聞」; 7 hits for 「公開3日で58億円」 in each, all the P1 headline / body / exercises.
- The new abstract's distinctive phrase 「以150道A2」 appears in neither PDF nor `.text.md` — correct: the abstract lives in `ABSTRACT.txt` only at production stage; frontmatter `abstract` + body abstract section are insert-time (see §6).

## 4. Round-2 clean findings re-verified (spot-checks, not trust)

- **P1 caption**: p1 SVG 外観 1× / 客席 0×; `.text.md:328` 「映画館の外観。『」; print text layer 外観 1× / 客席 0×; web text layer 外観 1× / 客席 0×. Caption visually confirmed on the card under the Opéra facade photo. Remaining 客席 hits on disk are only inside base64 image data in the SVG (not text) and in historical fix records describing the fix.
- **P3 Kiyomizu photo at 2×**: placed asset `assets/kiyomizu-red-house.jpg` SHA `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`, 960×668 — identical to the core asset. Fresh 2× crop of the photo on the P3 card (full photo + bottom strip, in scratch dir): NO "REDMI NOTE 13 PRO", NO "2026.06.18 06:49", no remnant; temple composition intact (roof, vermilion pillars/gate, greenery).
- **All 8 cards viewed**: P1–P8 read visually, no overflow/overlap/clipping/cut-off found. P3 「アナウンサー」 split across the col-1/col-2 break （鈴木奈穂子アナ / ウンサーです） is normal Japanese kinsoku word-break, passed by core rounds 4–7. P6 chart labels 『VIVANT』 / 『鬼滅の刃』無限城編 clear of bars. P7 error clinic, reader-letter editorial-example note, golden phrases all clean. P8 test 113–150 + answers appendix 1–150 (all 150 numbers present in `.text.md`, none missing), model essay 150 (166 字）, Tokyo Tower photo clean.
- **P8 last baseline**: max content `<text y>` in `svg/p8-tesuto.svg` = 2514.92 (answer line 115/38); the only larger y, 2624.0, is the page footer (`Lucerna 日语周报 VOL.8 … 第8版／共8版`). 2514.92 < 2560.
- **D2 spot-check**: no `textLength` attributes to measure from; instead the round-2 worst junction was re-viewed directly — P5 y=1771.55 (`___ ` → `時に始まります。`, Q72 「敗者復活戦は、12月20日の ___ 時に始まります。」) renders with a clean visible blank at 2×, no collapse. All 8 SVGs are byte-identical to the round-7 FINAL core (verified with `cmp`), so the core rounds' D2 clearance carries over; nothing in the rendered cards shows an overlap.
- **Facts spot-check** (round 2 re-checked these against fresh Dec 7 sources; the edition is byte-identical to what it checked, so I re-verified consistency + dates rather than re-fetching): VIVANT 3.58M/¥5.8B, day 1 1.18M/¥1.9B, 443 cinemas incl. IMAX 65 — consistent across P1, P6 chart (58 vs 55.2), P7 phrases, and the P8 answers (1. 58, 2. 443, 3. 19, 4. 358, 5. 55.2). Geminids peak Dec 14 ~23:00, moon sets ~21:00 (P1). BoJ Dec 17–18, 1.25%→1.5%, ~31 years since 1995, 3rd hike this year (P6, answers 83–87, 94–96). `TZ='Asia/Tokyo' date -d`: Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 23 Wed, Dec 24 Thu, Dec 31 Thu, 2027-01-09 Sat, 2027-03-19 Fri, 2026-12-09 Wed, 2026-12-13 Sun — all match the printed weekdays (incl. Q119 Dec 23 Wed, Q120 Dec 24 Thu, Mashle film 2027-03-19 Fri, 応募締切 Dec 9 Wed, ライトアップ to Dec 13 Sun).
- **TO-FILL — 5, all boxed**: 5× in print text, 5× in web text, 5× in `.text.md` (kanji winner, Kōhaku songs, ekiden winners, M-1 winner, BoJ result).

## 5. Chinese explanations + Japanese source text

- Explanation layer fully Simplified Chinese (glosses, 译注 boxes, instructions, answer notes, reader-letter notes). Read idiomatic and correct on all 8 cards; no machine-translation artifacts; no untranslated Japanese fragments in Chinese text.
- Traditional-character residue scan (chars Japanese does not use: 讓這們從來對關點寫廣廠產區萬歲雙單樂學會龜） over print text, `.text.md`, and all SVGs: only hit is 會 in 「東京會舘」 (Q30 option A) — the venue's official Japanese name, legitimate Japanese usage, not Traditional Chinese residue.
- Japanese source text: all 8 SVGs byte-identical to `core-ja/svg/` (round-7 FINAL core). No drift.

## 6. Abstract placement rules

- No edition `.md` exists in this directory yet (only `.text.md` + `WEEKLY-KIT.md` + `FIX-LOG.md` + proofread reports) — frontmatter `abstract` and the body abstract section are insert-time, generated by `insert.py` from `ABSTRACT.txt` per SOP §9. Nothing in the edition contradicts the new abstract (topic-by-topic check in §2).
- `WEEKLY-KIT.md:15` records the new ABSTRACT.txt SHA `23f2b6b7…` (323 B) and §4 records fix 16 — kit is consistent with the file on disk.

## 7. Red line

No international politics anywhere (0 hits for 乌克兰/战争/台湾/台海/南海/加沙/以色列/俄罗斯/普京/特朗普/拜登/习近平/共产党/香港/西藏/新疆 in `.text.md` and print text). Japanese domestic politics present (BOJ rate decision, cash handouts, PM statements, LDP–Ishin agreement) — allowed, target is Japan. No Chinese domestic politics. Clean.

## 8. .text.md vs web PDF text-layer agreement

- `pdftotext` print vs web: byte-identical (diff exit 0).
- `.text.md` vs web text: content agrees. The raw character multiset differs only by scaffolding: `.text.md` carries markdown structure (newlines, `=` rules, `===== pN-*.svg =====` separators — which contribute exactly one each of the digits 1–8, the only digit difference) and U+3000 ideographic spaces, while the web layer carries ASCII spaces and form feeds (8 page breaks). Restricting to content characters (CJK + kana + digits + CJK punctuation), the two agree except for those 8 separator digits. No content difference.

## Issue list

None.

**Verdict: FINAL — 0 issues.**
