# proofread-round1 — 2026-w52-pt-zh-cn (builder self-check, NOT FINAL)

Scope: full Simplified Chinese explanation layer read against core-pt notes/glosses
(map.json 200 entries), all 150 answer notes vs stems/keys (registry diff: page/level/key
identical 150/150), furniture/heads vs core, 8 cards viewed, dates date -d verified.

Findings:
1. FIXED Q112 note: «quando»+将来意义要求虚拟式«começar» → «quando»后表将来，用虚拟式
   «começar» (clunky; core: «quando» + futuro pede o subjuntivo). Re-ran run.py + gates.
2. Checked, kept: Q56 note 55 mil比15 mil多 — stem is "55 mil vagas … do que 15 mil",
   qualifier restored from stem, not an error. Q88 50.063.860分之1 correct.
3. Defect classes checked clean:
   - shorten dropping qualifiers: 预计奖金超过 / 约占 / 许多州 / 免费入场 / 单注（最小注）/
     只在12月工作的临时工 / 400多项 all preserved.
   - pt-family glosses: feriado prolongado 与周末连在一起的长周末; ano letivo 学校的学年度
     (P2+P5); gratuito 免费入场 (gloss + Q31/Q37 notes); aposta simples 单注（最小注）R$ 6,00.
   - cross-edition contamination: no 哈尔滨/冰雪 or other zh-cn-core facts anywhere in
     source/text/ABSTRACT (grep 0); all facts are core-pt's.
   - section heads match core (VIDA/CULTURA/ESPORTE/JOVENS/APROFUNDAMENTO/LÍNGUA/
     AVALIAÇÃO E RESPOSTAS + exercise section heads frozen Portuguese); only furniture,
     bridges, type/instr labels and notes are Simplified Chinese. Residual Página refs are
     frozen core body (P1 contents, P7 quotes).
   - ABSTRACT single line, Simplified Chinese, no ASCII double quotes, VOL.9/150题/A2–B2.
   - TO-FILL exactly 2 (P4), verbatim from core.
4. Cards P1–P8: no overflow/overlap/tofu/footer intrusion; CJK↔Latin junctions clean
   (min CJK→Latin advance 1.000 em); images credited as core.

Verdict: self-check clean after fix 1. Not FINAL — independent proofread still required.
