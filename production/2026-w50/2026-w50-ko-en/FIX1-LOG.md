# FIX1 日志 — 2026-W50 ko-en（round1 修复第 1 轮）

**版本：** 2026-w50-ko-en（韩语 × 英语）· VOL.7 · 刊期 2026-12-07–2026-12-13
**修复员：** fix1 · **日期：** 2026-12-02
**依据：** `proofread-round1.md`（第 1 轮，结论未定稿，2 项轻问题）
**范围：** 只改源码，不渲染。本轮不取渲染锁、不渲染、不重导 `.text.md`、不跑渲染门禁。

## 已修：m1 — 확률 释义统一为 probability（P6 Note 行）

- **位置：** `content56.py:148`（P6 深读版 Note 行）
- **改前：** `전망 = outlook · 정점 = peak · 확률 = chance · 방심하다 = to drop your guard`
- **改后：** `전망 = outlook · 정점 = peak · 확률 = probability · 방심하다 = to drop your guard`
- **依据：** 与 P2 Note 行（`content12.py:176`，`.text.md:189`）`확률 = probability` 统一；同一统计概率语境（기상청 3개월 전망百分比），"probability" 为精确术语。
- **影响：** 仅讲解层一词释义；不影响任何答案（Q799/801/803/1035 均考百分比数字，不考该词释义）；题干、韩语正文、答案键均未动。
- **版式提示：** 原行尾注释记录 "chance" 版 gloss 为 2 行（128pt），"probability" 版为 3 行（158pt）。改回 "probability" 后该 Note 行占高增加约 30pt，P6 版式须在渲染时重新核验溢出/压栏——留待 fix4 同步渲染时一并验证，本轮不渲染、不裁定。
- **校验：** `/home/hatch/workspace/weekly-git/tools/venv/bin/python -m py_compile content56.py` 通过（未 import content*.py）。

## 全版重复词头一致性核对（源码 grep，content*.py）

除 m1 外，其余重复词头均已一致，未动：

| 词头 | 各处释义 | 位置 |
|---|---|---|
| 전망 | outlook ×2 | content12.py:173、content56.py:148 |
| 정점 | peak ×2 | content12.py:176、content56.py:148 |
| 포근하다 | warm, mild ×2 | content12.py:176、content56.py:161 |
| 기준 | standard ×2 | content12.py:173、content56.py:161 |
| 마감 | deadline ×2 | content56.py:38、content56.py:151 |
| 결과 | result ×2 | content34.py:146、content7.py:35 |
| 목표 | target ×2 | content12.py:179、content7.py:51 |
| 예정 | scheduled ×2 | content12.py:44、content7.py:35 |
| 개장 | "opening (for business)" ×1（仅 P2 一处；round1 已裁定与 P1 "opening" 的差异为无害限定词差异） | content12.py:179 |

改后全版 `확률 = probability` ×2（P2 content12.py:176、P6 content56.py:148），0 处残留 "chance"。

## 待 fix4 同步：f1 — 웰리힐리 개장일（P2 正文，核心层错误）

- **位置：** `content12.py:178`（P2 B1 正文），`.text.md:193`
- **现状（本轮未动）：** `웰리힐리는 12월 5일에 문을 열었어요。`
- **应为：** `웰리힐리는 12월 4일에 문을 열었어요。`（웰리힐리파크 2026–27 赛季 12월 4일（周五）开业；12월 5 日为上赛季开业日）
- **原因：** 核心层错误，core-ko fix4 在途；本轮按任务要求不动，待 fix4 同步时一并修。渲染亦随 fix4 后的同步一次做。
- **影响：** 仅此一句正文；无习题考查 웰리힐리，150 题答案键不受影响。

## 未做事项（本轮明确不做）

- 未渲染、未取渲染锁、未重导 `.text.md`、未跑渲染门禁（freeze / p8 / occlusion 均未重跑；PDF、SVG、`.text.md` 仍为 round1 核对时的旧产物，SHA 不变）。
- 未 commit、未 push、未跑 `lint --write`，未碰其他周。
- 未动答案键、题干、韩语正文；未直接 import content*.py。

## 下一步

core-ko fix4 到位后，同步修 f1（content12.py:178 "12월 5일" → "12월 4일"），随后整期重渲染、重导 `.text.md`、重跑全部机械门禁，再由第 2 轮校对员从头做一轮全量校对（含 P6 Note 行改回 3 行后的版式核验）。
