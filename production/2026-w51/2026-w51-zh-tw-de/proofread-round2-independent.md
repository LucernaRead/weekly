# Proofread round 2 — INDEPENDENT — 2026-w51-zh-tw-de (Traditional Chinese × German, VOL.8)

- Date: 2026-12-07 ~20:00–21:00 UTC. Proofreader: fresh independent subagent (did NOT build this edition, did NOT do the cascade, did NOT do round 1).
- Method: read `FIX-LOG.md`, `WEEKLY-KIT.md`, core-zh-tw build-7 FINAL status, and SOP §8; re-verified the two cascade fixes against **fresh web sources of my own** (not the cascade agent's citations); re-ran **every** gate myself from `tools/venv/bin/python` into my own scratch dir; read all 5 content modules end-to-end fresh; viewed all 8 rendered cards at full size; re-derived all 150 keys by comparing the registry against the printed P8 keys.
- Scratch logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-de-r2-dec07/` (`run-r2.log`, `checks-r2.log`, `freeze-baseline-r2.log`, `freeze-diff-r2.log`, `freeze-diff-r2.json`, `p8-extract-r2.log`, `p8-compare-r2.log`, `p8-extract-r2.json`, `p8-compare-r2.json`, `p8-core-r2.json`, `occlusion-r2.log`, `boxtitle-r2.log`, `spill-r2.log`, `reg-keys-r2.json`, `grep-checks.log`, `svg-sha-before.txt`, `monet-sig-4x.png`, `p8-bottom-r2.png`).
- No commit, no push, no edition file modified. `run.py` ran ONLY in the scratch copy; edition SVGs re-hashed after all work: byte-identical to KIT §5 build-7 values (`git status` shows the edition dir untracked, as before — insert is the coordinator's step).

## §0a Cascade fix (a) — P5 three dates, verified against fresh sources

All three fixes confirmed correct from sources I fetched myself this round:

1. **Bocchi 展 11月13日起** — Klook official listing: "Dates: November 13, 2026 to December 13, 2026", "Location: SOGO Kai Tak Store The Twins – 9/F" (klook.com/en-HK/activity/243263-bocchi-the-rock-animation-exhibition-hong-kong/); corroborated by The Beat Asia ("from Nov. 13 to Dec. 13, 2026"). Edition now reads 11月13日起 in the para (`content56.py:28`), the gloss ("die Bocchi-the-Rock!-Ausstellung ab 13. Nov. in Kai Tak", L30) and the 動漫展小檔 ("孤獨搖滾：11月13日起，啟德雙子匯", L114) — all three visible on the rendered P5 card.
2. **張國榮「風華70・設計共鳴」展到 2027年1月4日** — HKDI official news (hkdi.edu.hk, 30.10.2026): "‘Leslie・Grace at 70 Exhibition’ Extended Until 4 January 2027", "12 September 2026 to 4 January 2027". (The HKDI show is the "Design Resonance" one — "Elegance 70: Design Resonance" per the HKDI/ztylez record — i.e. exactly the 風華70・設計共鳴展 named in the edition; the other Leslie show, at the Heritage Museum, runs to 10 May 2027 and is a different exhibition.) Edition para now reads 展到2027年1月4日 (`content56.py:29`).
3. **萊爾富福袋 12月9日開賣** — WalkerLand / 工商時報 / marketersgo, all from Hi-Life's own release: "於2026年12月9日起在全台門市開賣", "活動期間：2026年12月9日至2027年2月14日", "序號最後登錄時間：2027年2月17日23:59止", 249元/限量10萬袋/3C福袋799元限量3,500個 — all consistent with the edition. Edition now reads 12月9日開賣 in the para (L32), gloss ("sind seit 9. Dez. im Verkauf", L34) and 福袋小檔 ("開賣：12月9日，一袋249元", L123). The 2月19日開獎 date: the secondary sources I checked state the registration deadline (2月17日) but do not restate the draw date; nothing contradicts 2月19日, and it is consistent with a draw two days after registration closes. Per the brief it stands as correct; not flagged.
4. **Protected dates intact, none misreported:** DoReMi 展 12月4日起 (para L28, gloss "ab 4. Dez. am selben Ort", 小檔 L113); 工展會 12月12日 (L29, gloss "vom 12. Dez. bis 4. Jan. 2027"); 大館聖誕樹 12月1日到2027年1月3日 (L29); 2月19日開獎 (L32, gloss "Ziehung am 19. Feb. 2027", 小檔, ex. 76 key). The only remaining "ab 4. Dez." occurrences in the edition are the DoReMi ones; the only remaining "seit 1. Dez." occurrences are the P2 Health Coins item (`content12.py:128,176`) — a different item, correct there.
5. **Old-date residual grep (whole edition, all .py/.svg/.md, FIX-LOG history excluded):** "12月4日起在啟德" 0; "ab 4. Dez. in Kai Tak" 0; "展到12月13日" 0; "開賣：12月1日" / "福袋12月1日" 0; "seit 1. Dez." in the lucky-bag context 0. New strings present in source + SVG + print PDF text: "11月13日起" (5 hits), "ab 13. Nov." (4), "2027年1月4日" (6), "12月9日開賣" (3), "seit 9. Dez." (4), "開賣：12月9日" (2).
6. **No key depends on the fixes:** P5 keys are 71 周杰倫 / 72 窮 / 73 芙莉蓮 / 74 900 / 75 249 / 76 2月19日 (re-verified from the registry dump `reg-keys-r2.json`); no key or stem uses 11月13日, 12月4日 (Bocchi), 12月13日, 2027年1月4日 (Leslie), 12月1日 / 12月9日 (lucky bag).

## §0b Cascade fix (b) — P3 Monet caption, verified from the image itself

1. **Signature checked at 4× on the actual asset:** `assets/monet.jpg` (1000×961) bottom-right corner enlarged 4× (`monet-sig-4x.png` in scratch) — the signature reads clearly **"Claude Monet 1906"** in reddish-brown script at lower right, matching the AIC catalogue record ("signed and dated Claude Monet 1906 at the lower right").
2. **Museum facts checked fresh:** AIC official page (artic.edu/artworks/16568): *Water Lilies*, 1906, 89.9 × 94.1 cm, Reference Number 1933.1157, Mr. and Mrs. Martin A. Ryerson Collection. Toledo eMuseum (emuseum.toledomuseum.org/objects/54776): *Water Lilies*, about 1922, 200.7 × 213.4 cm, object 1981.54, currently "On Loan". Fubon show: "A Century of Modern Art – Monet to Matisse: Treasures from the Toledo Museum of Art II", Dec 12, 2026 – Apr 13, 2027, 57 works / 53 artists, Monet's *Water Lilies* c. 1922, 200.7 × 213.4 cm — i.e. the Fubon exhibit is the Toledo canvas, **not** the AIC 1906 canvas pictured. The new caption is therefore exactly right.
3. **New caption in place** (`content34.py:96-97`, visible on the rendered P3 card): 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」 / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)".
4. **Old sentence residual:** 「真跡正在富邦美術館展出」 — 0 hits in the whole edition (FIX-LOG history excluded; also 0 in the print PDF text).
5. **Ex. 66 note retained and still true** (`content34.py:66`): key 「睡蓮」, note "Monets 《睡蓮》 ist im Fubon Art Museum zu sehen." — true, because the Toledo *Water Lilies* IS exhibited at Fubon. Untouched, correct.

## §1 Build reproduction

- `run.py` (scratch copy only): rc=0, **TOTAL 150** — A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; **zero FLOW OVERFLOW / HEAD TOO WIDE** (grep 0).
- Scratch SVGs hash-identical to the shipped edition SVGs, which hash-identical to KIT §5 build-7 values (all 8, verified before and after the run).
- `checks.py`: **CHECKS PASS** — 8 phrases exactly 2×; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- Structure cross-check vs core: gloss() call counts identical per file (5/7/6/0/0); exercise call counts identical (15/30/33/12/37). The 德國耶誕市集 paragraph has no gloss in the core either — the edition matches the core, not a missing translation.
- W50 zh-tw-de used as reference: same format (8 pages, 1462.5×2025 pt, 4 columns, newsprint #fbfaf6), same registry totals (150; 44/74/32; same by-page split).

## §2 Freeze

- `freeze.py baseline` (core): **8/8 SVGs byte-identical**, core integrity confirmed (shipped core SVGs unchanged by the run).
- `freeze.py diff` vs core: added CJK = 20 multiset-counted (德/語 badge + footer; 《/》 ×2 on P6/P8 from reflow). **Set-level check, re-derived myself: edition CJK charset − core CJK charset = ∅** — zero truly new CJK characters. Removed 22 CJK chars are the replaced Chinese explanation layer, expected. Added Latin strings 547 = the German explanation layer, expected for a fan-out. Adjudication stands.

## §3 P8 keys — all 150 re-derived

- `p8.py extract --total 150`: **150/150** (noted_set = 1..150 exactly).
- `p8.py compare` vs core: **CLEAN** — missing=[] extra=0 keydiff=[].
- Registry vs printed keys, compared item-by-item from my own registry dump (`reg-keys-r2.json` vs `p8-extract-r2.json`): **150/150 match**. The single apparent difference, #150, is the writing item: REG key "(開放題，範文如下)" vs printed "✓" — the same convention as the core (core key 150 is also "✓"; core keys == edition keys entirely), and the model text is printed above the keys (140 Zeichen, in the 120–180 range required by the task).
- Keys verified against their stems/articles by hand during the full read (§8): all correct, including the arithmetic items (249+249=498; 10×5=50; 9,000+19,000≈28,000; 500−400=100; 16→20 = 4 days; 14→20 = 6 days; 15→16 = 1 day; 劉德華 4+4+4+4+4 = 20場).

## §4 Geometry gates

- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean controls silent), **0 flags**.
- `boxtitle_check.py`: 49 titles, 803 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `spill_sweep.py`: 42 boxes, 159 candidates, **0 SPILL**, 159 OBSERVE — same counts as the verified build 6; the OBSERVE entries are near-edge candidates inside their boxes (largest −59.8 px, none crossing a boundary), and the visual check (§7) confirms no actual overflow on any page.

## §5 PDFs and text export

- Print PDF `Lucerna-VOL8-zh-tw-de.pdf`: 12,079,963 B, SHA-256 `28b525822a0c7c54f61a70743b8e8117c6e5cd2e1a0eaf3e03fda437e7faf7fe` — matches KIT §3. Web PDF: 2,192,020 B, SHA-256 `272d86573900edca96eba373dd39042bd5f12dd5dd444f2949c3830240802b30` — matches KIT §3. `.text.md`: 55,443 B, SHA-256 `2411f13f2e9edaff6deed81b13e46c9134658b3af489bb6b74e7f75f1bb2bf84` — matches KIT §3. Both PDFs 8 pages, 1462.5 × 2025 pt.
- `pdftotext -layout` print vs web: **byte-identical** (109,568 bytes each, `cmp` clean).
- `.text.md` vs print PDF text layer (CJK + digit multiset): pdf-only = 0; md-only = 9 digits = the markdown page-heading digits only (KIT's "zero CJK/digit differences apart from heading digits"). New strings present in print text; old strings 0.
- ABSTRACT.txt: single line, German, real topics of the issue (Geminiden maximum, two-film duel, Taipei Marathon, warm winter, LINE deadline), 150 exercises A2–B2. OK.

## §6 P8 baseline (rendered card, NOT the flow cursor)

Measured on the shipped `cards/p8-test.png` (1950×2700): last ink row of the keys flow = **px 2544 of 2700, inside the 2560 line (16 px margin)** — identical to the cascade measurement, re-derived independently. Footer band below is intact (footer rule + "Seite 8 von 8" present; the bottom crop `p8-bottom-r2.png` shows keys 27–150 complete with the footer clear below).

## §7 Visual check — all 8 cards at full size

Viewed `cards/p1-front.png` … `cards/p8-test.png` each in full: **no overflow, overlap, cut-off text, occlusion, or footer intrusion on any page.**

- P1: masthead, headline, sidebar boxes, quiz strip all clean; footer "Seite 1 von 8".
- P2: rain photo + caption, Fakten box, "你呢？" box, weather box with **TO-FILL retained as-is** (see §9); no overflow.
- P3: Monet image + **new caption in place** under it; all four sidebar boxes fit; no overflow.
- P4: timeline chart with 4 dots (16/17/19/20) and labels correct; basketball photo + caption; schedule box complete.
- P5: **all three date fixes visible in place** — para + gloss + 動漫展小檔 (Bocchi 11月13日) + 福袋小檔 (開賣 12月9日); protected DoReMi 12月4日 / 工展會 12月12日 / 大館 12月1日 / 2月19日開獎 all present and correct; round-1 fixes also in place (練習例子 Übungsbeispiel; Makrelenhecht (秋刀魚)).
- P6: timeline with 5 dots (14/15/16/18/20); numbers box and "三問" box fit.
- P7: three language columns, Fehlerklinik, Satzmuster, Leserecke (example letter + deferral disclosure), 8 quotes with correct page refs (S. 1/3/4/2/3/3/5/6), next-week teaser; footer "Seite 7 von 8".
- P8: test sections A–F, writing strip with model text, keys 1–150 complete in four columns, footer clear.

## §8 Full text read (all 5 content modules, fresh)

Read `content12/34/56/7/8.py` end-to-end. Findings: none. Spot notes from the read:

- **Weekdays verified with `date -d` (Asia/Taipei):** 12月14日 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; 12月30日 Wed, 12月31日 Thu; 12月12日 Sat — every weekday cited in the edition matches.
- **Cross-page consistency:** all dates/numbers cited in exercises, fiches, timelines and the P6 numbers box agree with their articles (Geminiden 14th 22:00 / 150 per hour / moonset 21:33; Dune 15th / Avengers 16th / North America 18th; marathon 20th 06:30 / 9,000 + 19,000; 劉德華 20 shows; MIRROR 14; 張杰 20th; 台中 carnival 14th–Jan 3; HBL 14th–20th / 19th–27th; WTT 9th–13th, final 13th; Health Coins 1,000 / 1.5萬處 / 29.9萬人; 50嵐 +5元 from Dec 30).
- **German layer:** glosses, notes, box second lines and P8 key notes are correct German, consistent with the Chinese text they explain (incl. the two fixed glosses, §0a). No English leftovers in the German layer (round-1 F1/F2 confirmed fixed on the card).
- **Section D reading passage (P8)** is internally consistent with P1/P4 (圓山河濱公園, 12月14日 Mon evening, 12月20日 Sun morning, 6:30, 9,000/19,000).
- **Next-week teaser (P7):** "冬至12月21日" (Dec 21 solstice ✓); "平安夜8年最大滿月12月24日" — checked fresh: Dec 24, 2026 full moon is the largest supermoon since January 2018 (Universe Magazine: "the largest in almost nine years, since January 2018"; Royal Observatory Greenwich: "the biggest full supermoon of 2026"; full moon Dec 24, 01:28 UTC) — "8年最大" is a fair rounding, correct.
- **P7 deferral disclosure** (VOL.7 promise → VOL.9, no real reader letter received) is consistent with the header comment in `content12.py` and the W50 promise list.
- One editorial phrasing noted but **not** a defect: P3 calls 《復聯5》 "《復仇者聯盟》系列重啟後的第一部" — loose but not factually false as a characterisation, and it comes from the FINAL core; no change.

## §9 Open item (carried over, not a defect)

- **P2 weather box TO-FILL ×1** — retained exactly as in the core (Dec 14–20 daily temperatures, pending the CWA weekly forecast). Same known open item as the core build; 1 occurrence in the SVGs, unchanged.

## Findings

None. 0 issues found in this round.

**Verdict: FINAL — 0 issues.**
