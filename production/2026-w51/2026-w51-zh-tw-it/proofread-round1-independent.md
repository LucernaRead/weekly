# Independent proofread round 1 — 2026-w51-zh-tw-it (2026-12-07)

Independent proofreader. I did not build this edition. Every check below was
run by me, from the rendered product and fresh sources, not from the builder's
notes. I read the builder's self-proofread (`proofread-round1.md`) first, then
verified each claim independently.

## SHAs verified (by me, before and after all gate runs)

- Print `Lucerna-VOL8-zh-tw-it.pdf`: 12,093,344 bytes, 8 pages,
  SHA-256 `7010978524da327634f7d436dcac9ed5a60193058cafb095ea9e8a03e5d9c29d` —
  matches the task exactly.
- Web `Lucerna-VOL8-zh-tw-it-web.pdf`: 2,199,415 bytes, 8 pages,
  SHA-256 `3dfa4be18fb4ff079903c0f34a9ac2418d610342a95a8ef91964b5e3499d466a` —
  matches the task exactly.
- Core (FINAL round 3, `Verdict: FINAL — 0 issues`): print
  `3af8b7bd90d57f927babdb5073c878782e3280d2bd8de578d91b94e08f42ca84`
  (12,309,881 B), web `8f38234f08621c0e9e1141aa05fb554be0639f2be3787a10820d042ea1544507`
  (2,414,336 B) — both match the KIT.
- Font minima (PyMuPDF, both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75] — P8 minimum 9.75 meets the 9.75 requirement.
- Shipped SVGs: sha256 snapshotted before any gate run, re-hashed after —
  all 8 unchanged by my verification (no edition source was edited).

## Gates re-run by me (all green)

| Gate | My result |
|---|---|
| `freeze.py baseline` (edition build dir) | 8/8 SVGs byte-identical |
| `freeze.py diff` vs core | TOTAL added CJK 32; net-added set {義 +3, 利 +9, 語 +9, 勇 +1, 士 +1} — see § Target identity |
| `p8.py extract` | 150/150 noted |
| `p8.py compare` vs core p8 | CLEAN, missing=[], extra_count=0, keydiff=[] |
| `occlusion_audit.py` (edition + core) | selftest OK; edition 0 flags, rc=0; core 0 flags |
| `boxtitle_check.py` | 49 titles, 817 body lines, 0 DEFECT, 0 OBSERVE |
| `spill_sweep.py` | 0 SPILL, 158 OBSERVE (adjudicated non-spill; see below) |
| `run.py` (in a scratch copy, not the edition dir) | TOTAL 150, rc=0, 0 warnings; flow ends match the KIT exactly (P3-main 2357, P7-b1 1517, P8-keys 2344, MODEL 140); A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/12/38 |
| `checks.py` (same copy) | CHECKS PASS, rc=0; chart dots exact P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]` |
| Rebuilt SVGs from the copy vs shipped | byte-identical, all 8 |

Spill OBSERVE adjudication: I read the full 158-line list. Every entry is an
adjacent-box text line (ABOVE/BELOW ±37–58 px, or SIDE) — the same pattern as
the core's 152 OBSERVE. I spot-checked the two boxes the builder fixed:
the P2 weather-box entries are the 你呢？ box's Italian para directly above
it; the P5 lucky-bag-box entries are the 你呢？ box's Italian para above it.
Visually confirmed on the cards (§ Cards): both boxes hold their text with
clearance. No real spill.

## Target identity — target content byte-identical to the FINAL core

1. **Re-application test (my own run).** I copied the 7 core sources to my
   scratch dir, applied the builder's 228-key `translations.py` myself, and
   diffed against the edition sources. The ONLY differences are:
   - `OUT = ...` path lines (core path vs edition path) — expected;
   - `render.py`: 1 line, the web-PDF filename in a print string — expected;
   - `content56.py`: P5 lucky-bag box height 470 → 496 px — the documented
     fit fix, layout only;
   - `content12.py` line 201: the P2 你呢？ box grey para, shortened
     ("…collegato il telefono a LINE? Scrivicelo!" — "al tuo account"
     dropped) — the documented build-3 fit fix, explanation layer only;
   - `content34.py`: 4 P3 glosses shortened (the documented build-1 fit
     fixes) — explanation layer only; all counts/dates preserved
     (Dune Dec 15 / Avengers Dec 16 / 2 days before USA / IMAX to Dune /
     INFINITY VISION first non-IMAX; Monet Dec 12–Apr 13 2027, 57 works,
     53 artists, 400/500; concerts 劉德華 20 / MIRROR 14 / 張杰 Dec 20 Kai
     Tak / 陳奕迅 26; Taichung carnival Dec 14–Jan 3, 17:30–22:00, 17 m tree).
   No article, headline, stem, option, caption, quote, model text, or key
   differs. The builder's KIT claim of "byte-identical" re-application is
   slightly overstated as worded (the 5 manually shortened explanation
   strings and the P5 box height are not in the translation table), but the
   material claim — no target content changed — is verified true.
2. **CJK multiset, rendered PDFs** (my own count on `pdftotext -layout`
   output): edition adds exactly {義 +3, 利 +9, 語 +9, 勇 +1, 士 +1} vs the
   core; everything removed is the Chinese explanation layer.
3. **CJK multiset, SVGs** (my own count): same net-added set {義 +3,
   利 +9, 語 +9, 勇 +1, 士 +1}. Badge 「義大利語講解」 occurs 9× in the
   edition SVGs (masthead + 8 footers) — accounts for 利/語 +9; 勇/士 +1 is
   the P4 note repeating 勇士 (core p4 14× → edition 15×; character already
   in the core). No new CJK character introduced. Freeze-diff adjudication
   holds.
4. **P8**: extract 150/150; compare CLEAN; keydiff=[]. Ex. 71 key unchanged
   (周杰倫 — seen on the P8 card: "71. 周杰倫 – 周杰倫 in testa alle
   classifiche locali."). MODEL text 140 chars, identical in edition and
   core (counted from `content8.py` in both dirs).

## Explanation layer fully Italian

- Italian furniture present: masthead badge 「義大利語講解」 ×9; band heads
  (Vita, Cultura, Sport, Giovani, Lettura approfondita, Lingua, Test e
  risposte); box titles (Meteore, Fatti della settimana, La parola,
  Completare, Calcola, Riquadro dei fatti, E tu?, Meteo, Scheda film,
  Monet, Concerti, Maratona, Calendario, Wrapped, Anime, Buste fortunate,
  I numeri in breve, Tre domande, Clinica degli errori, La struttura,
  Angolo dei lettori, Frasi della settimana, Prossimo numero); keys header
  "Risposte — in ordine di pagina, con una breve nota in italiano per ogni
  esercizio"; footers "Pagina N di 8" ×8.
- Latin-word scan of all SVG text nodes: every suspect cleared —
  "Note" ×18 is the bare gloss label, exactly the W50 zh-tw-it precedent
  (W50 has it ×15); "Quiz veloce"/"Quiz di lettura" (Italian loanword, same
  in W50); "Test e risposte" (Italian); "Kai Tak Sports Park" (proper name);
  photo credits ("Taking notes with a pencil — CC0 (Unsplash)",
  "Bain News Service — Public domain", "Claude Monet, Water Lilies (1906) —
  Public domain"). No leftover English furniture.
- No Chinese residue in explanations beyond the whitelisted kept terms
  (proper nouns/terms kept inline per the W50 pattern); the freeze-diff
  CJK accounting above is the proof.
- Spot-checked key notes for fact fidelity (all match the articles):
  1.B 22:00 · 2.C 150/ora · 6. 3200 Fetonte · 10. picco verso le 2:00 del 15 ·
  13.C 31 dicembre 23:59 · 16.C dal 30 dicembre · 23.B 32−17=15 · 24.A 40+5=45 ·
  29.A 15 dicembre · 41.B 1 giorno · 42.A 500−400=100 · 49.B 9.000/19.000,
  circa 28.000 · 60.B 4 giorni · 76. 19 febbraio 2027 · 77.B 249+249=498 ·
  78.C 10×5=50 · 86.A 6 giorni · 99. 18 dicembre · 100. 20 dicembre ·
  113.A non di giorno · 120.A 21:33 · 125.C 20 dicembre 6:30 · 150. ✓ modello.

## Facts re-checked against fresh sources (not the builder's notes)

- **Geminids**: IMO 2026 calendar / timeanddate / Sky at Night — peak
  Dec 14 ~14:00 UTC (= 22:00 Taipei), ZHR 150, active Dec 4–20, parent
  3200 Phaethon, 35 km/s. Moonset Taipei Dec 14 21:32 (weather.com) vs
  edition 21:33 — 1-minute rounding, consistent. Edition's "22:00" is
  Taipei local time. Confirmed.
- **Dune 3 / Avengers**: Wikipedia + Manager Today + official trailer —
  Dune 3 Taiwan Dec 15, Avengers: Doomsday Taiwan Dec 16, both US Dec 18
  (Avengers 2 days after its Taiwan opening; Dune 3 days before the US);
  Taiwan IMAX screens to Dune; Avengers first in the series with no IMAX,
  Disney pushing INFINITY VISION. Confirmed. (One CATCHPLAY page says Dune
  Dec 16; Wikipedia, Mobile01, and the official trailer all say Dec 15 —
  majority + primary sources agree with the edition.)
- **Taipei Marathon**: official regulations via Taipei City + Asia Run
  Calendar — Sun Dec 20 2026, marathon 06:30 from City Hall Plaza,
  9,000 full / 19,000 half, ~28,000 total, Gold Label, 5h30 limit.
  Confirmed. Dec 20 is a Sunday (`date -d`).
- **LINE**: LINE Taiwan official via Manager Today / BusinessNext — Facebook-
  only accounts without a phone number must bind by Dec 31 23:59 Taiwan
  time or be deleted. Confirmed.
- **HBL**: men's 12-team second round Dec 14–20 + women's second stage
  Dec 19–27, both at Hsinchu County Gymnasium — the edition's "Dec 14–27"
  combined window is accurate. Confirmed.
- **Taichung Christmas Carnival**: Dec 14–Jan 3 2027, theme 「夢幻童話」,
  old station / Lüchuan / Liuchuan, lights 17:30–22:00, 17 m 「童話奇想曲」
  main tree. Confirmed.
- **Monet**: Fubon Art Museum Dec 12 2026–Apr 13 2027, 57 works, 53 artists,
  presale 400 / full 500, Water Lilies c. 1922. Confirmed. (The P3 photo
  caption "Water Lilies (1906)" correctly identifies the pictured
  public-domain painting, not the exhibited c. 1922 work.)
- **Concerts**: 劉德華 20 shows Dec 18–Jan 10 at Hong Kong Coliseum;
  MIRROR 14 shows Dec 11–26 AsiaWorld-Arena; 陳奕迅 26 shows Dec 12–Feb 20
  Hong Kong Academy for Performing Arts; 張杰 Dec 20 Kai Tak. Confirmed.
- **Lucky bag**: 萊爾富 2027 羊年福袋 249元, 限量10萬袋, head prize TSMC
  1張 ×2名 + 10股 ×300名, registration Dec 9–Feb 17 2027, draw Feb 19 2027.
  Confirmed. (The edition's "12月1日開賣" for the 福袋 itself was not
  independently re-confirmed — the Dec 9 date in fresh sources is for the
  發財卡/3C福袋; the 福袋 was on sale by Dec 3 per an unboxing post, and no
  source contradicts Dec 1. It is core content, unchanged by the fan-out.)
- **健康幣**: MOHW Dec 1 launch, 1,000幣 threshold, 逾1.5萬處, 96萬人 joined,
  29.9萬人 at threshold, 26部立醫院. Confirmed.
- **50嵐**: north-region stores, from Dec 30, most items +5元 (pure tea
  35→40, pearl black tea 40→45, bubble milk tea 50→55). Confirmed.
- **German Christmas Market Taoyuan**: Dec 18–20, Taoyuan Arts Plaza
  (中正路1188號), 73 booths incl. 15 local vendors, 11:00–20:00
  (Sun to 19:00), free entry. Confirmed.
- **Teaser (P7 下期預告)**: 冬至 Dec 21; Dec 24 full moon = biggest
  supermoon since Jan 2018 ("8年最大滿月", Forbes/StarWalk). Confirmed.
- **Weekdays** (`date -d`, Asia/Taipei): Dec 14 Mon, Dec 15 Tue, Dec 16 Wed,
  Dec 18 Fri, Dec 20 Sun, Dec 27 Sun, Dec 31 Thu, Jan 3 Sun, Feb 19 Fri
  (2027), Apr 13 Tue (2027). All match the edition.

## TO-FILL ×1

P2 weather box: （待補） + Italian gloss "Temperature giornaliere 14–20
dicembre: TO-FILL dopo le previsioni settimanali del CWA." — present in
`svg/p2-life.svg` and in the text.md, boxed, unfilled. No Dec 14–20
temperature is stated anywhere in the edition (grep for TO-FILL/待補 finds
only this box). Visually confirmed on the P2 card.

## F-MAIL

P7 讀者園地 Angolo dei lettori: the editor's example letter stays in
Chinese (台北小讀者（編輯範例）, Dec 14 Geminids / Dec 20 marathon) with
the Italian disclosure carried over ("Avviso di rinvio: il VOL.7 aveva
promesso vere lettere dei lettori… perciò pubblichiamo ancora un esempio
della redazione. La tua lettera: nel prossimo numero. Esempio, non una
vera lettera. La promessa slitta al VOL.9."). No reader letter invented.
Visually confirmed on the P7 card.

## Red line / reader-facing rules

- Red line: no international politics anywhere in the text.md (grep for
  烏克蘭/俄羅斯/以色列/加薩/巴勒斯坦/戰爭/Ukraine/Russia/Israel/Gaza/
  Palestine/war: zero hits).
- No internal labels/codes/week numbers/"cover"/language codes in
  reader-facing text (grep for w51/W51/2026-w51/zh-tw-it/cover/SOP/
  proofread/TODO/FIXME: zero hits — the single earlier grep hit was the
  Italian word "sopra" containing "sop").
- text.md H1: "VOL.8 · Traditional Chinese text · Italian explanations" —
  free of masthead name. Masthead identity line is the standard
  "繁體中文版 / 台灣 香港 / Taiwan e Hong Kong" from the core.
- ABSTRACT.txt: Italian, one line, 342 bytes.

## Print vs web text

- `pdftotext -layout`: print and web byte-identical (111,484 bytes each).
- Plain `pdftotext`: 50,785 vs 50,787 bytes; sorted diff is exactly 2 extra
  blank lines in the web PDF — webpdf.py's standard behaviour, same pattern
  as the FINAL core (48,972 vs 48,974). Content identical.

## Cards — all 8 viewed

- **P1**: clean — masthead, lead, side boxes, quiz; no overflow/overlap;
  footer "Pagina 1 di 8".
- **P2**: clean — the 健康幣 article's final para ends "了。" at the bottom
  of column 1 (no orphan); column 2 starts cleanly with the Note box;
  你呢？ box holds its 2-line Italian para; weather box （待補） + TO-FILL
  gloss intact; 事實框, 填一填, 算一算 all clear of the footer.
- **P3**: clean — P3-main ends 2357 (core value); gloss blocks fit;
  "出。/週。" column-top continuation is the core's own pattern.
- **P4**: clean — timeline chart renders (dots 12/14, 12/15, 12/16, 12/18,
  12/20); exercises 47–64; no overlap; 你呢？ box para inside its box.
- **P5**: clean — lucky-bag box holds all 3 Italian lines with clearance,
  TSMC prize fact present; ex. 71 stem present; exercises 65–82 fit.
- **P6**: clean — timeline, exercises 83–100; "冷，…" column-top
  continuation is the core's pattern; 數字一覽 box complete.
- **P7**: clean — B1 expl "Parole di fine anno: 漲價, 福袋, 兌換, 刪帳號."
  on one line (build-6 fix verified visually); teaser strip + 下期預告
  clear; readers' corner box holds letter + disclosure; "流星。/標籤。/帳號。"
  short final lines are the core's pattern.
- **P8**: clean — all 150 keys present, writing model text present, keys
  end 2344, clear of the footer; ex. 71 key 周杰倫 unchanged.

## Observations (not issues — no fix required for FINAL)

1. **KIT wording inaccuracy** (`WEEKLY-KIT.md` § Gates): the freeze-diff
   adjudication says the 6 removed 義 were "(P2 ×2, P6 ×2, P8 ×2)". My
   per-page SVG counts show P2 and P6 keep their 3 義 each (they sit in
   exercise stems, e.g. 「冷氣團的定義」); all 6 gross removals are on P8,
   where the Chinese key-notes became Italian (core p8 義 8 → edition
   non-badge 2; the 9th 義 is the p8 footer badge). The material conclusion
   — global net-added set exactly the badge characters + 勇士 repeat, no new
   CJK character — is correct and verified. If the KIT is ever revised, the
   parenthetical should read "(P8 ×6)".
2. **Scratch-dir wipe during this proofread** (for the coordinator, not the
   edition): at ~16:15–16:20 UTC on 2026-12-07, everything under
   `hidden_files/w51/` except my own `scratch-proof-zh-tw-it-dec07/` was
   deleted — SOP-2026-w51.md, ledger.md, run-log.md, and all `scratch-*`
   dirs, including the builder's `scratch-fanout-zh-tw-it-dec07/`
   (translations.py + gate logs). Disk was at 106G used, over the ~105G
   quota line, so this looks like an emergency disk cleanup. The edition
   itself is intact (PDF/SVG SHAs re-verified after the wipe). My own
   scratch files were also partly wiped; all verification results are
   recorded in this report. Note: the task named a scratch dir
   `scratch-proof-zh-tw-it-dec07` which did not exist; the builder's actual
   scratch dir was `scratch-fanout-zh-tw-it-dec07` (I read its logs before
   the wipe).

**Verdict: FINAL — 0 issues.**
