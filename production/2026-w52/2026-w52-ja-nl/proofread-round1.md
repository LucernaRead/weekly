# Proofread round 1 (builder self-proofread, takeover) — W52 ja-nl VOL.9

Date: 2026-12-15. Not FINAL; independent round required (SOP §8).

Takeover audit: predecessor builder errored in compaction. Existing
edition dir had sources, SVG, cards, both PDFs, text.md, ABSTRACT but
no WEEKLY-KIT / SYNC-LOG / self-proofread, and cards+PDFs (01:18–01:45
UTC) predated the last source fix (content56.py 01:51, notes 78/96/97),
so they were stale. Core four SHA recomputed and match core KIT /
round-4 FINAL exactly. Dutch layer judged credible (full native
explanation layer, gates green in scratch logs) — continued, not redone.

Method: complete visible text read page by page (text.md) against the
Japanese core; all 8 cards viewed full-size; 150 keys/notes read on
the P8 card and registry; TO-FILL 5 counted verbatim; dates/weekdays
verified `date -d` Asia/Tokyo (14 Mon … 27 Sun, 31 Thu, Jan 2 Sat,
3 Sun, 4 Mon, 10 Sun); mechanical gates re-run after fixes (KIT).

Issues found and fixed in the Dutch layer only (Japanese frozen;
count-verified script, then rebuild + re-gate + re-render):
1. P2 band subtitle `de zonnewende` (unqualified) → `de
   winterzonnewende`; same in P8 notes 12/114 and note 13 yuzubad.
2. 風物詩 gloss/note 45 `een vast seizoensritueel` → `een typisch
   seizoensbeeld` (typical seasonal sight, not a ritual); 投票
   `stemmen` → `het stemmen`.
3. P3 reader box `Welke ene kanji zou jij…` (ungrammatical) →
   `Welke kanji zou jij voor jouw jaar kiezen?`
4. P6 subtitle `Prijzen en de kanji-stemmen` → `Prijsstijgingen en
   kanji-stemmen`; 発行 gloss `uitgeven` → `de uitgave`.
5. P5 band `Jongeren` dropped エンタメ → `Jongeren en entertainment`;
   推し gloss `je favoriet` → `jouw favoriet`, note 81 likewise.
6. P7 letter disclosure completed: example letter, no real reader
   letter, best previous writing not received, both carried to
   VOL.10, new theme — all five elements now in Dutch.
7. Golden phrase / notes 8, 137: `Kanji van het jaar is…` → `De
   kanji van het jaar is…`; translation key 137 double full stop
   (`。.`) removed.
8. Notes 50/53 `58 scholen per ekiden, mannen en vrouwen` → `58
   scholen voor mannen en 58 voor vrouwen` (each, not total).
9. Note 58 now names men's and women's singles winners' priority
   for the 2027 Worlds selection (優勝 = title, scope kept).
10. Note 77 `Rikuryu schaatst; …` → `Rikuryu is het schaatspaar,
    geen komisch duo`; note 80 品薄 `uitverkocht` (sold out) →
    `schaars verkrijgbaar` (low stock).
11. ABSTRACT `de nieuwe M-1-winnaar` → `de M-1-finale` (champion is
    TO-FILL, not yet known at build).

Checked, not defects: 優勝 gloss `de titel winnen`; までに inclusive
in clinic (`uiterlijk op die dag`), pattern (`de genoemde dag telt
mee`), notes 19/24 (`uiterlijk op` / `tot en met`); Q31 key A = 42
(21+21, 2 specials apart, note 31); Q96 scope `tot en met april
2027`; P8 band subtitle stays Japanese (ja-en precedent); added-CJK
13 in freeze diff is quoted core vocabulary + 1 ideographic space
(adjudicated in KIT, ja-en precedent 14); keydiff 137–140 is the
Dutch translation keys.

Final pass over re-rendered cards after fixes: see WEEKLY-KIT.md
measurements. Self-proofread round 1 complete; verdict NOT FINAL
pending independent proofread.
