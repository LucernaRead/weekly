# Independent Proofread — W51 zh-tw-fr (VOL.8) — Round 1

**Proofreader:** independent (did not build this edition)
**Date:** 2026-12-07
**Edition:** `2026-w51-zh-tw-fr` (Traditional Chinese target, French reader native)
**Core:** `core-zh-tw` (FINAL, round-3, 0 issues)
**Builder's report:** `proofread-round1.md` — read; every claim re-verified independently below. Do not take its claims on trust.

## 1. Artifacts — SHAs verified (match claimed values)

| Artifact | Size | SHA-256 | Match |
|---|---|---|---|
| Print `Lucerna-VOL8-zh-tw-fr.pdf` | 12,056,304 B | `82809b9ab70e23763929e48319f7ae3252316dfb0bd7fa5a4bc47af444d95516` | ✓ |
| Web `Lucerna-VOL8-zh-tw-fr-web.pdf` | 2,167,831 B | `38c16f26c353e8bcf389d69b732f10301c06e408f50d19e8dd2feceabb86d54e` | ✓ |
| `.text.md` | 55,694 B | `8870cf27bfff35313c010730608d2174a1c6258089811138dda163b0a68b8c6f` | ✓ |

Scratch / logs: my own dir `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-fr-dec07-ind/` (the scratch dir named in the task, `.../scratch-proof-zh-tw-fr-dec07/`, does not exist).

## 2. Gates re-run — all pass

- **freeze baseline** (core rebuild): **8/8 SVGs byte-identical**; core SVGs unchanged by the run.
- **freeze diff `--strict-cjk`**: RC=1, adjudicated PASS — only added CJK chars are 法/語 from the `法語講解` badge + footers (p1–p7: 法1/語1–2 each; p8: 語1). Added Latin strings are the French layer (expected for a fan-out).
- **p8 extract**: **150/150** noted. **p8 compare vs core: CLEAN, keydiff=[], missing=[], extra=0.**
- **occlusion audit** (incl. selftest): **0 flags** on edition; core 0; NEW vs core 0.
- **checks.py**: PASS (8 quotes 2×, SIMP_ONLY_HITS [], chart dots exact p4/p6).
- **boxtitle_check.py**: 49 titles, 748 body lines, **0 DEFECT / 0 OBSERVE / 0 marginal**.
- **spill_sweep.py**: 42 boxes, 159 candidates, **0 SPILL, 159 OBSERVE** (same class as core's 152).
- **run.py totals** (per builder, not re-run): TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; MCQ key balance A 21 / B 21 / C 25 — identical to core).
- **Print vs web PDF text**: byte-identical modulo blank lines (PyMuPDF extraction, diff RC=0 after blank-line normalization). Both 8 pages.

## 3. Target identity — byte-identical to FINAL core

- Target content byte-identical to the FINAL core (freeze diff adjudication, §2).
- All 150 printed keys match the core (p8 compare CLEAN); **ex. 71 key 周杰倫 unchanged** (core round-3 ruling respected).
- **Ex. 9 key `18` verified correct**: stem 「北美兩片12月___日同日對決」 — both films open in the US Dec 18.
- Lantern name 「童話奇想曲」 present on P3 (earlier "empty guillemets" worry was a regex artifact of split text elements).

## 4. French explanation layer — complete

- `法語講解` ×9 (badge + 8 footers) ✓; `Page N sur 8` ×8, one per page ✓.
- French furniture present: bands Vie/Culture/Sport/Jeunesse/Lecture approfondie, heads, box titles, keys header `Corrigé — dans l'ordre des pages…`, `Toutes les notes en français`, footers.
- No leftover English furniture beyond intentional keeps (About Life tour title, IMAX, INFINITY VISION, WTT/TPBL/HBL, LINE, Spotify Wrapped, YouTube Recap, named entities, Culture/Sport bands, photo credits in English as in core).
- Masthead kicker: core `台灣　香港　TAIWAN AND HONG KONG` → edition `TAÏWAN ET HONG KONG` — translated, same function; checked, not an issue.

## 5. Facts re-checked against fresh sources (2026-12-07) — all verified except §8

- **Geminids:** peak Dec 14 ~14:00 UTC (= 22:00 Taipei), ZHR up to 150, parent asteroid 3200 Phaethon, moon sets early evening, best after ~2am Dec 15. Sources: timeanddate, IMO via starwalk, NBAS. ✓
- **Dune 3 Taiwan Dec 15 (Tue) / Avengers: Doomsday Dec 16 (Wed), both US Dec 18; IMAX for Dune; Avengers first in series without IMAX, INFINITY VISION.** Sources: Wikipedia zh, managertoday, YouTube official. ✓ (P1 Chinese 「比美國早兩天」 is loose for Dune (3 days) but the French gloss is precise — "deux jours avant les États-Unis" for Avengers, Dec 16→18; not counted.)
- **Taipei Marathon Sun Dec 20 06:30, 9,000 full / 19,000 half / ~28,000 total, breakfast run Dec 19, Gold Label.** Sources: taiwanwhatson, trip.com, fatmarathoner. ✓
- **Monet/Fubon:** Dec 12 2026–Apr 13 2027, 57 works, 53 artists, presale 400 / full 500 NT$. Sources: anthology-art, ctee, La Vie, walkerland. ✓
- **Concerts:** Andy Lau About Life 20 shows, Coliseum, from Dec 18 ✓; MIRROR 14 shows AsiaWorld-Expo Dec 11–26 ✓; Eason Chan 26 shows from Dec 12 ✓; Jason Zhang Kai Tak Stadium Dec 20 ✓ (The Beat, HK Ticketing).
- **Taichung Christmas Carnival** Dec 14–Jan 3 2027, main lantern 「童話奇想曲」 17 m, 17:30–22:00, old station/Green River/Liu River ✓.
- **LINE:** Facebook-only accounts without phone number deleted unless number added by Dec 31 23:59; stickers/tokens/chat history lost; in-app only ✓ (bnext, managertoday, 4gtv).
- **50嵐 north:** Dec 30, +5 NT$ most items, pearl black tea medium 40 NT$ (→45) ✓ (ctee, biggo).
- **Health Coins:** from Dec 1, 1,000-coin threshold, 15,451 outlets (>15,000), 299,000 people reached threshold (29.9萬) ✓ (MOHW press release, CommonWealth).
- **Spotify Wrapped** launched Dec 2; Taiwan charts Dec 3; Jay Chou #1 Taiwan artist; MrBeast #1 Taiwan creator ✓. YouTube Recap Dec 1–2; edition's "2 et 3 déc." matches the Taiwan-charts timeline; not counted as an error.
- **Blueberry post:** Threads, 1 fistful/day × 1 month, "變得超窮", 60,000+ likes, nutritionist's 7 alternatives (sanma, grape, broccoli, olive oil, turmeric, tomato, green tea) match exactly ✓ (cava, 4gtv, videoland). ETtoday #1 ranking not independently confirmed but story virality confirmed; not counted.
- **Anime/exhibitions:** Frieren Nov 24–Jan 3 2027, Chong Hing Square Mong Kok ✓; DoReMi 25th from Dec 4, same venue ✓; 工展會 Dec 12–Jan 4, 900+ stands, HK$10 ✓; 大館 12 m tree Dec 1–Jan 3 ✓.
- **HBL:** boys 12強複賽 Dec 14–20 Hsinchu; girls 預賽第二階段 Dec 19–27 ✓. **WTT Finals** Hong Kong Dec 9–13, Kai Tak Arena ✓.
- **TPBL:** Dec 17 DEA–Mars ✓; Dec 19 Kings–Aquas ✓; Dec 20 Kings–Lioneers ✓. **Braves** home Dec 16 vs Yankee Engineering, Dec 19 vs Pilots, Dec 20 vs GhostHawks ✓; Braves 4–0 first (P League table 4-4-0, 1.000) ✓.
- **Spoonbills:** Tainan 2,439 = ~1/3 of global 7,081; Qigu/Xuejia ✓ (Tainan City gov). **Cold air mass:** none as of Dec 7; 30-yr average Dec 8; cooling signal ~Dec 14; threshold ≤14°C Taipei min ✓ (kaohsiungtimes / Taiwan Typhoon Forum analysis).
- **P7 teaser:** winter solstice Dec 21 ✓; Dec 24 full moon is the biggest since 2018 ("自2018年以來的最大滿月", 8 years) ✓ (Taipei Planetarium via travel.taipei / Youth Daily; starwalk).
- **Weekdays re-checked** with `TZ='Asia/Taipei' date -d`: Dec 14 2026 Mon ✓, Dec 15 Tue ✓, Dec 16 Wed ✓, Dec 18 Fri ✓, Dec 19 Sat ✓, Dec 20 Sun ✓, Dec 7 Mon ✓, Dec 8 Tue ✓, Dec 31 Thu, Jan 3 2027 Sun, Feb 19 2027 Fri, Apr 13 2027 Tue.

## 6. TO-FILL / F-MAIL / red line / reader-facing rules

- **TO-FILL ×1** (P2 weather box Dec 14–20): verbatim, boxed, unfilled; no temperatures invented. French grey para carries "TO-FILL après la prévision hebdomadaire du CWA" ✓.
- **F-MAIL:** P7 `Coin des lecteurs` carries editor's example letter (Chinese target text) + French disclosure "Une lettre d'exemple de la rédaction, pas une vraie lettre. La promesse est reportée à VOL.9."; no reader letter invented ✓. Core disclosure matches.
- **Red line:** no international politics anywhere (topics: meteors, films, Monet, concerts, carnival, marathon, basketball, Wrapped, blueberries, anime, lucky bags, spoonbills, weather) ✓.
- **Reader-facing rules:** no internal labels/codes/week numbers/"cover"/language-country kickers; `.text.md` H1 `# VOL.8 · Traditional Chinese text · French explanations` — no masthead name (differs from core-en export H1 `# Lucerna — Traditional Chinese Weekly, VOL.8`, but that is the export script's own format; checked, not an issue).

## 7. Rendered cards viewed — all 8

Viewed `cards/p1-front.png` … `cards/p8-test.png` myself: no overflow/overlap/cut-off/footer intrusion; P8 keys fit (all 150 keys in 4 columns, ending well above the footer). Observations, not issues:

- P3: orphaned "週。" at the top of column 2 (tail of the Andy Lau article's final sentence "…年底最密集的一週。"). The core's own P3 card has the identical orphan on its own line — same accepted flow-break class, readable. Not counted.
- P6: the word 不冷 is split across columns ("不" at the end of column 1, "冷，" at the top of column 2). Same accepted mid-phrase flow-break class the core's rounds already accept (cf. core round-1 P5 note); readable. Not counted.

## 8. Issues — 3 factual errors, all inherited from the core

The fan-out is **faithful** to the core in all three cases: the French layer repeats the core's wrong dates. The fixes must be made in the **core first** (`core-zh-tw/content56.py`) and then re-fanned-out; this edition's French layer needs no independent correction beyond the core fix. No exercise key depends on any of the three dates (ex. 67/81 are Frieren; lucky-bag keys use price/amount/draw date).

### Issue 1 — Hi-Life 2027 lucky bag on-sale date "12月1日" is wrong; should be Dec 9, 2026

- **Location:** core `content56.py` L32 「萊爾富2027羊年福袋12月1日開賣」; edition P5 article 「萊爾富2027羊年福袋12月1日開賣」; P5 Fiche lucky bag 「開賣：12月1日」; French Notes (P5) "Les lucky bags 2027 de Hi-Life sont en vente depuis le 1er déc."
- **Evidence:** official activity period Dec 9, 2026–Feb 14, 2027 for the whole series (發財卡 + 福袋 + 3C福袋) per WalkerLand (2026-12-04), ctee, myhousing, blocktempo, 聚財網 (Dec 3, 17:29). No source supports Dec 1; targeted search `"萊爾富" 福袋 "12月1日"` found nothing. (Dec 1 in the ctee Christmas article is 7-ELEVEN's Christmas bags, not Hi-Life.)
- **Fix:** change 12月1日 → **12月9日** in the core article + Fiche + French note ("en vente depuis le **9** déc."). Then re-fan-out.

### Issue 2 — Bocchi the Rock! exhibition start "12月4日起" is wrong; opened Nov 13, 2026

- **Location:** core `content56.py` L28/L30; edition P5 article 「《孤獨搖滾！》動畫展12月4日起在啟德雙子匯」; P5 Fiche anime 「孤獨搖滾：12月4日起，啟德雙子匯」; French Notes (P5) "« Bocchi the Rock ! » à partir du 4 déc. à Kai Tak".
- **Evidence:** Klook official ticketing Nov 13–Dec 13, 2026, SOGO Kai Tak, The Twins 9/F; GNN (Nov 13 opening); The Beat Asia (Nov 13–Dec 13). The core copied DoReMi's Dec 4 start onto Bocchi. Venue (Kai Tak) is right; start date wrong.
- **Fix:** change 12月4日起 → **11月13日起** in the core article + Fiche + French note ("à partir du **13 nov.**"), and ideally add the end date 12月13日 (「11月13日到12月13日」 / "du 13 nov. au 13 déc."). Then re-fan-out.

### Issue 3 — Leslie Cheung 「風華70・設計共鳴」 end "展到12月13日" is wrong; extended to Jan 4, 2027

- **Location:** core `content56.py` L29; edition P5 article 「張國榮紀念展「風華70・設計共鳴」展到12月13日」.
- **Evidence:** HKDI exhibition extended to Jan 4, 2027 (jetsotoday, iplayhk; booking form 12.9.2026–4.1.2027; free entry, HKDI A002-3). Extension was public by ~Nov 15–29, before the core was built (~Dec 5–6). The core conflated it with Bocchi's Dec 13 end.
- **Fix:** change 展到12月13日 → **展到2027年1月4日** in the core article. Then re-fan-out.

## 9. Not counted — residual unverified items

- **Feb 19, 2027 lucky-bag draw date** (ex. 76 key, Fiche 「開獎：2027年2月19日」, French "tirage le 19 fév. 2027"): unverified — no text source confirms or contradicts it; registration closes Feb 17 23:59 (confirmed), so a Feb 19 draw is plausible and likely from the official event images, which I could not read (Hi-Life site returned Akamai "Access Denied" to curl even with Referer; browser.open on the image URL returned the image but no OCR text). Not counted.
- **Moonset 21:33** (P1 notes): not in the task's fact list; edition cites Taipei Planetarium forecasts as source; not independently verified.

## 10. Summary

SHAs verified; all gates re-run and green; target byte-identical to FINAL core; French layer complete; all 8 cards viewed and clean; facts re-checked against fresh sources. Three printed dates are wrong against fresh sources — all three are core errors carried faithfully into this fan-out. Fix the core, then re-fan-out.

**Verdict: NOT FINAL — 3 issues.**
