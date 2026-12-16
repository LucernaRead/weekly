# Proofread round 2 — independent, 2026-w52-ru-ja

Verdict: NOT FINAL (4 issues below; full round otherwise clean)

## Four SHA re-verified (match builder report exactly)
- text 69,883 B b90d9dae6e16d7ec5c85bb47b44bb3c1cb449889f9207509379628f81274dea5
- print 1,033,416 B ebcf7c86d84ab9b112742c0fb3df6afa42314d6e49dc214998bc16de0df60699
- web 1,003,792 B f2a35229591717940a26e523625162bdd5cd3561e64f02ba381f8b5341a0e59b
- ABSTRACT 576 B ba5880ae0f23294a52af0c867be4830b0d188477d7fe9327b9c42c7ad1edb2c1

## Issues
1. Boundary flipped (Q23 note, P2 registry + P8 answers): core note
   "больше 400 событий" (>400) rendered 「400以上のイベント」 (≥400,
   includes 400). Should be 「400を超えるイベント」.
2. Modality strengthened (ABSTRACT.txt): 「12月22日に完成する
   クレムリンの主ヨールカ」 states completion as fact; core P1 says
   "её украшение должны закончить" (should finish) with a TO-FILL
   confirmation pending, and core ABSTRACT does not claim completion.
   Should keep the hedge, e.g. 「12月22日に飾りつけが終わる予定の…」.
3. Caption mistranslation (P1 photo caption): core "Декабрь — в
   городе." (December in the city) rendered 「12月、街は冬です。」
   (the city is winter) — different statement, adds a claim not in core.
4. CJK punctuation seam gaps (visual, cards): a visible space before
   、/。 after a closing bracket containing Cyrillic/dates — P6 calendar
   note 「（12月26〜27日） 。」, P7 clinic 「「25 декабря」 。」 and
   「「どこへ？」 、「на ёлке」は「どこで？」 。」. Japanese punctuation
   must sit tight against the preceding bracket.

## Gates re-run (all pass)
- check_core: golden 8 (8th P7 only), BAD 0, gloss fails 0,
  same-baseline collisions 0; orphan list = text-node artefacts,
  visual kinsoku clean apart from issue 4.
- occlusion_audit svg: selftest OK, 0 flags. boxtitle_check: 94 titles,
  851 body lines, 0 DEFECT/OBSERVE. spill_sweep: 39 boxes, 0 SPILL.
- p8 compare: CLEAN missing=[] extra=0 uncertain=[] keydiff=[];
  note-set equal to core, 150/150 noted.
- freeze diff: added CJK 3,340 = Japanese layer (KIT count exact).
- pdftotext print = web byte-identical 64,684 B; both PDFs 8 pages.
- pdffonts: NotoSerifCJKjp/NotoSansCJKjp only, no SC/TC/KR face;
  Russian in Noto Serif, word spacing clean on all 8 cards.
- TO-FILL 19 occurrences, verbatim identical set/order to core.
- Weekdays date -d Europe/Moscow: 21 Mon, 22 Tue, 23 Wed, 25 Fri,
  27 Sun, 31 Thu; 1 Jan Fri, 7 Jan Thu, 10 Jan Sun, 11 Jan Mon — agree.
- 150 exercises continuous, keys/notes rechecked against stems/core;
  Japanese polite register consistent (instructions/boxes/ABSTRACT/
  golden glosses), no だろう-type weakening found besides issue 2;
  reader-letter disclosure complete, VOL.10 unbroken on P7;
  text.md first line masthead/VOL.9/theme, box titles complete.
- 8 cards viewed: badges/footers clear of images, no overflow or
  right-edge touch; explanation layer adds no facts beyond core
  except issues 2–3.

Fix 1–4, rebuild, then a fresh full independent round is required.
No files changed except this report; no insert/commit/push.
