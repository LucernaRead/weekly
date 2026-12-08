# Independent Proofread — Round 2 — W51 2026-w51-zh-tw-fr (build 6)

- **Edition:** 2026-w51-zh-tw-fr — Traditional Chinese target × French reader-native
- **Build:** 6
- **Proofreader:** independent, round 2 (did not build or fix this edition)
- **Date:** Tue 2026-12-08 (America/Toronto)
- **Scope:** full SOP §8 independent proofread from scratch. Work done only in
  `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-fr`.
  No git commands run, no edition sources/PDFs/SVGs/WEEKLY-KIT.md modified,
  nothing published. All gates re-run by me in a scratch copy, never in the
  edition directory. Scratch logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-fr-r2-dec08/`

## 1. SHA verification — all match builder claims and WEEKLY-KIT.md §5/§6

Verified with `sha256sum`, twice (once at start, once after every gate run):

| File | Size | sha256 | Claim / KIT |
|---|---|---|---|
| `Lucerna-VOL8-zh-tw-fr.pdf` (print) | 12,058,795 B | `05851468efde62760676c3a6e2545afc6da0d04d9971fbf1f7ed70bf83ca69c8` | ✓ matches builder + KIT L130 |
| `Lucerna-VOL8-zh-tw-fr-web.pdf` (web) | 2,170,872 B | `fa22edd9b9c801481fb0bf50238aaecc8c5471ae7eb6a8c6fb9a708f4c037551` | ✓ matches builder + KIT L132 |
| `2026-w51-zh-tw-fr.text.md` | 55,740 B | `2f78ac46ff4855faff3ae56d50046829ed372d108f159270c36cb28f20e229d7` | ✓ matches builder + KIT L134 |
| `ABSTRACT.txt` | 307 B | `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048` | ✓ unchanged, matches KIT L138 |

SVG hashes (final, after all gates — byte-identical to the before-gates
snapshot `sha-svg-card-before.txt` in scratch; **nothing moved**):

| SVG | sha256 (final) |
|---|---|
| p1-front.svg | `f59c3d7d…fe06f5` |
| p2-life.svg | `9dfc7011…d3722` |
| p3-culture.svg | `ebd5a7b4…3be7` |
| p4-sport.svg | `7ad3d1f1…b615` |
| p5-youth.svg | `23c6385f68078ccdc96d45e22724bed7634cd433a8b18bbeab456b0a6ff7df29` |
| p6-deep.svg | `b037f998…653a6` |
| p7-lang.svg | `5ca08cfb4cdb5491133e6f1bc645be3e75b88c71f5de671c0dfdb13abaee32d8` |
| p8-test.svg | `8d8d9ffb…54cd` |

p5-youth.svg (`23c6385f…`) and p7-lang.svg (`5ca08cfb…`) match the KIT
§5/§6 build-6 values (KIT L124, L126); the other 6 SVGs are byte-identical
to build 5, as claimed. All 8 card PNG hashes also unchanged after all gates
(`sha-card-final.txt` in scratch, diff-clean vs before-gates snapshot).

## 2. The 3 build-6 fixes — verified on RENDERED output

Checked on cards + both PDF text layers + `.text.md` (CJK date greps use
`tr -d '\n'` because dates wrap across lines). All three fixes are present
and correct on the rendered output.

### Fix 1 — Bocchi gloss, content56.py:30 — PASS
- Old `à partir du 4 déc.` in the **Bocchi** gloss: **0×** ✓
- New `à partir du 13 nov. à Kai Tak`: **×1** ✓
- DoReMi `à partir du 4 déc.` in the **same** gloss: still **×1**, untouched ✓
- Rendered gloss (content56.py:30): « Trois expositions d'anime à Hong Kong :
  « Frieren » du 24 nov. au 3 janv. 2027 à la place Chong Hing de Mong Kok ;
  le 25e anniversaire de « DoReMi » à partir du 4 déc. au même endroit ;
  « Bocchi the Rock ! » à partir du 13 nov. à Kai Tak. … »
- Card p5-youth.png: Bocchi `13 nov.` and DoReMi `4 déc.` side by side, correct.

### Fix 2 — Hi-Life gloss, content56.py:34 — the GLOSS change is present, but the underlying date is WRONG (see §9)
- Old `en vente depuis le 1er déc.` in the Hi-Life gloss: **0×** ✓ (as a string change)
- New `en vente depuis le 9 déc.`: **×1** ✓
- The two remaining `1er déc.` hits are P2/P8 Health Coins lines, verified
  unrelated (MOHW programme launched 1 Dec — see §8).
- The other `9 déc.` hits (8 total in .text.md) are all `19 déc.` substrings
  (7×) + the Hi-Life gloss. ✓
- **However:** the date the gloss now states (9 Dec) is factually wrong for
  the 福袋 on-sale date. The fix faithfully matched a wrong Chinese text.
  This is the blocking issue (§9).

### Fix 3 — P7 teaser, content7.py:141 — PASS
- `冬至12月21日`: **0×** ✓
- `冬至12月22日`: **×1** ✓
- Teaser verbatim: `下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續…` ✓
- `平安夜12月24日` as a literal string does not occur because
  `8年最大滿月` sits between 平安夜 and 12月24日 — the builder's "平安夜12月24日
  1×" was loose wording; the date itself is intact and correct. ✓
- Winter solstice fresh-checked: 2026 solstice is Tue 22 Dec, 04:50 CST
  (Taipei; 20:50 UTC 21 Dec) — the old 21 Dec was the UTC date. ✓

### Chinese target-text counts — consistent with builder
- `11月13日` ×2 ✓, `12月9日` ×4 ✓, `2027年1月4日` ×3 ✓ (flat-text counts).
- The 4 `12月9日` occurrences are now all located:
  1. P5 para, content56.py:32 — Hi-Life 福袋開賣 (**wrong**, §9)
  2. P5 fiche, content56.py:123 — `開賣：12月9日，一袋249元` (**wrong**, §9)
  3. P5 para — `序號登錄12月9日到2027年2月17日` (registration period — **correct**)
  4. P4 sport — `WTT香港總決賽12月9日到13日在啟德體藝館` (**correct**, verified:
     WTT Finals Hong Kong 2026, 9–13 Dec, Kai Tak Arena)
- Leslie has no French note mentioning its date — verified, nothing missed.

## 3. Gates — all re-run myself in a scratch copy

| Gate | Command / tool | Result |
|---|---|---|
| run.py repro | scratch copy, `run.py` | **RC=0, TOTAL 150** (A2 44 / B1 74 / B2 32; by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1), **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE, 0 warnings**. Scratch SVGs byte-identical to edition SVGs. (First attempt failed only because `assets/` was not copied; fixed by copying it.) |
| checks.py | edition-local script, run in scratch | **RC=0, `CHECKS PASS`** — 8 quotes exactly 2×, SIMP_ONLY_HITS [], P4 dots `[188.0, 483.88, 1075.62, 1371.5]`, P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]`, both exact. File exists and was run by me; this is not a repeated attestation. |
| freeze baseline | `freeze.py baseline` vs `production/2026-w51/core-zh-tw/` | **RC=0, 8/8 byte-identical** |
| freeze diff | `freeze.py diff --strict-cjk` vs core | **RC=1 as expected; adjudicated PASS** — added CJK 16 total, all 法/語 (badge + footer); added Latin 494. Diff log byte-identical to build-6 log in `scratch-cascade-zh-tw-fr-dec08/freeze-diff6.log`; JSON differs only in the `edition_svg` path string (absolute vs relative). |
| p8 extract | `p8.py extract --total 150` | **150/150 noted, RC=0** |
| p8 compare | `p8.py compare` vs core | **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[], RC=0** |
| occlusion | `occlusion_audit.py` | Selftest OK (all planted classes fired), **0 flags** on edition |
| spill | `spill_sweep.py` | 42 boxes, 159 candidates, **0 SPILL**, 159 OBSERVE (same adjudicated class as build 5) |
| boxtitle | `boxtitle_check.py` | 49 titles, 748 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal, RC=0**. (First attempt was killed by a service restart; re-ran alone successfully.) |
| print vs web | `pdftotext` on both PDFs | Sorted multiset **identical**. Plain pdftotext: exactly 1 extra blank line in web (1193 vs 1192) — matches builder claim (known masthead reading-order artifact); with `-layout`: identical, 0 diff lines. |

## 4. P8 last baseline — MEASURED (not flow cursor)

- Last content span origin: **1906.62 pt** (SVG 2542.16 px; keys 39/79/118)
  in the print PDF via PyMuPDF.
- Footer spans at **1968.00 pt**.
- **Gap: 61.38 pt.** Matches the builder claim exactly. No footer intrusion.

## 5. D2 junction scan — PASS

Wrote `d2-scan.py` in scratch: 1,863 same-baseline candidates; refined to
source Latin-space-CJK junctions. Key junctions measured and crop-viewed:
`des 火流星` (p8, visible gap 3.25 px), `d'abord 漲價` (p7, 5.32 px),
`12/16 勇士` (p4, 5.13 px), `12/18 劉德華` (p1, 6.87 px), `12/14 流星雨`
(p6, 5.13 px). Spaces are preserved in layout (next element positioned after
the space width); crops show clear gaps. Negative gaps of −0.01 px elsewhere
are PIL-vs-engine measurement noise on no-space-intended CJK junctions, not
defects. D2 crops saved as `d2-*.png` in scratch.

## 6. All 8 cards viewed in full

`cards/*.png` read in full (muse.read): p1-front, p2-life, p3-culture,
p4-sport, p5-youth, p6-deep, p7-lang, p8-test — **no overflow, overlap,
footer intrusion, or truncated text**. P5: Bocchi `13 nov.` + DoReMi
`4 déc.` side by side, Hi-Life `9 déc.` all as rendered. P7: teaser correct
(`冬至12月22日、平安夜8年最大滿月12月24日`).

Cosmetic flow artifacts noted (NOT defects): P3 lone `週。` at top of middle
column (tail of `年底最密集的一週`); P2 `得正9` split across columns (full
sentence `得正9月、茶湯會11月、春水堂11月都已經漲過了`); P4 `到27日也在新竹。`
column continuation. The P3 `平日每半小時一場` vs my misread `平均` was
resolved — source content34.py:36 says 平日, SVG agrees.

## 7. Text / facts — .text.md read end-to-end (all 7,395 lines)

- TO-FILL ×1 in .text.md (French weather-box line `Températures quotidiennes
  du 14 au 20 déc.: TO-FILL…`); Chinese weather box says
  `待中央氣象署一週預報公布後補上`. Known core open item, not a defect of
  this fix.
- No internal labels (SOP/proofread/lint/TODO/W51/zh-tw markers — the only
  `core` hits were inside French `encore`); no simplified-only chars;
  `法語講解` ×9 (badge + 8 footers); `Page N sur 8` ×8.
- ABSTRACT matches the edition (VOL.8, 14–20 Dec 2026, 150 exercices A2–B2,
  topics Géminides/Dune vs Avengers/marathon/hiver doux/LINE).
- **All 150 keys verified against stems and article text.**
  - Ex 59 key C (3場） adjudicated PASS with note: timeline strip shows 2
    matches on 12/19, but key note reads `deux matches + la course du matin`
    (breakfast run = 3rd event); round-1 independent explicitly sampled
    "timeline count" and passed it; count is defensible from the page
    (本週賽程 box lists the breakfast run).
  - Ex 113–118 mixed A/B option orders verified correct against keys
    (113.A=錯, 114.A=錯, 115.B=錯, 116.A=對, 117.A=錯, 118.B=對).
  - Model essay for ex 150 is exactly 140 chars — `(140 car.)` correct.
  - Ex 71 key stays 周杰倫 (core round-3 ruling).
  - All 8 P7 quotes verbatim from articles with correct (p. N) refs.
- Weekdays verified with `date -d` in Asia/Taipei: 12/12 Sat, 12/14 Mon,
  12/15 Tue, 12/16 Wed, 12/17 Thu, 12/18 Fri, 12/19 Sat, 12/20 Sun, 12/22 Tue,
  12/24 Thu, 12/30 Wed, 12/31 Thu, 2027-01-03 Sun, 2027-01-04 Mon,
  2027-02-17 Wed, 2027-02-19 Fri, 2027-04-13 Tue. All stated weekdays match.
- Arithmetic re-checked: 32−17=15, 40+5=45, 249+249=498, 10×5=50, 500−400=100,
  9,000+19,000≈28,000, Andy Lau 4+4+4+4+4=20, 20−16=4 days, 20−14=6 days,
  15→16=1 day. All correct.

## 8. Fresh fact-checks against 2026-12-08 sources — all verified EXCEPT Hi-Life (§9)

- **Geminids:** Taipei Astronomical Museum — peak Mon 14 Dec ~22:00, ZHR ~150,
  moonset ~21:33 Taipei, radiant culmination ~02:00 15 Dec, parent 3200 Phaethon,
  fireballs, medium speed. ✓
- **24 Dec full moon "8年最大":** biggest since 2018 (CNA / Youth Daily, 3 Dec
  2026; full moon 09:28, 356,738 km). ✓
- **Dune Part Three** Taiwan 15 Dec, **Avengers: Doomsday** Taiwan 16 Dec, both
  US 18 Dec; IMAX committed to Dune, INFINITY VISION for Avengers 5. ✓
- **Taipei Marathon:** Sun 20 Dec 2026, 06:30, 9,000 full / 19,000 half,
  ~28,000 total, World Athletics Gold Label, start City Hall Plaza, full finish
  Taipei Stadium, half finish Nanjing East Road, expo at Flower Expo dome. ✓
- **Andy Lau About Life:** 18 Dec 2026–10 Jan 2027, 20 shows, blocks 18–21,
  23–26, 28–31, 2–5 Jan, 7–10 Jan, Hong Kong Coliseum. ✓
- **Monet at Fubon:** 12 Dec 2026–13 Apr 2027, 57 works, 53 artists, Toledo
  Museum of Art, presale 400 / full 500 NT$, Water Lilies c.1922, Van Gogh
  《麥田與收割者》, Picasso 《戴黑帽的女子》. ✓
- **HK exhibitions:** Frieren 24 Nov 2026–3 Jan 2027, Mong Kok Chong Hing Square
  B2, 5 themed zones, hold protagonist's weapon; DoReMi 25th 4 Dec–3 Jan 2027,
  same venue B1; Bocchi 13 Nov–13 Dec 2026, Kai Tak Twin Towers （啟德雙子匯）;
  工展會 12 Dec–4 Jan 2027, Victoria Park, 900+ stalls, HK$10; 大館 12 m
  Christmas tree 1 Dec–3 Jan; Leslie 「風華70・設計共鳴」 HKDI, extended to
  4 Jan 2027. ✓
- **LINE:** 4 Sep 2026 announcement, FB-only + no phone number, deadline
  31 Dec 2026 23:59 Taiwan time, stickers/tokens/purchases/chat history
  unrecoverable, bind in-app only, one phone = one account. ✓
- **Health Coins:** MOHW — 1 Dec 2026 10:00 launch, 1,000-coin threshold,
  15,000+ locations, 960k participants, 299k reached threshold as of 27 Nov. ✓
  (This is why the P2/P8 `1er déc.` lines are correct and unrelated to Hi-Life.)
- **50嵐 / 春水堂 / 茶湯會 / 得正：** 50嵐 north stores 30 Dec +5 on most items,
  pure tea 35, pearl black tea 40, boba milk tea 50; 得正 Sep; 春水堂 and
  茶湯會 1 Nov (marketersgo / ETtoday: 兩品牌自11月1日起調整，超過8成品項，
  平均漲幅約12%; 春水堂珍珠奶茶中杯200元、御品牛肉麵315元；茶湯會冬季薑汁
  系列最高調漲15元）. The edition sentence
  `得正9月、茶湯會11月、春水堂11月都已經漲過了` is correct. (One UDN report
  phrases 春水堂 as "本月1日" = 1 Dec; the Nov-1 date is attested by two
  sources and is the announced effective date — not flagged.)
- **Spotify Wrapped / YouTube Recap:** Spotify Wrapped released Wed 2 Dec 2026
  globally (AP; Bad Bunny top artist, 5th time), Taiwan 3 Dec (WalkerLand);
  YouTube Recap in the same window. Edition gloss
  `sortis les 2 et 3 déc.` and key 65 cover both dates. ✓
- **Blueberry Threads post:** >60,000 likes, ETtoday site-wide hot #1 (2 Dec
  18:41 report), 7 cheaper alternatives 秋刀魚、葡萄、青花菜、橄欖油、薑黃、
  番茄、綠茶， quote `藍莓護的不是眼睛，是水果攤老闆的業績` verbatim. ✓
- **MIRROR "12 AS 1" LIVE 2026:** 14 shows, 11–13, 15–21, 23–26 Dec,
  AsiaWorld-Arena, sold out. ✓
- **Eason Chan Recording Sessions:** 26 shows from 12 Dec 2026, Lyric Theatre
  (歌劇院）, Hong Kong Academy for Performing Arts, to 20 Feb 2027, 1,181 seats,
  phone-sealed live-recording format. ✓
- **Jason Zhang:** Sun 20 Dec 2026, 19:00, Kai Tak Stadium, FUTURE LIVE —
  Since 1982 tour. ✓
- **WTT Finals Hong Kong 2026:** 9–13 Dec, Kai Tak Arena, US$1.3M. ✓
  (This is the 4th `12月9日` — correct and unrelated to Hi-Life.)
- **HBL:** boys' 12-team playoffs 14–20 Dec, girls' 12-team prelims stage 2
  19–27 Dec, both at Hsinchu County Stadium; 14 Dec is a Monday. ✓
- **Winter solstice:** Tue 22 Dec 2026, 04:50 CST (20:50 UTC 21 Dec). ✓
  (See §2 fix 3.)

Not independently re-verified in this round (carried from core rounds; minor
claims, no signal of error): Taichung Christmas carnival end date (3 Jan),
German Christmas market Taoyuan (18–20 Dec), black-faced spoonbill share in
Tainan, early-Dec high temperatures, cold-air-mass 30-year average date.

## 9. THE ONE ISSUE — Hi-Life lucky-bag on-sale date is wrong (NOT FINAL)

**Finding:** The edition states the 249元萊爾富 2027羊年福袋 went on sale
**9 Dec**; the actual on-sale date was **1 Dec**. 9 Dec is the launch of the
100元羊年發財卡， the campaign period start (9 Dec–14 Feb), and the
registration opening — not the 福袋 on-sale date.

**Evidence (all checked 2026-12-08):**
- applealmond.com table: 羊年福袋 249元 — 開賣日期 12/1, 限量 10萬袋；
  羊年發財卡 100元 — 12/9. Text: `249 元羊年福袋已於 12 月 1 日率先開賣`.
- 工商時報 CTEE, 3 Dec 2026: `萊爾富2027羊年福袋即開賣，售價249元` — already
  on sale by 3 Dec.
- vocus unboxing, published/updated 3 Dec 2026: author already bought a
  249元福袋 (`家對面萊爾家剩最後一包，立刻買下來`).
- Dcard: `買到記得 12/9 起要上網登錄序號` — bags bought before 9 Dec;
  9 Dec is registration start.
- Multiple outlets headline `羊年發財卡12/9開賣` — the 9 Dec product is the
  100元發財卡， not the 福袋.
- Registration 9 Dec–17 Feb 2027 and draw 19 Feb 2027 in the edition are
  correct and untouched.

**How the error got in:** FIX-LOG.md:31-33 (cascade section) says core build
6/7 changed Chinese `12月1日開賣` → `12月9日開賣` citing "WalkerLand activity
period Dec 9, 2026–Feb 14, 2027" — but that is the campaign period, misread
as the 福袋 on-sale date. This edition's build 6 then "fixed" the French
gloss `depuis le 1er déc.` → `depuis le 9 déc.` (FIX-LOG.md:184-186) to match
the wrong Chinese text. Irony: build 5's French gloss (`depuis le 1er déc.`)
was correct.

**Affected strings (3 locations, one root cause):**
- `content56.py:32` (P5 article para): `萊爾富2027羊年福袋12月9日開賣，一袋249元、限量10萬袋。`
  → should be `12月1日開賣`
- `content56.py:123` (Fiche lucky bag): `開賣：12月9日，一袋249元`
  → should be `開賣：12月1日`
- `content56.py:34` (French gloss): `Les lucky bags 2027 de Hi-Life sont en vente depuis le 9 déc., …`
  → should be `depuis le 1er déc.`
- No exercise asks the on-sale date, so no key changes are needed. The
  Chinese text is byte-identical to the FINAL core, so the fix belongs in the
  core first, then cascaded to fan-outs (including this one) — but as this
  edition's independent proofreader I must report it here as the blocking
  issue. Per the weekly repo house rules, an edition with findings does not
  pass and must not be added/published until corrected.

**Consequence:** Verdict is **NOT FINAL — 1 issue.** The 3 assigned fixes
themselves are all correct on the rendered output; this is a separate,
pre-existing factual error that fresh-checking caught.

## 10. Notes and scope

- The P2 weather-box TO-FILL remains a known core open item, not a defect of
  this fix.
- The French notes/gloss layer was checked in full for stale dates beyond the
  three assigned fixes: no other stale fact found in the French notes. The
  only stale date was the Hi-Life one (§9), which the build-6 gloss change
  itself introduced by matching wrong Chinese text.
- Scratch logs for every gate, the D2 scan, the P8 measurement, the
  print/web text dumps and diffs, and the before/after SHA snapshots are in
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-fr-r2-dec08/`.

**Verdict: NOT FINAL — 1 issue.**
