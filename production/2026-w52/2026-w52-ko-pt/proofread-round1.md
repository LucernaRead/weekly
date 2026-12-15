# Self-proofread round 1 — 2026-w52-ko-pt (takeover builder, NOT FINAL)

Date: 2026-12-14. Scope: SOP + fan-out brief read in full; predecessor
state audited (map.json 240 rows read in full, logs, partial render);
core four SHA verified; edition text.md read in full against core;
all 150 P8 notes checked via map + rendered card; cards p1–p8 viewed
individually; dates verified with date -d; arithmetic rechecked;
mechanical gates re-run personally on final artifacts (see WEEKLY-KIT).

## Takeover state found

Predecessor had applied the translation map, built TOTAL 150, exported
text, run gates (freeze added CJK 133, p8 CLEAN keydiff 137–139,
boxtitle 0, spill 0), rendered cards + print raw, and died during
webpdf (web PDF was still the core copy, print still raw 7.59 MB).
Translation judged trustworthy as a base; 41 strings fixed below
(ko-es/ko-fr defect classes), then full rebuild + re-render.

## Fixes applied (fix1.py, count-verified before write)

1. 연휴 already "fim de semana prolongado" everywhere — kept.
2. 마감: waitlist note "Lista de espera de 25 dez.: prazo final a
   23 dez." → "Lista de espera para 25 dez.: fecha a 23 dez."
   (departure + closing semantics). KTX note gained "desde … antes
   da partida".
3. 의사환자 분율: "Casos suspeitos: 54,1 por cada 1.000" →
   "Taxa de casos suspeitos: 54,1/1.000 doentes em ambulatório"
   (×3); Q90 125,9 gained rate + /1.000; Q96 gained "Taxa de casos
   suspeitos". 접종률 notes gained "Taxa de vacinação" (Q92/Q100).
4. Jisoo Q112 note restored scope: "gala musical de fim de ano"
   (Q74 already correct). An Yu-jin notes romanized, Gayo Daejeon
   and "pelo quinto ano" kept.
5. P3 check box fragment → "Contamos o SBS Gayo Daejeon depois das
   duas noites. Confirme o horário na programação oficial da SBS."
   (×2 occurrences).
6. Scope drops: Q98 "pico anterior" → "pico da época passada";
   연장 전반 already "primeira parte do prolongamento"; 무주덕유산
   "fechado temporariamente" already kept, romanized Muju Deogyusan.
7. Glosses: 진행 apresentação → apresentação do programa; 생방송
   direto → em direto; 열기 animação → entusiasmo; 공개 estreia em
   linha → lançamento; 당부 recomendação → apelo urgente; 챙기다
   preparar → levar consigo; 오래간만 há muito tempo → depois de
   muito tempo. 풍경 paisagem already correct.
8. Untranslated Korean in pt sentences: 팥죽 → papa de feijão
   vermelho (P7 quote, Q138 key, Q12/Q17/Q125 notes, Ha-eun note,
   ABSTRACT); 광주FC quote → "O Gwangju FC ficou na K League 1";
   P4 banner "Desporto de inverno e 광주" → "Desporto de inverno e
   a permanência de Gwangju"; notes romanized Gwangju / Seoul
   E-Land / Idail / Ha-eun; KBS 연예대상 → Prémios de
   Entretenimento da KBS; KBS 가요대축제 → Festival de Música da
   KBS. Work titles and match headwords stay Korean (adjudicated).
9. 새벽 1시 notes ×3 gained "da madrugada" (1h00 da madrugada).
10. "Máximo desde 2020" → "Máximo desde o pico de jan. de 2020"
    (Q110/Q111); ABSTRACT "o máximo em sete anos" → "o valor mais
    alto desde o pico de janeiro de 2020", 광주FC/팥죽 romanized/
    translated there too.
11. Portuguese number format already correct in pt layer
    (1.738 / 54,1 / 68,4%); verified, no change.
12. P2 date box: trial "27 dez., último dia do fim de semana
    prolongado" caused 1 SPILL; reverted to predecessor
    "27 dez., fim do fim de semana prolongado" (0 SPILL).

## Checked clean

- Korean core frozen: freeze diff added Han 0; differing lines are
  explanation layer only; TO-FILL 7 verbatim, Han River market
  오후 1시 (13:00) as core on P2/P3.
- 150 exercises, numbering continuous, keys vs core diff only
  137–139 (pt translation keys); Q140 prompt pt, key Korean.
- P7 quotes 8/8 verbatim (check_core), translations faithful.
- Badge + footer pairing on every page; P1 badge clear of moth.
- Gates: see WEEKLY-KIT (occlusion 0, boxtitle 0, spill 0, p8
  CLEAN, freeze baseline 8/8, pdftotext identical 52,973 B,
  raster diffs ≤0.000278, gap scan 14 legitimate compounds).

Verdict: self-proofread round 1 complete after the fix round above;
NOT FINAL — independent proofread required.
