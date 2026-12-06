# FIX2-LOG — 2026-w50-ru-en (fanout-A fix2)

Fix agent: W50 ru 家族 fanout-A fix2 (ru-en/ru-es/ru-fr 三版并修，本文件为 ru-en 版).
Date: 2026-12-05 (UTC).
Scope: round1 裁决的 2 项 BLOCKING（均为 fix1 前已存在的 A 组 build 缺陷，P1，content12.py 内）。
fix1 改动（content8.py:116）不动；不改共享工具；不 commit、不 push、不跑 lint --write。

## Defects (proofread-round1, 2026-12-05)

- Legacy-2 — P1 LINEX：横线 y=1856（框 [87.4, 1855.4, 1862.6, 1856.6]）擦 gloss 行
  `from the same city.`（baseline 1869.95，ink 顶 1855.95），零间隙相接；occlusion audit 1 flag。
- Legacy-3 — P1 boxtitle：`IN THE NEWS` 超 cream 框右缘 +22.8px（ink 右缘 1884.8 vs 框右缘 1862.0），
  core 同标题 −22.0px（净空），为回归。

## Pre-fix measurement (本轮独立量测，tools/venv + occlusion_audit.ink_box，见 scratch-ru-fanout-a-fix2/measure_p1.py)

- Gloss 行 1 baseline 1844.30，ink (1439.5, 1830.3, 1840.0, 1849.3)；
  行 2 baseline 1869.95，ink (1439.5, 1855.95, 1606.75, 1874.7)（'y' 降部底 1874.7）。
- 下行余量：f2 天气流 ink 底 2122.3（限 2300）、caption 底 2247.9、quiz 流 ink 底 2484.9（限 2560）、
  footer ink 顶 2611.5；КОРОТКО 框内文止于 2273.4（框底 2304）。下行整体下移 12px 全部有余量。
- Boxtitle：27pt 时 text_w=423.4px，ink 右缘 1884.8；24pt 时 text_w=376.4px，
  预测 ink 右缘 1837.8，框内净空 24.2px（≈ core 的 22.0px）。

## Fix decision

- LINEX：移横线到 gloss ink 底之下（y=1880；上距 en 降部底 4.7px），并把横线之下整行下移 12px
  （image iy / f2 流 / КОРОТКО 框 + 标题 + brefs / quiz 行），使横线与图、框均留空隙。
  不动 gloss 文本（零内容改动）；不把横线塞进两行 gloss 之间（仅 6.65px 缝，2.6px 间隙仍属贴合）。
- Boxtitle：标题 27pt → 24pt（与同页另两框标题「В ЭТОМ НОМЕРЕ」「КОРОТКО」的 24pt 一致），
  文字一字不动，含义全留。

## Original lines (backup, 改前原行，content12.py)

```
L68:  p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　IN THE NEWS", 27, "sans", True, OLIVE)
L109: p.hline(MX, RIGHT, 1856, LINE, 1.2)  # W47 fix: was 1844 — the rule struck
L110: # through the descenders/CJK bottoms of the «СЛОВО НЕДЕЛИ» gloss line.
L111: iy = 1874
L117: f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-snow")
L123: p.rect(bx, 1874, CW, 430, fill=BOX)
L124: p.text(bx + 22, 1914, "КОРОТКО　IN BRIEF", 24, "sans", True, OLIVE)
L130: byy = 1944
L135: qy = 2312
L139: qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
```

## Changes (改后)

```
L68:  p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　IN THE NEWS", 24, "sans", True, OLIVE)
L109: p.hline(MX, RIGHT, 1880, LINE, 1.2)  # fix2: was 1856 — the rule grazed the
L110: # «СЛОВО НЕДЕЛИ» gloss line 2 ascenders (ink top 1855.95); moved below the
L110b:# gloss (ink bottom 1874.7) and the row below shifted +12px.
L111: iy = 1886
L117: f2 = Flow(p, [(COLX[2], CW)], 1886, 2300, tag="P1-snow")
L123: p.rect(bx, 1886, CW, 430, fill=BOX)
L124: p.text(bx + 22, 1926, "КОРОТКО　IN BRIEF", 24, "sans", True, OLIVE)
L130: byy = 1956
L135: qy = 2324
L139: (unchanged — qy+54 / 2560 bound still hold: quiz ink ends 2496.9 < 2560)
```

## Re-render (2026-12-05 19:27–19:33 UTC)

- `bash render_one_ru_A_fix2.sh 2026-w50-ru-en` (bash, NOT sh). Lock wait 19:19:09–
  ~19:27 UTC, attempt 98 (holder ja-ko-zh-tw-fix1); 5 s polling, 90-min budget.
  Memory at take: 2307 MB (≥ 500 MB gate). Lock released by trap on exit.
- `run.py`: OK. 150 exercises (A2 46 / B1 79 / B2 25; by page 10/18/18/18/18/18/12/38;
  model essay 89 words; 0 FLOW OVERFLOW / HEAD TOO WIDE). P1-headline flow ends
  y=1849 (unchanged); P1-snow flow ends y=2173 (+12); P1-quiz flow ends y=2503 (+12).
- `gates.py`: **17/17 PASS** — same-baseline ink collisions 0; page-frame crossings 0
  (min margins 47.0/18.2/35.0/32.0); P1 top-strip gap 143.2px; TO-FILL 8.
- `render.py`: cards P1–P8 PNG 1950×2700 (8,753,994 B total);
  print PDF `Lucerna-VOL7-ru-en.pdf` 20,549,557 B.
- `webpdf.py`: `Lucerna-VOL7-ru-en-web.pdf` 2,837,676 B, 57,251 text bytes.
- RENDER OK, script rc=0.
- Post-render geometry (measured on the new SVG, same ink-box method as round1):
  hline y=1880 (box [1879.4, 1880.6]); gloss line 2 ink bottom 1874.7 → 4.7px clear
  above the rule; image top 1886 → 5.4px clear below the rule; boxtitle ink right
  1837.95 → 24.05px inside the cream box (predicted 1837.8).

## Post-render gates (2026-12-05 19:34–19:41 UTC)

- §1 text.md: re-exported 63,515 B, 284 blocks, 8 pages, answers 1–150 present;
  `Фото:` 0=0, `Картина:` 0=0, match label `Matching` 5=5, `Страница N` refs 8=8.
  SHA **unchanged from fix1** (`ff4d2cf8…8267`) — zero text change (only coordinates
  + title size changed).
- §2 freeze baseline: **8/8 SVGs byte-identical**; core SVGs unchanged (verified by
  direct re-run after the check script stopped mid-§2; see note below).
- §3 freeze diff: removed=668 added=328 (identical counts to fix1), **bad_removed=11
  bad_added=0** — the same 11 wrap-split fragments as fix1/round1; round1 §4-1
  adjudication stands (false positive, NOT blocking; shared-tool fix deferred).
- §4 p8 compare: **CLEAN 150/150**, missing=[] extra=[] keydiff=[].
- §5 occlusion audit: selftest OK; **0 flags** (was 1 LINEX — fixed).
- §6 boxtitle: **0 DEFECT, 1 OBSERVE** (66 titles, 739 body lines; OBSERVE is the
  inherited core `2026 ` +16.7px).
- §7 text layer: print=57251B web=57251B byte-identical (plain + layout), TO-FILL 8;
  per-page print/web comparison 8/8 identical (P1 6453 / P2 6556 / P3 5923 / P4 6590 /
  P5 5530 / P6 6020 / P7 6519 / P8 13660 B). The 1B delta vs fix1 (57252B) is
  pdftotext extraction only: the 24pt title extracts on one line where the 27pt
  title extracted on two; sorted line multiset vs fix1 differs in that title line
  alone (verified).
- §8 P8 min font 9.75pt (max 34.5pt, spans=995); max text y 1971.4pt ×8.
- §9 edge scan: 8 pages, 0 TOUCH, 0 NEAR (min ≥44.6pt).
- §10 hashes: print `88f115bb7d572e399ebd1b8990f67930e3ae7015d68ac73620670c19589ec524`,
  web `ed0ca396471879577c888fe9a53f2823c507472706cd00f0e75eae393c1f5ac0`,
  text.md `ff4d2cf87f0a83a905878fc8c94d641712273f88fe63bcf4950a100fec3e8267`.
- `spill_sweep.py`: **0 SPILL**, 200 OBSERVE (rc=0).
- NOTE on the check runs: run 1 (19:34) hit transient disk-quota errors (EDQUOT)
  writing new scratch files — §1/§2/§3/§4 file writes failed, but §5–§10 ran green
  on the new products. Run 2 (19:36) stopped silently during the §2 freeze rebuild
  (no FAIL line, no further output; cause not established — the rebuild itself
  succeeds standalone). Every section was then verified individually with the
  numbers above. Disk quota: freed 40 MB by removing my own freeze build-copy
  (`scratch-ru-fanout-a-fix2/freeze-2026-w50-ru-en/build-copy`, reproducible
  intermediate) after the 8/8 verification; probe writes OK after that. The
  check script's printed `CHECK rc=0` is not trustworthy (known subshell bug);
  FAIL lines were counted by hand: 1 (diff adjudication false positive only).
- 8-card visual check: P1–P8 coherent; P1 rule sits below the gloss with clear
  space above the image; `IN THE NEWS` inside its cream box; quiz row and
  КОРОТКО box +12px with no collisions (gates 0/0).

## Files

- `WEEKLY-KIT.md` updated (new SHA/sizes + fix2 section).
- Logs: `hidden_files/w50/scratch-ru-fanout-a-fix2/` (`render-fix2-2026-w50-ru-en.log`,
  `check-2026-w50-ru-en.log`, `diff-2026-w50-ru-en.json`, `p8-2026-w50-ru-en.json`,
  `freeze-2026-w50-ru-en/` (build-copy removed after verification, see above),
  `edge-2026-w50-ru-en/`, `spill-2026-w50-ru-en/2026-w50-ru-en.json`).
- No git operations in this round (edition dir is untracked; no commit/push).
- No "final" claimed: round 2 independent proofread still required.
