# Self-proofread — W51 zh-tw-de, build 9 (round 4, builder's own full read)

- Edition: zh-tw-de, VOL.8, issue week Mon 2026-12-14 – Sun 2026-12-20
- Build under review: build 9 (Hi-Life 10-share mechanism split, fix agent fix-zh-tw-de-10share-dec08)
- Proofreader: the fix agent (self-proofread; an independent round is still required per SOP §8 rule 4)
- Date: 2026-12-08. Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-de-10share-dec08/`
- Source: core-zh-tw FINAL build 10 (independent round-8 proofread FINAL, 0 issues)

## 1. SHA verification (measured with `sha256sum`, not copied)

| File | Bytes | SHA-256 (measured) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print) | 12,081,624 | `bd2a7ac05261e126c14f11b8b29d1737864c350602d2727a4ec943d17734266f` |
| `Lucerna-VOL8-zh-tw-de-web.pdf` (web, text layer) | 2,195,428 | `018989e25a317c0650dcf8308c18737e3973e5e0afb1a2ddd9b2662e578a6f67` |
| `2026-w51-zh-tw-de.text.md` | 55,670 | `e473f0d34883aabe9156fa6d2a4357869d9f586f9e11c82766194a8276e4eb19` |
| `ABSTRACT.txt` | 322 | `3fe2c26673ab2cd95643a6fbbd56870f38fcf552a18dc82207869d83390b627c` (unchanged) |
| `svg/p5-youth.svg` | — | `4f8c6fec0721a22b286282db58a705d966473758766967ad2dc6bb7955f0fccc` |

Build-8 SHAs verified before editing (print `c2702220…`, 12,079,958 B; web `b429ae9f…`; text `d1333648…`, 55,443 B; ABSTRACT `3fe2c266…`) — all matched the brief and KIT §5; no mismatch, work proceeded.

Both PDFs: 8 pages, 1462.5 × 2025 pt. `pdftotext -layout` byte-identical between print and web (109,986 bytes each).

## 2. Mechanical gates (all actually run this build; logs in scratch dir)

- **run.py**: TOTAL 150; by level A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1. Zero FLOW OVERFLOW / HEAD TOO WIDE. (`run-fix9.log`)
- **checks.py**: CHECKS PASS — 8 P7 quotes exactly 2× each; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`). (`checks-fix9.log`)
- **MCQ key balance** (recounted from the registry this build): 79 MCQs (單選 67 + 完形單選 12): **A 27 / B 25 / C 27** — matches the core build-9 KIT figure; the build-8 B→C moves at ex. 90 and ex. 128 are reflected (both keys C in the registry and in the P8 extract). (`keycount.py` output)
- **freeze.py baseline** (core build 10): 8/8 SVGs byte-identical, core untouched. (`freeze-baseline-fix9.log`)
- **freeze.py diff** build 8 → build 9: ONLY p5 changed (+28/−10 strings; the +28/−8 of the core split plus 2 extra removed German-gloss rewrap fragments); p1–p4, p6–p8 all +0/−0. Added fragments are exactly the split wording (現金獎, 登錄抽開獎, 開卡立即抽, 當場揭曉, the new German gloss lines); removed fragments are the conflated wording (及, 登錄序號可以, 開獎：, "oder 10 Aktien … gewinnen"). (`freeze-diff-fix9.json/log`)
- **p8.py extract**: 150/150 noted. **p8.py compare vs core**: CLEAN, `missing=[] extra_count=0 uncertain=[] keydiff=[]` — no key changed. (`p8-extract-fix9.json/log`, `p8-compare-fix9.json/log`)
- **occlusion_audit.py**: selftest OK, **0 flags**. (`occlusion-fix9.log`)
- **boxtitle_check.py**: 49 titles, 810 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**. (`boxtitle-fix9.log`)
- **spill_sweep.py**: 42 boxes, 162 candidates, **0 SPILL** (162 OBSERVE, same non-spill classes as build 8; the fiche box shows zero candidates; the +3 candidates vs build 8 are SIDE/ABOVE observes on the longer para/gloss rewrap, not spill). (`spill-fix9.log`)
- **pdf_edge_scan.py** (D2): 8 pages, **0 TOUCH, 0 NEAR**; min ink distance to any edge ≥ 54.0 pt. (`edge-fix9.log`, `edge/2026-w51-zh-tw-de.json`)
- **D2 eaten-space scan**: space-run sets byte-identical build 8 → build 9 (178 leading / 472 trailing runs in both; tspan-split artifacts and footer ideographic spaces). No new run introduced. (`d2-scan-build8.log`, `d2-scan-fix9.log`)
- **Font minima** (PyMuPDF, both PDFs): per-page [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt. Identical in print and web. (`p8-measure-fix9.log`, `p8-measure-web-fix9.log`)
- **Render** (lock 13:01:56–13:02:55Z, agent `fix-zh-tw-de-10share-dec08`, memory available 1,039 MB): `render.py` rc=0, `webpdf.py` rc=0, `export_zhtw_textmd.py` rc=0; lock released via trap (owner.txt matched my pid). Waited ~8 min through 3 holders on 5 s polling (fix-zh-tw-ru → cascade-zh-tw-pt → fix-zh-tw-es). No other holder's lock was ever touched. (`render-fix9.log`, `render-wait5.sh`)
- **`.text.md` vs print PDF text layer**: blank-normalized multiset — pdf-only = `Lucerna` masthead wordmark only (exporter strips it); md-only CJK/digit = heading digits only; **zero CJK differences**. Diff vs build-8 `.text.md` is exactly the para/gloss rewrap fragments. (`textmd-fix9.log`)

## 3. P8 last baseline — measured fresh from PDF span origins (never the flow cursor)

PyMuPDF on the print PDF (`p8-measure.py`, same script as the core build-10 fix):

- Last body span: origin y **1906.62 pt** = **2542.2 SVG units**, text `39. 17 — Hauptlaterne „`, bbox bottom 1909.2 pt
- Footer baseline: **1968.0 pt** = 2624.0 SVG units
- Clearance: **61.4 pt baseline-to-baseline**; **58.8 pt from last body bottom (1909.2 pt) to footer baseline**
- Last body bottom: **2545.6 SVG units < 2560** — no intrusion
- Identical in the web PDF. Identical to the true build-8 baseline (1906.62 pt).
- Note: the task brief's "43.78 pt clearance" matches neither the baseline-to-baseline (61.4 pt) nor the bottom-to-footer (58.8 pt) computation from the same span origins; the brief's figure is not reproduced by this measurement. The numbers above are my own fresh measurement from the build-9 print PDF.

## 4. Full text proofread (SOP §8 rules 1–3)

Read the entire print text (109,986 bytes, all 8 pages) and checked all 150 P8 keys against their stems:

- **The split (P5, the fix):** para :32 reads verbatim «登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。» — byte-identical to core build 10. German gloss :34 reads the split in German («Mit der Seriennummer: 1 TSMC-Aktie (2 Gewinner) und NT$10.000 in bar (20 Gewinner); Ziehung am 19. Feb. 2027. Beim Öffnen der Karte: sofort 10 TSMC-Aktien (300 Gewinner).»). Fiche carries all six lines incl. 「現金獎：1萬元，20名」 / 「二獎：台積電10股，300名，開卡立即抽」 / 「登錄抽開獎：2027年2月19日」; box enlarged 470 → 570 (same as core), bottom padding clean. German fiche sub-line («Ziehung am 19. Feb. 2027») is unchanged, as in the core — it attaches to the 1-share top prize only.
- **Whole-edition grep (flattened SVG text):** 「及10股」 0×; 「登錄序號可以抽」 0×; 「oder 10 Aktien」 0×; 「開獎：2027年2月19日」 only as the substring of 「登錄抽開獎：2027年2月19日」. 「現金獎」 1×, 「登錄抽開獎」 1×, 「開卡立即抽」 2× (para + fiche), 「當場揭曉」 1×.
- **German notes swept for the same facts (P5 cascade lesson):** the only other German notes touching the Hi-Life facts are P7 ex. 106 («Ein Hi-Life-Glücksbeutel kostet NT$249.» — price, correct), P7 quote («Der Hauptpreis des Glücksbeutels ist eine Aktie.» — 頭獎 is 1張, correct), P8 ex. 114/123/137 (249元 / 100,000袋, correct), and P5 ex. 70/76 (頭獎 1張; 2月19日 registration draw — both correct and untouched). No stale 10-share wording remains in any German note.
- **Earlier core fixes intact (whole-edition grep):** 「冬至12月22日」 1× / 「冬至12月21日」 0×; 「12月1日開賣」 1× in the Chinese para (the German gloss says «seit 1. Dez.», so 1× is the correct count for this edition) / 「12月9日開賣」 0×; 「四分之一」 5× / 「三分之一」 only the 2 distractor options; 「12月24日」 1× (平安夜滿月, untouched on purpose).
- **Exercise impact:** NO key changed (p8 compare keydiff=[]). Ex. 70 distractor 「A. 10股台積電」 stays valid — 10股 is a real prize (instant draw), just not the 頭獎. Ex. 70 distractor 「B. 10萬元」 stays valid — the cash prize is 1萬元, not 10萬元. Ex. 76 key 2月19日 is the registration-draw date, correct and untouched. Para :33 (registration Dec 9–Feb 17, 2027; draw Feb 19) unchanged and correct.
- **Fresh fact check (checked live this round, not taken from the brief):** applealmond.com/posts/334947 (crawled 2026-12-08 12:45 UTC) confirms verbatim — 第一重 登錄序號抽: 頭獎 台積電股票1張 ×2名 + 神秘大獎 現金10,000元 ×20名, 「這兩項大獎都必須在指定期限內完成抽獎序號登錄，並等到 2027 年 2 月 19 日統一抽出」; 第二重 開卡立即抽: 台積電股票10股 ×300名, 「與登錄序號抽出的整張台積電股票是不同獎項」; registration Dec 9 00:00 – Feb 17 23:59; draw Feb 19, 2027 15:00. The edition's split wording, fiche lines, and 「登錄抽開獎」 label all match the source.

## 5. Cards — all 8 viewed by me

- **P1:** masthead, headline, meteor file, This-week box, word of the week, quick quiz — clean, footer clean.
- **P2:** warm-winter / LINE / 健康幣 / 50嵐 articles, weather box reads （待補） with the TO-FILL note (known open item, same as core) — clean, footer clean.
- **P3:** Monet caption reads 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」; German Christmas Market article present; no overflow.
- **P4:** timeline dots on 12/16, 12/17, 12/19, 12/20, none on 12/18 — matches the chart-dot gate; clean.
- **P5:** split wording renders correctly in para and gloss; fiche box (taller, 570) contains 開賣 / 限量 / 頭獎 / 現金獎：1萬元，20名 / 二獎：台積電10股，300名，開卡立即抽 (wraps to 2 lines, inside the box) / 登錄抽開獎：2027年2月19日 / German line — all inside the box with clean bottom padding, no overflow; ex. 70 stem + options intact; ex. 76 fill-in intact.
- **P6:** spoonbill 四分之一 in article, gloss, fiche, ex. 90/97; timeline dots 12/14, 12/15, 12/16, 12/18, 12/20, none on 12/17 or 12/19 — clean.
- **P7:** 8 quotes of the week verbatim; error clinic; readers' corner editor's example + deferral disclosure; VOL.9 preview reads 「冬至12月22日、平安夜8年最大滿月12月24日」 — clean.
- **P8:** all 150 keys printed with notes; keys 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 128. C all correct in the render; last line clear of the footer (measured §3).

## 6. Observations (NOT defects, do not block)

1. **P2 weather box TO-FILL (known open item):** Dec 14–20 daily temperatures are marked （待補）, to be filled after the CWA weekly forecast. Noted as an observation only, per the brief.
2. **「約231萬元」 for 1張台積電股票:** hedged with 約 and the source itself states 「實際股票價值將隨市場股價變動」; a share price moves daily and no printed figure can stay exact until the Feb 19 draw. Not a defect; no change proposed (same adjudication as the core round-8 proofread).
3. **Instant-draw prizes beyond the 10 shares** (iPhone 18 Pro, 北海道機票, 黃金, 商品卡) are not listed in the fiche — the fix brief specified a minimal split and the edition never claimed them. Not a defect.

## 7. Issues

None. 0 issues found in this full self-proofread.

**Verdict: SELF-PROOFREAD PASS — 0 issues. (Independent round still required per SOP §8 rule 4.)**
