# Independent Proofread — Round 4 — 2026-w51-zh-tw-nl

- **Edition:** 2026-w51-zh-tw-nl (Traditional Chinese target × Dutch reader explanations, VOL.8, issue week Mon 2026-12-14 – Sun 2026-12-20)
- **Round:** 4, independent (SOP §8, from scratch; fix agent's claims not taken on trust)
- **Proofreader session:** 041bfec1-0cbc-4fb8-a9bc-e87621ed5d2f, 2026-12-08
- **Scratch / logs:** `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-nl-r4-dec08/`
- **Under review:** cascade fix + build with self-proofread round 3 (fix agent, NOT independent)

## Verified SHAs (re-computed from disk 2026-12-08; all match the fix agent's claims exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-nl.pdf` (print) | 11,703,781 | `f3c7da12b971f1342d85fd28e126fae2d94ad6419e66b38821c9badf36be5fdd` |
| `Lucerna-VOL8-zh-tw-nl-web.pdf` (web) | 2,116,529 | `94c1c4b92d56ed654963e365828fae17970b27f479485175c53e959d11b91260` |
| `2026-w51-zh-tw-nl.text.md` | 55,824 | `6158447c89312e3a469e13e3c2c20ee118356d1db29a9cf9b9999a9d33481fa7` |
| `ABSTRACT.txt` (unchanged) | 341 | `084c0e87b0305708a253895835fcaa331ae24e49ac65cb321619bbf261e7ef3f` |

SVG hashes verified against KIT §5 (first-16): p1 `9ae9baa07f03149e…`, p2 `3c0c13744fdea872…`, p3 `020d8b8bdf0b6c73…`, p4 `067ef868cf69d34d…`, p5 `8531b374e7c40484…`, p6 `cfab0d2b4ec60677…`, p7 `5fe620df67658835…`, p8 `be587f99260ae515…`.

## (1) P5 dates — Chinese paras/fiches AND Dutch glosses; stale-Dutch sweep

- P5 paras byte-identical to core build 7 (`content56.py:28, 29, 32, 113, 114, 115, 123`; `content34.py:96-97`): Bocchi 11月13日起；Leslie Cheung 「風華70・設計共鳴」展到2027年1月4日；Hi-Life 2027羊年福袋 12月9日開賣；DoReMi 12月4日起 intact.
- Dutch glosses correct: `content56.py:30` "de Bocchi-anime-expo vanaf 13 november"; `:34` "sinds 9 december te koop".
- Full grep of every Dutch date string in all five content modules (`content12/34/56/7/8.py`): **no Dutch note anywhere mentions the Leslie end date** (no "Leslie"/"Cheung" in any Dutch string). Every other Dutch December date is a genuinely different fact, each cross-checked against its own Chinese fact: 健康幣 from Dec 1 (`content12.py:128, 176`); WTT final Dec 9–13 / final day Dec 13 (`content34.py:161, 212`); Geminiden maximum Dec 14, Taichung carnival Dec 14 (`content12.py:43, 81, 85, 98`; `content34.py:56`); plus Dune Dec 15/16, marathon Dec 20, LINE Dec 31, 50嵐 Dec 30.
- In all three text layers (print layout, web layout, `.text.md`, whitespace-normalised): `11月13日起` ×2, `2027年1月4日` ×3, `12月9日開賣` ×1, `12月4日起` ×2. Stale strings 0×: `展到12月13日`, `12月1日開賣`, `真跡正在富邦美術館展出`, `孤獨搖滾：12月4日`.
- Note: `12月1日` ×4 in the text are the Tai Kwun tree (Dec 1–Jan 3) and 健康幣 (from Dec 1) — different facts, correct. `12月13日` appears 0× as a contiguous substring in pdftotext output only because of column-interleave extraction (the WTT "決賽日是12月13日" is split across columns in extraction); it is present in source `content34.py:160` and visible on the P4 card.

## (2) Lepelaar name

- `Zwarte lepelaars` / `zwarte lepelaars` / `zwartmaskerlepelaars` / `zwartkopplepelaars`: **0×** in all `content*.py`, all 8 SVGs, `.text.md`, and both PDF text layers. The only `zwarte` hits (×2) are "zwarte thee" (black tea) in the 健康幣 gloss (`content12.py:128`) — unrelated.
- `Kleine lepelaars` ×1 (band header, `content56.py:138`, visible on P6 card) + `kleine lepelaars` ×3 (P6 gloss `:149`, keys 91 `:192` and 98 `:212`, both seen on P8 card). Plural/lowercase correct in context.

## (3) Monet caption

- Caption in source, SVG, both PDFs, `.text.md`: 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」 / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)". Byte-identical to core `content34.py:96-97`.
- Image itself verified: `assets/monet.jpg` (1000×961) viewed; bottom-right signature enlarged (crop in scratch as `monet-sig-br.png`) reads "Claude Monet 1906". NOT a Toledo c.1922 reading.
- Fresh web checks 2026-12-08: AIC Water Lilies 1906 confirmed (Wikipedia Monet series list: 1906, Art Institute of Chicago, 89.9×94.1 cm; Google Arts & Culture: 1906, AIC). Toledo Water Lilies c.1922 confirmed (anthology-art.org Fubon–Toledo II page: "Monet's Water Lilies of about 1922, 200.7 cm high and 213.4 cm wide"). Fubon exhibit confirmed: Dec 12, 2026–Apr 13, 2027, 57 works, 53 artists, 預售400/全票500 (travel.taipei, anthology-art.org, WalkerLand). Article's 「莫內《睡蓮》來台北了」 and ex. 66 / key 37 stay true because the exhibited Toledo work is a Water Lilies.

## (4) All 8 cards viewed

`cards/p1-front.png` … `cards/p8-test.png` all viewed: no overflow, overlap, cut-off, or footer intrusion. P3 new caption clean under the Monet image; lone "過。" at column-2 top is the pre-existing standard flow orphan, identical to core. P5 all three fixed dates visible in para, gloss, and file boxes. P6 band header + gloss + timeline clean. P8 all 150 keys present, keys 91/98 read `kleine lepelaars`, keys end well above footer. P2 weather box shows TO-FILL (known open item, core fill round). Footers read `Lucerna　繁體中文週報 VOL.8　繁體中文正文　荷蘭語講解　Pagina N van 8` on all pages.

## (5) Gates re-run by me (logs in scratch dir)

- `run.py` (in scratch copy `build-copy/`): rc=0, TOTAL 150; levels A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main ends y=2357, P5-main 2259, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560). Log: `run-r4.log`.
- **Caveat:** `content*.py` hardcode `OUT` to the edition `svg/` dir, so the "scratch copy" `run.py` still rewrote the edition SVGs (mtimes 2026-12-08 08:43 UTC). Hashes afterwards were byte-identical to KIT §5 and to my pre-run verification — no content change; this also corroborates the freeze baseline.
- `checks.py`: **There is NO `tools/checks.py`** (verified: `ls /home/hatch/workspace/weekly-git/tools/checks.py` → No such file). The check that exists is the **edition-local** `production/2026-w51/2026-w51-zh-tw-nl/checks.py` (also present in the core dir). First run in the scratch copy failed rc=1 only because the copy had no `svg/` subdir (PHRASE 0×, FileNotFoundError on `svg/p4-sport.svg`); after copying the edition SVGs into `build-copy/svg/`, re-run: rc=0, **CHECKS PASS** — 8 quotes exactly 2× each, SIMP_ONLY_HITS [], P4 dots `[188.0, 483.88, 1075.62, 1371.5]`, P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]`. Log: `checks-r4.log`.
- `freeze.py` baseline: rc=0, **8/8 SVGs byte-identical**. Log: `freeze-baseline-r4.log`.
- `freeze.py diff --strict-cjk` (core vs edition): rc=1, the known strict-CJK furniture outcome — added CJK only 荷/蘭/語 (footer `荷蘭語講解`), 589 added Latin strings = the Dutch translation (was 590 pre-fix; the Monet caption EN now matches core). Adjudicated as expected. Log: `freeze-diff-r4.log`.
- `p8.py extract`: rc=0, **150/150**. `p8.py compare` vs core P8: rc=0, **CLEAN** (`missing=[] extra_count=0 uncertain=[] keydiff=[]`). Logs: `p8-extract-r4.log`, `p8-compare-r4.log`.
- `occlusion_audit.py`: rc=0, selftest OK, **0 flags**. Log: `occlusion-r4.log`.
- `boxtitle_check.py`: rc=0, **49 titles, 828 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal**. Log: `boxtitle-r4.log`.
- `spill_sweep.py`: rc=0, **42 boxes, 0 SPILL, 168 OBSERVE** (adjudicated non-spill, same as prior rounds). Log: `spill-r4.log`.
- D2 junction scan v2 (`d2-scan2-r4.py`, copied from cascade scratch): print 1,357 / web 1,357 junctions, identical sets; 797 NOSPACE / 560 UNMATCHED; **0 SPACE verdicts**. Log: `d2-r4.log` (also contains a core-print section: 2,182 junctions, 0 SPACE).
- Print/web PDF text: `pdftotext -layout` both 109,645 B, whitespace-normalised identical; raw byte-diff only line 7, the known masthead spacing artifact (`Lucerna VOL.8` vs `Lucerna VOL.8`). Plain `pdftotext`: 51,089 / 51,090 B. All 150 key values found in both PDFs' extracted text (my SVG-node parser flagged only key 76 "2月19日" as unparsed because the value spans two SVG text nodes; it IS present in both PDF texts, line 2610 of print-plain). Logs/texts: `print-layout.txt`, `web-layout.txt`, `print-plain.txt`, `web-plain.txt`, per-page `print-p1.txt` … `print-p8.txt`.

## (6) D2 junction scan

Done above: 0 SPACE verdicts, sets identical.

## (7) P8 last baseline MEASURED (PyMuPDF, both PDFs)

Lowest key-number span origin y=**1907.0 pt** (127 key-number spans; key 38/78/117 row); footer baseline y=**1968.0 pt** (`Pagina 8 van 8`); **61 pt gap**. Per-page minimum font: [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt on both PDFs; overall minimum 9.75 pt (P8 keys, SOP §1.1 floor); 0 spans below 9.75 pt.

## (8) Facts fresh-checked against 2026-12-08 sources

All confirmed via web search on 2026-12-08 (Taipei Astronomical Museum / travel.taipei, Wikipedia, HKDI, WalkerLand, official marathon/WTT sources, MOHW, LINE coverage, ctee/ETtoday, HBL schedule pages, Spotify/YouTube recap coverage):

- Geminids: max Dec 14 (Mon) ~22:00, ZHR ~150, moon sets ~21:30 (paper: 21:33), radiant near zenith ~02:00 Dec 15, parent 3200 Phaethon, 35 km/s, fireballs. Weekdays verified by `date -d` (Asia/Taipei): Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 31 Thu, Jan 3 2027 Sun, Jan 4 2027 Mon, Feb 19 2027 Fri — all match the paper's weekday labels.
- Dune 3 / Avengers 5: Taiwan Dec 15 / Dec 16, North America both Dec 18, 2026; Villeneuve "deeply disappointed" by the clash; IMAX committed to Dune (US IMAX earmarked for Dune; paper's "《復聯5》系列第一次不在IMAX放映" consistent with reporting).
- 劉德華 About Life: Dec 18, 2026–Jan 10, 2027, Hong Kong Coliseum, 20 shows in blocks 18–21, 23–26, 28–31 Dec, 2–5, 7–10 Jan — paper's date list is exact.
- MIRROR "12 AS 1" LIVE 2026: Dec 11–26, AsiaWorld-Expo, 14 shows ✓. 張杰 Dec 20 Kai Tak ✓. 陳奕迅 26 shows from Dec 12, HKAPA Lyric Theatre ✓.
- 台中耶誕嘉年華 Dec 14–Jan 3, theme 「夢幻童話」, 白兔先生, 17 m 主燈 「童話奇想曲」, 17:30–22:00, 舊台中火車站/綠川/柳川; 柳川水舞平日每半小時 ✓. 德國耶誕市集桃園場 Dec 18–20, 桃園藝文廣場 (中正路1188號) ✓.
- Taipei Marathon: Sun Dec 20, 2026, 06:30 start, City Hall Plaza → Taipei Stadium (half: Nanjing East Rd), caps 9,000 full / 19,000 half (~28,000), Gold Label; breakfast run Dec 19, ~12,000; pack collection Dec 17–19, Flower Expo ✓.
- WTT Finals Hong Kong 2026: Dec 9–13, Kai Tak Arena, season-ending; final day Dec 13 (singles semis + finals) ✓.
- LINE: FB-only + no phone number accounts must bind a phone number by Dec 31, 2026 23:59 Taiwan time or be deleted (stickers, tokens, purchases, chat history unrecoverable); one number per account; bind only in the LINE app ✓.
- 健康幣: from Dec 1, 2026 (MOHW official), 1,000 coins to redeem, >15,000 outlets; as of Nov 27: ~960,000 participants, ~299,000 reached threshold ✓ (paper: 約96萬人, 約29.9萬人).
- 50嵐: 北區 Dec 30 price rise, most items +5 ✓ (ctee/ETtoday, Dec 4); 純茶中杯35元、珍珠紅茶中杯40元、波霸奶茶中杯50元 ✓ (practice example 40→45 consistent). 得正9月 ✓ ("今年9月起也調整價格"); 茶湯會11月、春水堂11月 ✓ (11月1日起, >8成品項, 平均約12%).
- HBL 115學年度: 男子組12強複賽 Dec 14–20, 女子組預賽第二階段 Dec 19–27, both at 新竹縣立體育館 ✓ (paper's dates exact).
- Spotify Wrapped 2026: Dec 2 ✓ (Audio Twin, Sound Status new features); YouTube Recap Dec 1 (personal) / Taiwan charts Dec 2 ✓. 周杰倫 8th consecutive Taiwan top artist ✓; MrBeast Taiwan top creator ✓ (paper: "12月2日、3日" for the public wave — consistent with Dec 2 launch / Dec 3 peak coverage).
- Hi-Life: Dec 9 on sale ✓; 249元福袋, 限量10萬袋 ✓; 1張台積電 (2名, ~231萬元 — 2315×1000) ✓; 10股 300名 ✓; 序號登錄 to Feb 17, 2027 23:59 ✓ (WalkerLand). Draw Feb 19, 2027 stated in the paper; not independently re-found in this round's search snippets — carried from core, consistent with the login deadline.
- Bocchi: Nov 13–Dec 13, 2026, SOGO Kai Tak, The Twins ✓. Frieren Nov 24–Jan 3, 旺角創興廣場 ✓; DoReMi Dec 4–Jan 3, same venue ✓; 工展會 Dec 12–Jan 4, 900+ stalls, $10 ✓; 大館 12 m tree Dec 1–Jan 3 ✓ (all confirmed via the ULifeStyle Dec-exhibitions table).
- Leslie 風華70: HKDI official — extended to Jan 4, 2027 ✓. (Note: a different Leslie exhibit at the Hong Kong Heritage Museum runs to May 10, 2027; the paper does not mention it, no conflict.)
- Next-week preview (P7): 冬至 Dec 21 ✓ (2026-12-21 is the solstice); 平安夜 12月24日 "8年最大滿月" confirmed — Taipei Astronomical Museum: largest full moon since 2018, full at 09:28, 356,738 km, 34.09′ ✓.
- Blueberry Threads post (>60,000 likes, ETtoday #1) was NOT freshly re-verified by web search in this round; it is a core-carried trend claim that passed rounds 1–3. Do not claim fresh verification for it.

## Full end-to-end read (all 8 pages, print PDF text)

- P1–P8 read in full from `print-p*.txt`. All 150 keys re-verified against stems by reading (spot-checked arithmetic: 32−17=15 ✓; 40+5=45 ✓; 249+249=498 ✓; 10×5=50 ✓; 500−400=100 ✓; 9,000+19,000≈28,000 ✓; Dec 15→16 = 1 day ✓; Dec 14→15 = 1 day ✓; Dec 14→20 = 6 days ✓; Dec 16→20 = 4 days ✓; 劉德華 4+4+4+4+4 = 20 shows ✓; timeline dots P4 Dec 16/17/19/20, P6 Dec 14/15/16/18/20 ✓; Q59 Dec 19 = 3 activities ✓).
- P7 quotes: all 8 verbatim from this issue's articles (checks.py confirms 2× each) ✓. Error clinic corrections correct ✓. Readers' corner is the editor's example + disclosure, carried over, promise deferred to VOL.9 ✓.
- Key 71 (`周杰倫`) ambiguity (周杰倫 vs MrBeast) noted in core round 3, carried as not a defect — do not re-raise.
- Model answer (ex. 150): counted 140 characters exactly ✓.
- No Simplified-only characters: SIMP_ONLY_HITS [] ✓. No spelling/grammar/date/weekday/arithmetic defects found in the full read.

## Open item (not a blocker for this proofread)

- P2 weather-box TO-FILL (CWA 1-week forecast not out until ~Dec 13; daily temperatures 14–20 Dec to be filled by the core's fill round). Appears once in SVG/text (P2).

## Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
