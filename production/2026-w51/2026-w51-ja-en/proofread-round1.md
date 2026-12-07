# Self-proofread round 1 — 2026-w51-ja-en

Japanese target text, English reader explanations. Read on the rendered
cards (1200×800 PNGs), all 8 pages, from scratch, twice.

## Pass 1 — build 3 cards (2026-12-07 ~19:51–20:05 UTC)

Viewed P1–P8 in full. Findings:

1. **P7 — golden phrases 7–8 show "(第7面)" instead of "(p. 7)".**
   Phrases 7 ("The Bank of Japan meets on 17 and 18 December.") and 8
   ("Meteors stream from the direction of Gemini.") render the page
   reference in Japanese; phrases 1–6 correctly render "(p. 1)"–
   "(p. 5)". Cause: the W50 reuse table carried 第1面–第5面 → "p. 1"–
   "p. 5" only; "第7面" was never added to the translation table.
   Fixed (Fix 4 in FIX-LOG.md): added "第7面" → "p. 7"; rebuilt
   (build 4, only p7-kotoba.svg changed).
2. **P8 subtitle investigated — NOT a defect.** "第8面　週の大きなテスト
   + 全ての答え" stays in Japanese. It is Japanese target-language
   furniture (no Chinese source string exists for it, unlike the
   P2–P6 band subs); W50 ja-en kept it byte-identical too. The English
   explanations on P8 are the answer notes.

Everything else in Pass 1 was clean: P1 masthead (VOL.8 第8号,
14–20 December 2026), lead 『VIVANT』 ¥5.8B, word-of-week box
one-line para ("興行収入 = box-office takings, ticket sales."),
quiz 7–10; P2 "December words" with English glosses, "Your turn"
with English; P3 kanji/Kōhaku, calendar 14 Mon / 17 Thu / 18 Fri /
19 Sat / 20 Sun / 23 Wed, both TO-FILL bridges; P4 ekiden/J1/table
tennis, TO-FILL; P5 M-1, TO-FILL, ex. 71 key unchanged; P6 BOJ/film
records, chart, TO-FILL; P7 error clinic, frame, readers' corner
(shortened English letter note, teaser ends clear of the footer);
P8 150 answers with English notes, E-section keys matching the P7
quotes, junctions visibly spaced.

## Recovery — 20:29 UTC wipe (between Pass 1 and Pass 2)

At ~20:29 UTC a stray run of a verbatim copy of this build's apply
script (in the ja-de scratch dir, ED still pointing at this edition)
rebuilt the edition directory and wiped all rendered products
(SVGs, cards, both PDFs, FIX-LOG.md, ABSTRACT.txt, .text.md). The
.py sources came out byte-identical to build 4 (verified with `cmp`
against the scratch build copy), so no content was lost. Recovery:
SVGs restored from the scratch build copy (SHA-256 checked against
svg-hashes-build4.txt); FIX-LOG.md restored from backup with Fixes
3–4 re-appended; ABSTRACT.txt restored; .text.md re-exported (SHA
matches the build 4 value); cards + PDFs re-rendered under the lock
by the ja-de agent's restore waiter (20:39–20:44 UTC) and SHA-verified.
Print PDF SHA matches the build 4 value exactly; the web PDF differs
from the wiped build 4 file by 19 bytes (font-subset
non-determinism) with its text layer verified byte-identical to the
print PDF (51,331 B each). See FIX-LOG.md "Recovery note".

## Pass 2 — re-rendered cards, from scratch (2026-12-07 ~21:00 UTC)

Per SOP §8 rule 4, re-read all 8 cards after the Fix 4 rebuild and
the recovery re-render. Result: **0 new issues.**

- P1: masthead, lead, "Note — 興行収入 box-office takings …",
  "Week in numbers", "Word of the week" one-line para with a clean
  gap above the section rule, theatre photo, quiz 7–10, footer
  "Lucerna JAPANESE WEEKLY VOL.8 Japanese text English
  explanations" + "Page 1 of 8". Clean.
- P2: band "Year-end money and the lottery", "December words" with
  English glosses, "Your turn" with English, exercises 11–28.
  Clean.
- P3: band "Kanji of the year and Kōhaku", both TO-FILL bridges,
  calendar dates/weekdays, glosses, exercises 29–46. Clean.
- P4: band "The high-school ekiden and the J1", TO-FILL, "20日（日）
  は、駅伝とM-1" strip, exercises 47–64. Clean.
- P5: band "The M-1 final and young people's words", TO-FILL,
  microphone photo, exercises 65–82, ex. 71 key unchanged. Clean.
- P6: band "The Bank of Japan and film records", TO-FILL, chart
  (58億円 vs 55.2億円 with the Chiikawa caveat), exercises 83–100.
  Clean.
- P7: phrases 7–8 now read "(p. 7)" — **Fix 4 confirmed visually**.
  Error clinic, frame ("Pattern: go and see …."), readers' corner
  with the shortened English letter note, VOL.9 teaser clear of the
  footer. Clean.
- P8: 150 answers with English notes; E-section keys match the P7
  quotes; last keys end well above the footer (last printed key
  baseline 2518.4, guide 2560); junctions visibly spaced ("Money
  from the state is called 給付金", "Less tax is called 減税").
  Clean.

Weekday/date pairings re-checked with `date -d` (Asia/Tokyo):
14 December Monday, 17 Thursday, 18 Friday, 19 Saturday,
20 Sunday, 23 Wednesday, 24 Thursday, 31 Thursday — all as printed.

**Verdict: FINAL — 0 issues.**
