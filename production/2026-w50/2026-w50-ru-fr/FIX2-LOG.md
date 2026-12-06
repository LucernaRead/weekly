# FIX2-LOG — 2026-w50-ru-fr (fanout-A fix2)

Fix agent: W50 ru 家族 fanout-A fix2 (ru-en/ru-es/ru-fr 三版并修，本文件为 ru-fr 版).
Date: 2026-12-05 (UTC).
Scope: round1 裁决的 3 项 BLOCKING（均为 fix1 前已存在的 A 组 build 缺陷；P1 两项在 content12.py，
P2 一项在 content12.py 词框）。
fix1 改动（content8.py:116）不动；不改共享工具；不 commit、不 push、不跑 lint --write。

## Defects (proofread-round1, 2026-12-05)

- Legacy-2 — P1 LINEX：横线 y=1856（框 [87.4, 1855.4, 1862.6, 1856.6]）擦 gloss 行
  `d'une même ville.`（baseline 1869.95，ink 顶 1855.95），重叠 0.65px，`d`/`ville` 的 `l`
  升部顶端被切；occlusion audit 1 flag。
- Legacy-3 — P1 boxtitle：`LES MÉDIAS` 超 cream 框右缘 +6.8px（ink 右缘 1868.8 vs 框右缘 1862.0），
  core 同标题 −22.0px（净空），为回归。
- Legacy-4 — P2 spill（fr 独有）：ярмарка 词框（538.5, 1618.0, 422.5, 150.0，底 1768.0），
  法语 gloss `petites maisons, gourmandises et souvenirs` 折到第三行，`souvenirs` baseline 1776.76，
  墨水底缘超框底 +8.76px，整词落框外白底；spill_sweep 1 SPILL。

## Pre-fix measurement (本轮独立量测，tools/venv + occlusion_audit.ink_box，见 scratch-ru-fanout-a-fix2/measure_p1.py)

- P1 gloss 行 1 baseline 1844.30，ink (1439.5, 1830.3, 1822.0, 1849.3)；
  行 2 baseline 1869.95，ink (1439.5, 1855.95, 1592.5, 1870.2)（无降部字母，ink 底 ≈ baseline）。
- 下行余量：f2 天气流 ink 底 2122.3（限 2300）、caption 底 2247.9、quiz 流 ink 底 2484.9（限 2560）、
  footer ink 顶 2611.5；КОРОТКО 框内文止于 2273.4（框底 2304）。下行整体下移 12px 全部有余量。
- P1 boxtitle：27pt 时 text_w=407.7px，ink 右缘 1868.8；24pt 时 text_w=362.4px，
  预测 ink 右缘 1824.0，框内净空 38.0px（> core 的 22.0px）。
- P2 gloss：现串 44 字符，svglib.wrap(19pt, 378.5px) = 2 行（`petites maisons, gourmandises et` /
  `souvenirs`）；新串 `maisons, gourmandises, souvenirs` 32 字符 = 1 行。
  en 同位 gloss `little houses, treats and souvenirs`（35 字符）亦为 1 行，fr 新串与之同长。

## Fix decision

- P1 LINEX：与 ru-en/ru-es 同法——移横线到 gloss ink 底之下（y=1880；三版 gloss 几何相同，
  en 降部底 1874.7 为三版最深，1880 对 fr 留 9.8px 上间隙），下行整体 +12px。不动 gloss 文本。
- P1 boxtitle：标题 27pt → 24pt（与同页另两框标题的 24pt 一致），文字一字不动，含义全留。
- P2 spill：缩短 ярмарка 法语 gloss：`petites maisons, gourmandises et souvenirs` →
  `maisons, gourmandises, souvenirs`（去形容词 `petites` 与连词 `et`，三样东西
  maisons / gourmandises / souvenirs 全留，含义保留；改后 1 行，落框内）。不加高词框
  （加高须连动 Запомните 行与练习区下移，级联风险大）。

## Original lines (backup, 改前原行，content12.py)

```
L68:  p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　LES MÉDIAS", 27, "sans", True, OLIVE)
L109: p.hline(MX, RIGHT, 1856, LINE, 1.2)  # W47 fix: was 1844 — the rule struck
L110: # through the descenders/CJK bottoms of the «СЛОВО НЕДЕЛИ» gloss line.
L111: iy = 1874
L117: f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-snow")
L123: p.rect(bx, 1874, CW, 430, fill=BOX)
L124: p.text(bx + 22, 1914, "КОРОТКО　EN BREF", 24, "sans", True, OLIVE)
L130: byy = 1944
L135: qy = 2312
L139: qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
L208:     ("ярмарка", "праздничный рынок", "petites maisons, gourmandises et souvenirs"),
```

## Changes (改后)

```
L68:  p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　LES MÉDIAS", 24, "sans", True, OLIVE)
L109: p.hline(MX, RIGHT, 1880, LINE, 1.2)  # fix2: was 1856 — the rule grazed the
L110: # «СЛОВО НЕДЕЛИ» gloss line 2 ascenders (ink top 1855.95); moved below the
L110b:# gloss (ink bottom 1870.2) and the row below shifted +12px.
L111: iy = 1886
L117: f2 = Flow(p, [(COLX[2], CW)], 1886, 2300, tag="P1-snow")
L123: p.rect(bx, 1886, CW, 430, fill=BOX)
L124: p.text(bx + 22, 1926, "КОРОТКО　EN BREF", 24, "sans", True, OLIVE)
L130: byy = 1956
L135: qy = 2324
L139: (unchanged — qy+54 / 2560 bound still hold: quiz ink ends 2496.9 < 2560)
L208:     ("ярмарка", "праздничный рынок", "maisons, gourmandises, souvenirs"),
```

## Re-render (2026-12-05 22:06–22:08 UTC)

- `bash render_one_ru_A_fix2.sh 2026-w50-ru-fr` (bash, NOT sh). Lock attempt 1
  (21:48:30 UTC) acquired at attempt 84 (~7 min) but was killed by a runtime
  restart mid-`run.py` — no render output, fix1 products untouched. The stale
  lock (own token `ru-fanout-A-fix2 2026-12-05T21:48:31Z pid-128769`, holder pid
  dead, no render processes running) was released with the token-verified
  `release_lock.sh` (it deletes owner.txt only on exact token match) and the
  render re-run. Lock attempt 2 (21:56:54 UTC) acquired at attempt 103
  (~9 min; ja-fr-sync-q51 held the lock in between). Memory at take: 1224 MB
  (≥ 500 MB gate). Lock released by the script's trap on exit.
- `run.py`: OK. 150 exercises (A2 46 / B1 79 / B2 25; by page 10/18/18/18/18/18/12/38;
  model essay 89 words; 0 FLOW OVERFLOW / HEAD TOO WIDE). P1-headline flow ends
  y=1849 (unchanged); P1-snow flow ends y=2173 (+12); P1-quiz flow ends y=2503 (+12).
- `gates.py`: **17/17 PASS** — same-baseline ink collisions 0; page-frame crossings 0
  (min margins 47.0/18.2/35.0/32.0); P1 top-strip gap 137.3px; TO-FILL 8.
- `render.py`: cards P1–P8 PNG 1950×2700 (8,842,607 B total);
  print PDF `Lucerna-VOL7-ru-fr.pdf` 20,553,602 B.
- `webpdf.py`: `Lucerna-VOL7-ru-fr-web.pdf` 2,841,753 B, 57,993 text bytes.
- RENDER OK, script rc=0.
- Post-render geometry (measured on the new SVGs, same ink-box method as round1):
  hline y=1880 (box [1879.4, 1880.6]); gloss line 2 ink bottom 1870.2 → 9.8px clear
  above the rule; image top 1886 → 5.4px clear below the rule; boxtitle ink right
  1823.95 → 38.05px inside the cream box (predicted 1824.0); P2 gloss
  `maisons, gourmandises, souvenirs` on one line, ink (560.5, 1738.1, 857.75, 1757.1)
  → bottom 1757.1, 10.9px inside the word box (was 1776.76, +8.76px over).

## Post-render gates (2026-12-05 22:09–22:15 UTC)

- §1 text.md: re-exported 63,266 B, 284 blocks, 8 pages, answers 1–150 present;
  `Фото:` 0=0, `Картина:` 0=0, match label `Appariement` 5=5,
  `Страница N` refs 8=8. SHA **changed from fix1** (`b2f915e0…` → `a05e3b52…`) —
  expected: the gloss shortening is a real text change (−10 B, 63,276 → 63,266;
  the new gloss is the only `souvenirs` line in the file, `petites` appears 0×).
- §2 freeze baseline: **8/8 SVGs byte-identical**; core SVGs unchanged.
- §3 freeze diff: removed=671 added=336 (fix1: added=337 — the gloss is now one
  line instead of two), **bad_removed=11 bad_added=0** — the same 11 wrap-split
  fragments as fix1/round1; round1 §4-1 adjudication stands (false positive,
  NOT blocking; shared-tool fix deferred).
- §4 p8 compare: **CLEAN 150/150**, missing=[] extra=[] keydiff=[].
- §5 occlusion audit: selftest OK; **0 flags** (was 1 LINEX — fixed).
- §6 boxtitle: **0 DEFECT, 1 OBSERVE** (66 titles, 742 body lines; OBSERVE is the
  inherited core `2026 ` +16.7px).
- §7 text layer: print=57993B web=57993B byte-identical (plain + layout), TO-FILL 8;
  per-page print/web comparison 8/8 identical (P1 6505 / P2 6677 / P3 6003 / P4 6673 /
  P5 5600 / P6 6145 / P7 6618 / P8 13772 B). The 13B delta vs fix1 (58006B) is the
  intended gloss shortening (−10B) plus pdftotext extraction (title and gloss each
  now extract on one line instead of two); sorted line multiset vs fix1 differs
  only in the title line and the gloss lines (verified).
- §8 P8 min font 9.75pt (max 34.5pt, spans=997); max text y 1971.4pt ×8.
- §9 edge scan: 8 pages, 0 TOUCH, 0 NEAR (min ≥44.6pt).
- §10 hashes: print `f04165d9767039ac43fc36135f2a420b28915dc73aef88756ee9c3b5eeef63cb`,
  web `b0bbefa45a0fea59f1fda24754c3c6ff103f893acfabff468ae1413aff482cdd`,
  text.md `a05e3b52e7069886ffcfbba3d74887de6201c0c1e2dd423485c68033ef882bed`.
- `spill_sweep.py`: **0 SPILL**, 198 OBSERVE (rc=0) — was 1 SPILL in fix1.
- The check script ran clean to completion this time (one distinct FAIL — the diff
  adjudication false positive; it appears twice in the log because the script echoes
  it through tee). Its printed `CHECK rc=0` is not trustworthy (known subshell bug);
  FAIL lines were counted by hand. Freeze build-copy removed after the 8/8
  verification to free disk quota.
- 8-card visual check: P1–P8 coherent; P1 rule sits below the gloss with clear
  space above the image; `LES MÉDIAS` inside its cream box; quiz row and
  КОРОТКО box +12px with no collisions (gates 0/0); P2 ярмарка gloss on one line
  inside its cream box.

## Files

- `WEEKLY-KIT.md` updated (new SHA/sizes + fix2 section).
- Logs: `hidden_files/w50/scratch-ru-fanout-a-fix2/` (`render-fix2-2026-w50-ru-fr.log`,
  `check-2026-w50-ru-fr.log`, `diff-2026-w50-ru-fr.json`, `p8-2026-w50-ru-fr.json`,
  `freeze-2026-w50-ru-fr/` (build-copy removed after verification, see above),
  `edge-2026-w50-ru-fr/`, `spill-2026-w50-ru-fr/2026-w50-ru-fr.json`).
- No git operations in this round (edition dir is untracked; no commit/push).
- No "final" claimed: round 2 independent proofread still required.
