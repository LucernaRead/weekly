# Self-proofread round 1 (builder) — 2026-w51-nl-ja

**This is a SELF-proofread by the builder, NOT an independent proofread.
It does NOT certify FINAL.** Independent proofread is still required
before insertion (repo AGENTS.md).

Date: 2026-12-08/09. Edition: `2026-w51-nl-ja` (target nl, reader ja),
built from core-nl (round-3 independent proofread FINAL, 0 issues,
2026-12-07). Build 5 artifacts. Method: full read of the exported
`2026-w51-nl-ja.text.md` (1,356 lines, 57,066 B) + visual check of all
8 rendered cards (build 3, full-page; build 4, changed pages re-checked
by SVG baseline scan; build 5, P4 card re-viewed after render — see
FIX-LOG.md Fix 5).

## Text read (P1–P8 + Answers 1–150)

- **1 issue class found and fixed in build 4 (FIX-LOG Fix 4):** six
  Japanese notes ended on a bare particle with the verb dropped
  (`答えは8ページに`, five A/B bridges leaving a lone `。`, the P3 gloss
  leaving a lone `。`, Q63/Q89 key notes leaving 1–2-char tails).
  All fixed in-map; re-gated clean.
- **1 further instance found in this read and fixed in build 5
  (FIX-LOG Fix 5):** the P4 results-box note
  `結果は次号VOL.9に。` (same verb-less class). Fixed in-map to
  `締め切り時点で第16節は未開幕、結果は次号VOL.9に載っています。`.
  After the fix, a grep of the whole edition (text + all sources) for
  Japanese strings ending on `に。/へ。/で。/を。/は。/が。/と。/から。/まで。`
  returns zero matches.
- **Verified, no issues:**
  - All dates/weekdays with `date -d` (Europe/Amsterdam): Dec 14 Mon,
    15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 24 Thu; Jan 3 Sun,
    Jan 4 Mon, Jan 15 Fri, Feb 28 Sun — all match the Dutch article
    text and the Japanese renderings (12月17日木曜日, 12月19日土曜日,
    12月13日日曜日, 12月14日月曜日, 12月18日金曜日, 12月15日火曜日).
  - P6 chart arithmetic re-added: 41+29+18+12=100 (Q87),
    41+29=70 (Q85); Q46 2000−19=1981; Q43 Top 2000 28th edition;
    Q44 19 light artworks; Q45 Dickens Festijn 34th — all match the
    articles.
  - Term consistency (gloss vs key notes): ライン番号, 時刻表,
    ストライキ, スケートリンク, リーグ節, 順位表, 最下位チーム,
    アディショナルタイム, ウィンターブレイク, ライトアート作品,
    時間枠, 別れ, 投票バス, 最低年齢, 身分証義務, ヘルメット義務,
    業者, ファットバイク, 出演者リスト, ストリーミング, 再会,
    寄付 — the same Japanese term is used in the gloss, the word bank
    and the key note in every case checked.
  - Q137/Q138 translation keys are the Japanese sentences for the
    Dutch→Japanese items; Q139/Q140 keys stay Dutch (Japanese→Dutch
    prompts) — as designed in the map.
  - Q150 key/note are Japanese (free writing, model text below) — as
    designed; the printed P8 key is `✓` by design (same as pt-ja/en-ja).
  - No remaining Chinese in the Japanese layer (remaining-CJK audit +
    simplified-only-char scan: zero). No internal labels, week codes or
    language codes inside the edition.
  - W50 promises carried: Top 2000 top 10, full Top 2000 list Mon 14 Dec,
    Belastingplan vote Tue 15 Dec, reader letters + best P8 texts,
    kerstvakantie from Sat 19 Dec — all covered in-issue or as VOL.9
    previews per core KIT §8; written into WEEKLY-KIT.md. No real reader
    letters arrived; the Joris example letter + disclosure is the core's,
    carried verbatim.

## Visual check (cards)

- Build 3: all 8 cards read in full (overflow/overlap/truncation/
  orphan/wrong image/footer intrusion; P7 attribution lines inside
  columns, tight to quotes; D2 at footer/kicker/gloss boundaries).
  Found: the Fix 4 items above (verb-less note, orphaned 。, short
  key tails) — fixed in build 4.
- Build 4: SVG baseline orphan scan (no lone 。; no 1–2-char CJK tails
  except the two inherited P8 tails Q134 `所` / Q136 `的語`, which match
  the core's own lone `点`/`语` at the same Qs). P7 unchanged from
  build 3 (byte-identical SVG).
- Build 5: only `p4-sport.svg` changed (the P4 box note); the P4 card
  was re-viewed after render (FIX-LOG Fix 5). All other pages
  byte-identical to build 4.

## Not verified by this round (for the independent proofreader)

- The Dutch core layer (already round-3 FINAL, 0 issues — not re-read
  here beyond the Japanese-adjacent strings).
- The two inherited items flagged to the coordinator (FIX-LOG §"Left
  as-is"): the P2 SPILL (`lijnnummers IC, ICD en S.`, +7.77 px, a core
  layout bug) and the P4 boxtitle OBSERVE (`SPEELRONDE 16: NOG ONBEKEND`,
  +40.5 px, inherited from core).
- The P8 short tails that mirror the core (Q134/Q136/Q98/Q140) and the
  P5 C-bridge tail `置く。` — left as-is, see FIX-LOG.

## Conclusion

**CLEAN for the Japanese explanation layer as far as this self-read
goes** (all issues found were fixed in-map in builds 4–5 and re-gated).
This is NOT a FINAL certification — an independent proofread round is
still required before insertion.
