# FIX-LOG — 2026-w51-ko-es (fan-out, self build)

## F1 — after gates round 1 (build1), before build2

Gates round 1 (build1 SVGs): freeze 8/8, p8 CLEAN, occlusion 0 flags,
check_core 0 fails; boxtitle 3 DEFECT + 1 marginal; spill 2 SPILL.
Fixes applied by `fix1.py` (literal, count-verified, 1 occurrence each):

1. P1 box title `숫자로 보는 이번 주　Las cifras de la semana`
   → `숫자로 보는 이번 주　En cifras` (boxtitle over +59.9px).
2. P2 box title `독감 예방 수칙　Cómo prevenir la gripe`
   → `독감 예방 수칙　Prevenir la gripe` (over +12.2px).
3. P6 box title `이번 주의 경제 숫자　Las cifras económicas`
   → `이번 주의 경제 숫자　Economía` (over +47.9px).
4. P5 box title `12월 청년 숫자　La juventud en cifras`
   → `12월 청년 숫자　Juventud en cifras` (marginal over +0.8px).
5. P2 date strip `18 de diciembre: fin de la vista previa de la liquidación`
   → `18 dic.: fin de la vista previa` (spill 8.76px below box).
6. P2 date strip `19 de diciembre: acto del Dongji en Unhyeongung`
   → `19 dic.: acto del Dongji` (spill 8.76px below box).

Rebuilt (build2) and re-gated: boxtitle 0 DEFECT 0 marginal, spill 0 SPILL,
all other gates still green. No other fixes were needed.
