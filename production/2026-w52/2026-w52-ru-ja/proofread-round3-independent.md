# Proofread round 3 — independent, 2026-w52-ru-ja
Verdict: FINAL (full round, zero issues)

## Four SHA re-verified (match dispatch/KIT exactly)
- text 69,925 B b8e75495fa982e777ba67e1108b943b571655c6849770d8f33e79b93de13df27
- print 1,034,098 B c47f133027ca6f5e1b6704ce6c7185d5f6f1a5d73d2a4e45a0c940254fcba4ef
- web q80 1,003,946 B 81ce4944a1e071c92c99896a99818d501f3a0b09668523efbac9e326333ee569
- ABSTRACT 597 B 5ea9142e5c3f45357e9b86960850109607b3b30ab25c97d5466dbbb01e043378

## Round-2 fixes re-verified
1. Q23 (registry + P8): 「400を超えるイベント」 (>400), no 400以上 remains.
2. ABSTRACT: 「12月22日に飾りつけが終わる予定の…」 hedge kept, single line,
   Japanese, no ASCII double quotes, VOL.9/A2–B2/150 present.
3. P1 caption: 「街の12月。」 matches core "Декабрь — в городе."
4. CJK seams: P6 calendar note and P7 clinic punctuation sit tight
   (）/」 + 。/、 no gap) on cards; residual 」 ink-side bearing is JP glyph.

## Full round
- Japanese layer read item-by-item vs frozen Russian core (text.md + cards):
  scope/denominator/modality/totals/months/deadlines, > vs ≥, golden
  phrases, あなたは？, connective glosses, polite register consistent,
  no facts beyond core, ё preserved in core layer (no new Cyrillic types
  except clinic lowercase каникулы).
- Anchors agree: main tree by 12-22 (予定), Kremlin children's tree opens
  12-25, work 12-28–30, holidays 12-31–1-10 (11 days); weekdays date -d
  Europe/Moscow verified (21 Mon, 22 Tue, 25 Fri, 28 Mon, 30 Wed, 31 Thu).
- 150 exercises continuous, every key rechecked vs stem/core; p8 compare
  CLEAN missing=[] extra=0 uncertain=[] keydiff=[], note-set = core, 150/150.
- Gates self-run: check_core golden 8 (8th P7 only) BAD 0 gloss 0
  collisions 0; occlusion_audit 0 flags; boxtitle 94 titles 0/0;
  spill_sweep 39 boxes 0 SPILL; freeze baseline 8/8 byte-identical,
  freeze diff added CJK 3,353 = Japanese layer (KIT exact).
- pdftotext print = web byte-identical 64,724 B, both 8 pages, TO-FILL ×19
  in each PDF (= core set/order; text.md 15 lines as core).
- pdffonts: only NotoSerifCJKjp/NotoSansCJKjp CJK faces, no SC/TC/KR.
- text.md first line masthead/VOL.9/theme in Japanese; headers/footers
  Japanese (本文はロシア語 解説は日本語), no English stub.
- 8 cards viewed: badges/footers clear of images, no right-edge touch,
  no orphan punctuation, VOL.9/VOL.10 unbroken, Cyrillic word spacing clean.
No files changed except this report; no insert/commit/push.
