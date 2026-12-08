# Proofread round 2 — 2026-w51-ja-zh-cn (independent, fresh eyes)

Edition: `production/2026-w51/2026-w51-ja-zh-cn/` (Japanese target, Simplified Chinese readers, VOL.8, Dec 14–20, 2026).
Source: `production/2026-w51/core-ja/`, independent round-7 FINAL — 0 issues.
This round: on the rendered product (8 cards + slimmed print PDF + web PDF + .text.md + ABSTRACT.txt), 2026-12-07 ~23:30–2026-12-08 00:20 UTC.
Method: verified every builder claim on disk instead of trusting it; all 8 cards read visually; facts re-checked against fresh Dec 7 sources; D2 re-scanned with an independent script; P8 baseline measured from the SVG.

## 1. SHA / size verification — all match the builder's claims

| File | Claimed SHA | On-disk SHA | Size |
|---|---|---|---|
| print `Lucerna-VOL8-ja-zh-cn.pdf` | `472de928…b39b09b` | `472de928eb304fef66d8bbd0d758c6365109b22e7afb838352b1c0e17b39b09b` | 930,374 B |
| web `Lucerna-VOL8-ja-zh-cn-web.pdf` | `efdd28ce…117b20f` | `efdd28ce3832e2d8632b54d6ede4b29ebb927c8884910f09b9a9830d5117b20f` | 2,626,489 B |
| `2026-w51-ja-zh-cn.text.md` | `17e95fec…a109ad` | `17e95fec8fd6d94e947c106706dd0897fa7144b49238fce87c51eef257a109ad` | 52,425 B |
| `ABSTRACT.txt` | `b23c37b3…76be9a` | `b23c37b34a0d564534321e027b3204c2b6c10b248d34ac1d7284e5db1d76be9a` | 428 B |

Core print PDF `core-ja/Lucerna-VOL8.pdf` SHA `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c` — matches the claimed core reference.

## 2. Cards — visual inspection (all 8)

- **P1**: masthead, VIVANT headline, Geminids box, trend box, contents, word box, cinema photo, Q7–10. No overflow/overlap/cut-off. Photo is an exterior facade; caption reads 「映画館の外観。」 (see §3a).
- **P2**: year-end money + lottery, 数字/ことば/あなたは？ boxes, Q11–28. No defects. Chinese prompt （你呢？会买年末巨奖吗？如果中了，打算用来做什么？写两句日语寄来。) correct Simplified Chinese.
- **P3**: kanji + Kōhaku, Kiyomizu photo (see §3b), TO-FILL ×2 boxed, calendar box, Q29–46. No overflow. 「アナウンサー」 splits across the col-1/col-2 break (鈴木奈穂子アナ / ウンサーです。) — normal Japanese kinsoku word-break, passed by core rounds 4–7; not a defect.
- **P4**: ekiden + J1 + table tennis, TO-FILL ×1 boxed, Q47–64. No defects. D2 worst junction `V | ・ファーレン長崎対浦…` renders clean.
- **P5**: M-1 + Mashle + Lawson, blue microphone photo with correct caption, TO-FILL ×1 boxed, Q65–82. D2 worst junction (`___ ` → `時に始まります。`, y=1771.55) renders with a visible blank — no collapse.
- **P6**: BOJ + chart. Labels 『VIVANT』 and 『鬼滅の刃』無限城編 clear of bars; 「『VIVANT』の記録更新の続報」 sits whole mid-line. TO-FILL ×1 boxed, Q83–100. No defects.
- **P7**: three level columns; error clinic （まちがい診所） 4 items with correct Chinese notes; frame box; reader letter marked as an editorial example with a Simplified Chinese note （※この手紙は編集部の例です。本当の読者の手紙と前号の作文の優秀作は、届きませんでした。VOL.9に載せます。); golden phrases with correct Chinese translations; VOL.9 teaser. No defects.
- **P8**: test 113–150 + full answers appendix 1–150 (verified by count: appendix numbers 1–150 all present, test items 113–150 all present), model essay 150 (166 字), Tokyo Tower illumination photo clean. Last content baseline 2514.92 < 2560 (see §6).

## 3. The two core fixes — verified on the rendered product

### 3a. P1 caption: 外観, 客席 0×

- p1 SVG: 外観 1×, 客席 0×. Caption on the card reads 「映画館の外観。」 under the Opéra facade photo.
- `.text.md:328` reads `映画館の外観。『`.
- Print PDF text layer: 外観 1×, 客席 0×. Web PDF text layer: 外観 1×, 客席 0×.
- Remaining 客席 hits on disk are only in historical fix records (`FIX-LOG.md`, `WEEKLY-KIT.md`, `proofread-round1.md` — all describing the fix itself) plus base64 substrings inside the SVG-embedded image data (not text). Confirmed with text-only greps; no literal 客席 in any SVG.

### 3b. P3 Kiyomizu photo: watermark-free at 2×

- Placed asset `assets/kiyomizu-red-house.jpg` SHA `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`, 960×668 — identical to the core cropped asset.
- 2× crop of the photo on the P3 card (full photo + bottom strip): NO "REDMI NOTE 13 PRO", NO "2026.06.18 06:49", no remnant; temple composition intact (roof, vermilion pillars/gate, greenery).

## 4. Facts re-checked fresh (Dec 7 sources)

- **VIVANT**: 3 days 3.58M / ¥5.8B, day 1 1.18M / ¥1.9B, 443 cinemas incl. IMAX 65, all-time Japan records (興行通信社調べ) — confirmed (Real Sound / Oricon / Nikkan Sports, Dec 7).
- **Geminids**: peak Dec 14 ~23:00, moon sets ~21:00, 35–40/hr at 21:00, ~60/hr 00:00–02:00 Dec 15 — confirmed (NAOJ ほしぞら情報 2026年12月). Dec 24 supermoon (P7 teaser) also confirmed by NAOJ.
- **BOJ**: meeting Dec 17–18, 1.25%→1.5% communicated to government (Kyodo, Dec 6), ~31 years since 1995, 3rd hike this year / 37-year pace, oil + weak yen upside risk, Ueda Nov 30 Nagoya speech — confirmed (Kyodo via Reuters, Dec 6).
- **Nara deer calling**: Dec 1–14 except Dec 13 (Nara Marathon) — confirmed; matches P2 「12月14日（月よう日）までです」.
- **Lawson 詰めすぎ福袋**: Dec 1 (Tue) 7:00, ¥2,160 tax-incl, official X notice Nov 30 — confirmed; matches P5 exactly.
- **Dates** (`TZ='Asia/Tokyo' date -d`): Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 31 Thu, 2027-01-09 Sat, 2027-03-19 Fri — all match the printed weekdays (incl. Q119 Dec 23 Wed, Q120 Dec 24 Thu).
- Inherited from the FINAL core (rounds 5/7 re-checked): chiikawa 136 days / 13.26M / ¥19.36B, M-1 9 finalists / 12,663 entries, Kōhaku 42 groups, ekiden 77th/38th, etc. — no discrepancies found in spot checks; all 8 SVGs byte-identical to the current core (see §5).

## 5. Chinese explanations + Japanese source text

- Explanation layer fully Simplified Chinese (glosses, 译注 boxes, instructions, answer notes, F-MAIL/reader-letter notes). Read idiomatic and correct on all 8 cards; no machine-translation artifacts spotted; no untranslated Japanese fragments in Chinese text (Japanese terms in 译注 boxes carry Chinese glosses by design).
- Traditional-character residue scan (chars Japanese does not use: 讓這們從來對關點寫廣廠產區萬歲雙單樂學會龜) over print text, `.text.md`, and all SVGs: only 3 hits, all 會 in 「東京會舘」 (Q30 option A) — the venue's official Japanese name, legitimate Japanese usage, not Traditional Chinese residue.
- Japanese source text: all 8 SVGs byte-identical to `core-ja/svg/` (round-7 FINAL core). No drift.

## 6. P8 baseline + D2 gaps

- **P8 last baseline**: max content `<text y>` in `svg/p8-tesuto.svg` = 2514.92 (answer line 115/38). The only larger y is 2624.0, which is the page footer (`Lucerna 日语周报 VOL.8 … 第8版／共8版`), not content. 2514.92 < 2560. (Builder claimed 2518.7 — same conclusion; small difference is measurement point, both inside the guide.)
- **D2 junctions**: independent re-scan (venv python + `svglib.text_w`, 2,943 adjacent-run junctions across all 8 SVGs). Worst gap −0.10 px; all 650 sub-zero gaps are within [−0.10, 0) px — sub-pixel advance-width rounding on back-to-back runs, not real overlaps. No collapsed or overlapping junction. P5 y=1771.55 worst junction visually confirmed with a visible blank (the `___ ` run ends with a space, so the ink-to-ink gap is larger than the advance gap).

## 7. Abstract — ISSUE (see issue list)

`ABSTRACT.txt` is present and its facts match the edition, but it is written in **Japanese**, not in the reader's native Simplified Chinese. SOP §9 requires the abstract "用读者母语原生撰写" (written natively in the reader's language). Sibling W51 zh-cn editions follow this: `2026-w51-en-zh-cn` and `2026-w51-ru-zh-cn` abstracts are in Simplified Chinese, and `2026-w51-ja-zh-tw` is in Traditional Chinese. This edition's abstract is nearly verbatim the core-ja abstract (core: "『VIVANT』公開3日で58億円の日本記録、ふたご座流星群14日夜に極大、日銀12月17〜18日に利上げへ、今年の漢字14日発表、M-1決勝と高校駅伝20日、紅白歌合戦の出場歌手と年末のお金と宝くじ。日本語版週報VOL.8、A2〜B2、練習150題。") with only a "Lucerna日本語版VOL.8：" prefix added. It is also news-list framed rather than practice-framed (compare ja-zh-tw: "以150道A2–B2練習讀日語——…").
- Frontmatter `title`/`excerpt` are insert-time fields (written by `insert.py` from the title template and cover.json); no issues `.md` exists in this directory yet, so nothing to check there at production stage.

## 8. Red line

No international politics anywhere. Japanese domestic politics present (BOJ rate decision, cash handouts, PM statements, LDP–Ishin agreement) — allowed, target is Japan. No Chinese domestic politics. Clean.

## 9. .text.md vs web PDF text-layer agreement

- `pdftotext` print vs web: byte-identical (diff exit 0).
- `.text.md` vs web text: identical character multiset (18,739 chars each); the only differences are run-order artifacts of the SVG export vs PDF reading order (e.g. masthead "日本語版 Lucerna" vs "Lucerna 日本語版"). Content agrees.

## 10. TO-FILL — 5, all boxed, none invented

1. P3: 今年の漢字 winning kanji (announced Mon Dec 14).
2. P3: 紅白曲目.
3. P4: 高校駅伝 winners (Sun Dec 20).
4. P5: M-1 winner (Sun Dec 20).
5. P6: 日銀 decision result (Dec 17–18).
Verified 5× in rendered print text and 5× in web text, all boxed as `TO-FILL：…`.

## Issue list

### Issue 1 — ABSTRACT.txt is in Japanese, not reader-native Simplified Chinese (SOP §9)

- **Page / location:** `ABSTRACT.txt` (whole file, 428 B).
- **What is wrong:** The abstract is written entirely in Japanese ("Lucerna日本語版VOL.8：映画『VIVANT』公開3日で58億円の日本記録、ふたご座流星群は12月14日夜に極大、今年の漢字は12月14日に清水寺で発表、日銀は12月17日・18日に利上げへ、M-1決勝と高校駅伝は12月20日、紅白歌合戦の出場歌手と年末のお金と宝くじ。日本語で読む週刊新聞、A2からB2までのレベル別、全150問の練習つき。"). SOP §9 requires the abstract to be written natively in the reader's language — Simplified Chinese for zh-cn readers. It is also a news-list framing rather than the practice framing the SOP requires ("以本周话题为素材的 N 道练习"). The builder's round 1 did not check the abstract's language.
- **Evidence:** SOP.md §9 ("用读者母语原生撰写的一段摘要"); sibling W51 editions `2026-w51-en-zh-cn` and `2026-w51-ru-zh-cn` abstracts are in Simplified Chinese, `2026-w51-ja-zh-tw` in Traditional Chinese — this edition is the only zh-cn abstract not in its reader language. The text is near-verbatim the core-ja abstract.
- **Suggested fix:** Rewrite `ABSTRACT.txt` in Simplified Chinese, practice-framed, following the ja-zh-tw structure, e.g.: "Lucerna日语周报VOL.8：以150道A2–B2练习读日语——电影《VIVANT》上映3天票房58亿日元创日本纪录、双子座流星雨14日夜极大、今年的汉字14日在清水寺发表、日本银行12月17–18日或加息、M-1决赛与高中接力赛20日、红白歌会、年末奖金与年末巨奖。" Then re-measure its SHA/size (the claimed `b23c37b3…` will change) and re-verify no other artifact depends on it.

**Verdict: NOT FINAL — 1 issue.**
