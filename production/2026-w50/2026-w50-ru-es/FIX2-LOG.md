# FIX2-LOG — 2026-w50-ru-es (fanout-A fix2)

Fix agent: W50 ru 家族 fanout-A fix2 (ru-en/ru-es/ru-fr 三版并修，本文件为 ru-es 版).
Date: 2026-12-05 (UTC).
Scope: round1 裁决的 2 项 BLOCKING（均为 fix1 前已存在的 A 组 build 缺陷，P1，content12.py 内）。
fix1 改动（content8.py:116）不动；不改共享工具；不 commit、不 push、不跑 lint --write。

## Defects (proofread-round1, 2026-12-05)

- Legacy-2 — P1 LINEX：横线 y=1856（框 [87.4, 1855.4, 1862.6, 1856.6]）擦 gloss 行
  `la misma ciudad.`（baseline 1869.95，ink 顶 1855.95），重叠 0.7px，`l`/`d` 升部顶端被切；
  occlusion audit 1 flag。
- Legacy-3 — P1 boxtitle：`LOS MEDIOS` 超 cream 框右缘 +9.8px（ink 右缘 1872.1 vs 框右缘 1862.0），
  core 同标题 −22.0px（净空），为回归。

## Pre-fix measurement (本轮独立量测，tools/venv + occlusion_audit.ink_box，见 scratch-ru-fanout-a-fix2/measure_p1.py)

- Gloss 行 1 baseline 1844.30，ink (1439.5, 1830.3, 1845.75, 1849.3)；
  行 2 baseline 1869.95，ink (1439.5, 1855.95, 1586.25, 1870.45)（无降部字母，ink 底 ≈ baseline）。
- 下行余量：f2 天气流 ink 底 2122.3（限 2300）、caption 底 2247.9、quiz 流 ink 底 2484.9（限 2560）、
  footer ink 顶 2608.5；КОРОТКО 框内文止于 2273.4（框底 2304）。下行整体下移 12px 全部有余量。
- Boxtitle：27pt 时 text_w=410.6px，ink 右缘 1872.1；24pt 时 text_w=365.0px，
  预测 ink 右缘 1826.5，框内净空 35.5px（> core 的 22.0px）。

## Fix decision

- LINEX：与 ru-en 同法——移横线到 gloss ink 底之下（y=1880；三版 gloss 几何相同，en 降部底 1874.7
  为三版最深，1880 对 es 留 9.6px 上间隙），下行整体 +12px。不动 gloss 文本（零内容改动）。
- Boxtitle：标题 27pt → 24pt（与同页另两框标题的 24pt 一致），文字一字不动，含义全留。

## Original lines (backup, 改前原行，content12.py)

```
L68:  p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　LOS MEDIOS", 27, "sans", True, OLIVE)
L109: p.hline(MX, RIGHT, 1856, LINE, 1.2)  # W47 fix: was 1844 — the rule struck
L110: # through the descenders/CJK bottoms of the «СЛОВО НЕДЕЛИ» gloss line.
L111: iy = 1874
L117: f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-snow")
L123: p.rect(bx, 1874, CW, 430, fill=BOX)
L124: p.text(bx + 22, 1914, "КОРОТКО　EN BREVE", 24, "sans", True, OLIVE)
L130: byy = 1944
L135: qy = 2312
L139: qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
```

## Changes (改后)

```
L68:  p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　LOS MEDIOS", 24, "sans", True, OLIVE)
L109: p.hline(MX, RIGHT, 1880, LINE, 1.2)  # fix2: was 1856 — the rule grazed the
L110: # «СЛОВО НЕДЕЛИ» gloss line 2 ascenders (ink top 1855.95); moved below the
L110b:# gloss (ink bottom 1870.45) and the row below shifted +12px.
L111: iy = 1886
L117: f2 = Flow(p, [(COLX[2], CW)], 1886, 2300, tag="P1-snow")
L123: p.rect(bx, 1886, CW, 430, fill=BOX)
L124: p.text(bx + 22, 1926, "КОРОТКО　EN BREVE", 24, "sans", True, OLIVE)
L130: byy = 1956
L135: qy = 2324
L139: (unchanged — qy+54 / 2560 bound still hold: quiz ink ends 2496.9 < 2560)
```

## Re-render (2026-12-05 21:37–21:42 UTC)

- `bash render_one_ru_A_fix2.sh 2026-w50-ru-es` (bash, NOT sh). Lock attempt 1
  (19:56:21–21:27:44 UTC) timed out after 90 min (1080 rounds) — LOCK TAKE FAILED
  rc=2, no render happened. Lock attempt 2 (21:27:48 UTC) acquired at attempt 113
  (~9 min). Memory at take: 1171 MB (≥ 500 MB gate). Lock released by trap on exit.
  (A first attempt at 19:48:29 UTC was killed by a runtime restart before acquiring
  the lock — no effect, no render log created.)
- `run.py`: OK. 150 exercises (A2 46 / B1 79 / B2 25; by page 10/18/18/18/18/18/12/38;
  model essay 89 words; 0 FLOW OVERFLOW / HEAD TOO WIDE). P1-headline flow ends
  y=1849 (unchanged); P1-snow flow ends y=2173 (+12); P1-quiz flow ends y=2503 (+12).
- `gates.py`: **17/17 PASS** — same-baseline ink collisions 0; page-frame crossings 0
  (min margins 47.0/18.2/35.0/32.0); P1 top-strip gap 138.5px; TO-FILL 8.
- `render.py`: cards P1–P8 PNG 1950×2700 (8,848,106 B total);
  print PDF `Lucerna-VOL7-ru-es.pdf` 20,552,507 B.
- `webpdf.py`: `Lucerna-VOL7-ru-es-web.pdf` 2,840,605 B, 57,882 text bytes.
- RENDER OK, script rc=0.
- Post-render geometry (measured on the new SVG, same ink-box method as round1):
  hline y=1880 (box [1879.4, 1880.6]); gloss line 2 ink bottom 1870.45 → 9.55px clear
  above the rule; image top 1886 → 5.4px clear below the rule; boxtitle ink right
  1826.45 → 35.55px inside the cream box (predicted 1826.5).

## Post-render gates (2026-12-05 21:43–21:47 UTC)

- §1 text.md: re-exported 63,816 B, 284 blocks, 8 pages, answers 1–150 present;
  `Фото:` 0=0, `Картина:` 0=0, match label `Emparejamiento` 5=5,
  `Страница N` refs 8=8. SHA **unchanged from fix1** (`c6933ec0…a052`) — zero text
  change (only coordinates + title size changed).
- §2 freeze baseline: **8/8 SVGs byte-identical**; core SVGs unchanged.
- §3 freeze diff: removed=671 added=334, **bad_removed=11 bad_added=0** — the same
  11 wrap-split fragments as fix1/round1; round1 §4-1 adjudication stands (false
  positive, NOT blocking; shared-tool fix deferred).
- §4 p8 compare: **CLEAN 150/150**, missing=[] extra=[] keydiff=[].
- §5 occlusion audit: selftest OK; **0 flags** (was 1 LINEX — fixed).
- §6 boxtitle: **0 DEFECT, 1 OBSERVE** (66 titles, 741 body lines; OBSERVE is the
  inherited core `2026 ` +16.7px).
- §7 text layer: print=57882B web=57882B byte-identical (plain + layout), TO-FILL 8;
  per-page print/web comparison 8/8 identical (P1 6516 / P2 6658 / P3 5983 / P4 6669 /
  P5 5604 / P6 6105 / P7 6523 / P8 13824 B). The 2B delta vs fix1 (57884B) is
  pdftotext extraction only: the 24pt title extracts on one line where the 27pt
  title extracted on two; sorted line multiset vs fix1 differs in that title line
  alone (verified).
- §8 P8 min font 9.75pt (max 34.5pt, spans=998); max text y 1971.4pt ×8.
- §9 edge scan: 8 pages, 0 TOUCH, 0 NEAR (min ≥44.6pt).
- §10 hashes: print `8e6246b543543c8500fe47c98b932472d4f4c251a50148d9992dc39490ede036`,
  web `aad2ff743f61b3a8fe2adea8d7a704bcfaa1fe960943b317c7ec238da6c449fa`,
  text.md `c6933ec0c14f52863cb07c0dc4c3e1740f947c54d462da83435d4f59cc94a052`.
- `spill_sweep.py`: **0 SPILL**, 198 OBSERVE (rc=0).
- The check script ran clean to completion this time (one distinct FAIL — the diff
  adjudication false positive; it appears twice in the log because the script echoes
  it through tee). Its printed `CHECK rc=0` is not trustworthy (known subshell bug);
  FAIL lines were counted by hand. Freeze build-copy removed after the 8/8
  verification to free disk quota.
- 8-card visual check: P1–P8 coherent; P1 rule sits below the gloss with clear
  space above the image; `LOS MEDIOS` inside its cream box; quiz row and
  КОРОТКО box +12px with no collisions (gates 0/0).

## Files

- `WEEKLY-KIT.md` updated (new SHA/sizes + fix2 section).
- Logs: `hidden_files/w50/scratch-ru-fanout-a-fix2/` (`render-fix2-2026-w50-ru-es.log`,
  `check-2026-w50-ru-es.log`, `diff-2026-w50-ru-es.json`, `p8-2026-w50-ru-es.json`,
  `freeze-2026-w50-ru-es/` (build-copy removed after verification, see above),
  `edge-2026-w50-ru-es/`, `spill-2026-w50-ru-es/2026-w50-ru-es.json`).
- No git operations in this round (edition dir is untracked; no commit/push).
- No "final" claimed: round 2 independent proofread still required.
