# Self-proofread round 1 — 2026-w51-es-zh-cn (2026-12-08)

Builder self-check, SOP §8. Full end-to-end read of the build-2 text
export (`2026-w51-es-zh-cn.text.md`, 1,383 lines, 51,006 bytes) against
the core-es KIT + core sources, plus all 8 rendered cards viewed
(`cards/p1–p8.png`, build-2 render 10:41:57Z).

## Scope checked

- All 8 pages read in full (Spanish target text + Simplified-Chinese
  explanation layer), all 150 exercises + all 150 printed answers
  re-checked against their page articles (registry vs printed keys
  150/150, three-way check green — see KIT §7).
- Weekdays re-checked with `date -d` (Europe/Madrid): 12-14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue,
  23 Wed, 25 Fri, 31 Thu; 2027-01-15 Fri, 01-20 Wed, 01-26 Tue,
  01-28 Thu, 01-30 Sat, 02-06 Sat — all match the text.
- Numbers cross-checked: 400.000 / 125.000 / 50.000 / 20 / 2.870 /
  +98 / 205 / 100.000 / 1.807 / 104 / 1786 / 232 / 896 / 18 / 350 /
  176 / 174 / 8.6% / 4.1% / 588,365 / +9.1% / −4,234 / 2.4M — all
  present and consistent between articles, boxes, charts and answers.
  Day counts verified: 29 Nov → 23 Dec = 24 days; 29 Nov → investidura
  15–20 Jan = 47–52 days.
- TO-FILL markers: 19, verbatim, same set as the core (SVG 19,
  text.md 19, code 19 + 3 file-header comments). None filled.
- Golden sentences: 8/8 verbatim Spanish + single (Página N) note,
  matching core KIT §3.
- Model text: 99 words (`len(MODELO.split()) == 99`).
- Answer spot-checks (re-derived from the articles, not copied from
  the registry): Q14 (Plaza de España, 7 Jan), Q21 (104 casetas),
  Q24 (Plaza de España), Q45/Q135 grammar labels, Q56–59 comparatives
  (más importante / muchísimos / peor / mejor), Q60–64 pretérito
  perfecto, Q75–78 gerunds, Q86–88 day counts, Q97–100 keywords,
  Q101–104 future forms, Q109–111 words of the year, Q113–120 cloze,
  Q137–140 translations, Q145–149 dialogue cloze, match-set keys
  Q25–28 / Q34–37 / Q52–55 / Q141–144 (lefts vs rights verified
  pairwise). All correct.
- Cards viewed P1–P8: masthead, bands, boxes, charts (350-seat bars
  176/174, timeline, Copa table), TO-FILL boxes, exercises, P8 answers
  block with `— 第 N 版 —` separators, swan-pen image, footers. No
  overflow, overlap, or footer intrusion (occlusion 0 flags, edge scan
  0 TOUCH / 0 NEAR, spill 0 SPILL — see KIT §7).

## Findings fixed BEFORE this round (build 2, see FIX-LOG.md)

- F1 (coordinator scope addition 1): Q14 note said La Navideña was
  at Plaza Mayor — wrong. The exercise body itself and the P2 article
  both say Plaza de España; Plaza Mayor is the different 104-caseta
  market. Note now reads "西班牙广场 Navideña 开到 1 月 7 日".
  Verified in this round: Q14, Q21, Q24 and the P2 article/box all
  agree (Plaza de España = ice rink / 7 Jan; Plaza Mayor = 104
  casetas / 31 Dec).
- F2 (coordinator scope addition 1): Q135 note "主语 + 动词 + 宾语"
  mislabels a copular sentence. Now "时间状语 + 系动词 + 主语"
  (el sábado = time adverbial, es = copula, la gala = subject;
  no direct object).
- F3 (coordinator scope addition 2, same defect class as F2, found
  in my own sweep of all 宾语 notes — only two existed): Q45 note
  "主语 + 动词 + 宾语 + 时间" → "主语 + 系动词 + 表语 + 时间"
  (será is copular; "Capital Europea de la Cultura" is the
  predicative complement, not an object).

## Observations accepted without change

- O1: P1 `LOS PREMIOS` box mixes full-width `（` with half-width `)`
  (e.g. `El Gordo（头奖每张 40 万欧元）`) — core Spanish-target text,
  kept verbatim.
- O2: P3 byline wraps `→ B1` onto a second line — inherited from
  the core, same text.
- O3: P7 error-clinic last item wraps `20.»` onto its own line —
  inherited from the core, same text.
- O4: boxtitle 2 OBSERVE (P2 +112.0 px, P5 +17.7 px) — identical to
  the core's values, overhang into empty column space, not defects.
- O5: Q150 prints as `150. ✓ 范文见本版 H 区（99 词）` (registry key
  is the explanation-layer label `（开放题，范文如下）`) — expected,
  same as the core pattern.
- O6: P7 letter's full-width parens `（ejemplo, escrito por la
  redacción）` are core Spanish target content, kept verbatim.
- O7: P2 `¿Y TÚ?` box drops the page-7 clause in the Chinese line
  (as the es-it sibling did) — the Spanish line carries the full
  text; no information is lost.
- O8: Q23 `«caga»` rendering (`tió 是会"拉"礼物的木头`) is faithful
  to the Spanish; the P2 gloss keeps the core's `拉屎小人` wording.

## Verdict

**NO OPEN FINDINGS.** One full round with zero issues outstanding.
Independent proofread to be dispatched by the coordinator (not done
in this build).
