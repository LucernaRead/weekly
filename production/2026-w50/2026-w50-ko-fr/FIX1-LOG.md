# ko-fr fix1 日志 — round1 三项轻问题修复（只改源码，未渲染）

- 版：`2026-w50-ko-fr`（W50，刊期 2026-12-07–2026-12-13，VOL.7）
- 依据：版目录内 `proofread-round1.md`（round1 结论：非定稿，3 项轻问题，全在法语讲解层）
- 日期：2026-12-02
- 范围：只改以下三项。未动答案键、题干、韩语正文，未动 `content12.py:178` 的 P2 核心句（fix4 的活）。
  未动观察项 Q77「44 numéros」（round1 曰不改亦可）。
- **未渲染**：本轮未取渲染锁、未渲染、未重导 `.text.md`、未跑渲染门禁；
  `registry.json`、SVG、PDF、`.text.md` 仍为 fix1 前状态，渲染待 core-ko fix4 完成后同步一次做，
  届时须重跑 p8 compare 与一轮全量校对（SOP §8 第 4 条）。

## R1-1 — P8 答案注 Q89、Q115 补「异议审议」限定词

核心中文注核对（`production/2026-w50/core-ko/`，逐字）：
- Q89：`韩史考试异议审议结果12月7日16点公布`（core-ko/content56.py:230）
- Q115：`韩史考试异议审议结果12月7日公布`（core-ko/content8.py:20）

改动（只改注字段，键与题干不动）：
- `content56.py:230`（P6 练习 B，Q89）：
  - 改前：`Résultats de l'examen du HanNeungGeom, 7 déc., 16 h`
  - 改后：`Résultat de l'examen des recours du HanNeungGeom, 7 déc., 16 h`
- `content8.py:20`（P8 练习 A，Q115）：
  - 改前：`Résultats de l'examen du HanNeungGeom le 7 décembre`
  - 改后：`Résultat de l'examen des recours du HanNeungGeom le 7 décembre`

注：Q122 注 `Résultats du HanNeungGeom à 10 h`（12-11 考试结果本身）未动，现与 Q89/Q115 可区分。

## R1-2 — P8 答案注 Q84 译法收紧

核心中文注核对：`12月气温与平年相似概率40%`（core-ko/content56.py:218）。

改动：
- `content56.py:218`（P6 练习 A，Q84）：
  - 改前：`Décembre comme d'habitude : 40 %`
  - 改后：`Décembre proche de la normale : 40 %`
- 与同表 Q83/Q93/Q127 的 `que la normale` 平行写法一致；键（A）与题干未动。

## R1-3 — 家具串统一为「Réponses page 8」

改动（只改家具串，5 处；P1 现状 `Réponses page 8` 未动）：
- `content12.py:249`（P2 练习栏头）：`Réponses p. 8　Les niveaux peuvent se mélanger ; cherchez par numéro` → `Réponses page 8　Les niveaux peuvent se mélanger ; cherchez par numéro`
- `content34.py:73`（P3 练习栏头）：同上
- `content34.py:191`（P4 练习栏头）：同上
- `content56.py:85`（P5 练习栏头）：同上
- `content56.py:212`（P6 练习栏头）：同上
- 对照：`content12.py:148`（P1）仍为 `Réponses page 8`；全版 grep 验证 `Réponses p. 8` 残留 0 处，`Réponses page 8` 共 6 处（P1 栏头 1 + P2–P6 栏头 5）。

## KIT 更新

- `WEEKLY-KIT.md` §5：freeze baseline HOLD 一条已改写为 PASS——round1 实测核心 freeze 8/8
  （p1 `d7c3ebae7692a8e4`、p2 `830ca6161c8882fb`、p3 `b127f11d00e3920c`、p4 `3aa7183d59499cad`、
  p5 `445df5a4b2cf11a4`、p6 `05781b04ec44fe3c`、p7 `99fa7dfb81ec5923`、p8 `8ff9957e4ca0e7eb`）；
  核心 SVG 8 个文件 mtime 实测均为 2026-12-02 10:02–10:04（整期重渲染），P5/P6 已恢复连续编号。
  §5 构建记录行末的旧 HOLD 引用同步改为作废说明。

## 校验

- 四个改动文件 `py_compile` 通过（`content12.py`、`content34.py`、`content56.py`、`content8.py`；
  仅语法校验，未 import content 模块，未触 SVG）。
- 全版 grep：旧串 `comme d'habitude`、`Résultats de l'examen du HanNeungGeom`、`Réponses p. 8` 残留 0 处。
- 未 commit、未 push、未跑 lint --write、未碰其他周、未动核心版源码。

## 待 fix4 后同步（非本轮）

1. 整期重渲染（取渲染锁）+ 重导 `.text.md` + 刷新 `registry.json`。
2. 重跑 p8 compare、freeze diff、occlusion 等门禁。
3. 再派一轮全量校对，零问题才算定稿。
