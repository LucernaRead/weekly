# FIX-LOG — 2026-w52-it-zh-cn (independent proofread round 2)

Date: 2026-12-14. Source: `PROOFREAD-round2.md` (NOT FINAL, 2 findings,
both Simplified Chinese explanation layer; frozen Italian core
untouched). Fix applied by predecessor agent, re-rendered, and
re-verified gate by gate on takeover. No insert/commit/push;
weekly-direct untouched. Awaiting fresh independent proofread —
**not FINAL**.

## Finding 1 — `entro` inclusive deadline (P8 notes 89, 91, 100, 125)

「日前」 (exclusive) replaced with inclusive forms:

- 89 / 125: 「预算法案须不迟于12月31日通过」
- 91: 「预算委员会不迟于12月16日结束工作」
- 100: 「截至12月31日仍未通过法案，将启动临时预算」

Sweep: no 「日前」/「之前」/「截止」 left in the Chinese layer;
remaining 「圣诞前夜」 is the noun la Vigilia, correct. Core `entro`
occurrences are exactly the four noted items (89/91/96-stem/100/125;
96 note is grammar-only).

## Finding 2 — `Campioni` category name (5 places)

「冠军歌手」 replaced by retained category name + gloss
「Campioni 组（成名歌手组）」:

- P3 caption: 「米娜在1960年圣雷莫音乐节：2027年 Campioni 组（成名歌手组）将有25位。」
- P8 notes 30, 38, 118: 「2027年圣雷莫 Campioni 组（成名歌手组）有25位」
- ABSTRACT: 「圣雷莫2027 Campioni 组（成名歌手组）二十五位」

Sweep: no 「冠军」 left; 「胜者」/「青年组」 uses are genuine
(Supercoppa winner, Giovani winners) and unchanged. `Big`/`Giovani`
remain Italian in core text, glossed 青年组 where explained.

## Rebuild

Source edits in `content34.py` (caption, notes 30/38), `content56.py`
(notes 89/91/100), `content8.py` (notes 118/125), `ABSTRACT.txt`.
Rebuilt (TOTAL 150, zero warnings; P8-keys flow 2516/2552),
text re-exported, rendered under render lock (available ≥500 MB
gate; lock released, only own lock touched): print fat 2,962,730 B
→ flate_to_jpeg q80 2,012,105 B → font_dedup 656,200 B; web fat
1,466,944 B → q80 764,279 B. Only p3/p8 SVGs changed vs pre-fix
(p3 `03c5f726fbb5fd7a`, p8 `02c70091b8b19367`); other six pages
byte-identical.

## Gates (re-run on takeover, all PASS)

- Core-it four SHA re-verified, match dispatch; TO-FILL 11 = core 11.
- `occlusion_audit.py --core`: 0 flags, 0 new vs core (selftest fired).
- `boxtitle_check.py`: 27 titles, 223 body lines, 0 DEFECT/OBSERVE/marginal.
- `p8.py compare --total 150`: CLEAN, 150/150, missing=[], extra=0,
  uncertain=[], keydiff=[] (note-set equal).
- Freeze diff: added CJK 2,647 (reader zh-cn); removed strings are
  explanation/furniture/captions/notes only, no core string removed.
- Spill sweep: 0 SPILL, 105 OBSERVE (as pre-fix). Head check PASS.
- PDFs both 8 pages, 1462.5×2025 pt. pdftotext print == web ==
  fat, plain 47,951 B and `-layout` 102,250 B, byte-identical.
- Render diff fat vs slim worst page: print 0.000196, web 0.000311
  (gate ≤0.0005).
- Fonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK **SC only**, embedded/subset/unicode; no JP/KR/TC face.
- CJK↔Latin junctions (print == web): 377 scanned, tightest
  −2.26 pt (Latin + fullwidth comma, as adjudicated in round 2,
  ink does not touch); new Campioni junctions clean on cards.
- P8 min answer font 9.75 pt; keys end inside guide.
- All 8 cards inspected at full size: no overflow/overlap/footer
  intrusion; fixed strings visible P3 caption and P8 notes
  30/38/89/91/100/118/125.

## New four SHA-256

| File | Bytes | SHA-256 |
|---|---:|---|
| `2026-w52-it-zh-cn.text.md` | 47,199 | `c6dc60a24d51650be8b2ff1a9a32a6db87cedfb5f85aba8813ad012a3bf82421` |
| `Lucerna-VOL9-it-zh-cn.pdf` | 656,200 | `b1c99a250a41f06c886f882b95ca0ab3e3422dc2ee320018923b7d2d05842105` |
| `Lucerna-VOL9-it-zh-cn.web.pdf` | 764,279 | `bad56eb9cb6fd91bf605f8f64f8e65f967408f216aa7570d8dce43a5e99a0faf` |
| `ABSTRACT.txt` | 276 | `d559af83d8bb74f12131f21f79a4dc11a27071593b2deccaee2eeda785ec8ee8` |

Scratch (`scratch-fix-it-zh-cn`, `scratch-fix-it-zh-cn-r3`) cleaned
after verification. KIT measurements updated to the values above.
