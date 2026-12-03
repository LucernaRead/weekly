# PROOFREAD — RONDA 2 (independiente) — 2026-W50 pt-es

**Edición:** 2026-W50, semana de 7 a 13 de diciembre de 2026 · **VOL.7** · lengua meta portugués, lengua del lector español
**Calibrador:** independiente (sin relación con la construcción, con el fan-out ni con fix1) · **Fecha:** 2026-11-30
**Objeto verificado:** print PDF `A-Lucerna-VOL7.pdf` (13.533.378 B, 8 pp., sha256 `4241cc4d035582039ba450a6e9c35cdd3aeab190fa11bf976abae35a0b704b06`),
web PDF `2026-w50-pt-es.web.pdf` (1.045.946 B, 8 pp., sha256 `d0c991e5c3a5eb5cc72f380d17f6ea024722c919b3dc447b21f9867ae5721294`),
8 SVG (`svg/`), 8 cards PNG (`cards/`), `2026-w50-pt-es.text.md` (40.867 B, 1.037 líneas, sha256 `c481cde10bff4860b1ffef75d59109deb418d2dc5d392d47b488d9b06e760df9`),
`ABSTRACT.txt` (491 B, sha256 `1e3faecfc47ad078947dfe9630e149295ec2229fe939e1ad2f58c226ec240b66`).
Los seis valores coinciden con los declarados en el KIT (run 2 de fix1) — los ficheros verificados son los finales tras fix1.
Núcleo de referencia: `production/2026-w50/core-pt/` (print sha256 `b3577f8f46e997d11287c471ed8866eede8cbcab5f1bc8892367583489de987e`,
web sha256 `74ae2fd6bc37b03b9c78e4403766ebaf24d56b185ab24cc4b0564f30febcf029`), con rondas 1 y 2 de calibración independientes ya cerradas (ronda 2: cero hallazgos).
**Método:** verificación previa de cada hallazgo de la ronda 1 contra el producto renderizado (SVG + PDF + cards);
lectura integral del texto extraído de los 8 SVG (orden del documento) + `pdftotext` de los dos PDF;
conferencia visual de los 8 cards uno a uno; revisión del diff núcleo→edición (`freeze.py diff`,
+362/−365 cadenas latinas) con re-auditoría posicional propia del congelado (sin usar la exclusión circular de
`freeze_adjudicate2.py`); verificación de fechas con `date` (America/Sao_Paulo); **las 150 respuestas
re-derivadas una a una** contra enunciado, texto y tablas, y cada nota de respuesta en español contrastada con
su enunciado y su clave (lección Q75: verificación específica de los grupos de huecos verbales, nota vs
enunciado); re-ejecución independiente de las herramientas (`gates.py`, `p8.py`, `occlusion_audit.py`,
`freeze.py`); barrido de desborde de texto (`sweep_text_overflow.py`, reutilizado de `scratch-es-fanout-B/`).
**Ningún código de construcción fue alterado** — solo este informe.

## Conclusión

**FINALIZADO — cero problemas en un ciclo integral completo.**
Los 3 hallazgos de la ronda 1 (M1, m1, m2) están corregidos y verificados en el producto renderizado;
la errata del KIT está corregida con los valores medidos; el ciclo completo (texto, respuestas, hechos,
imágenes, puertas mecánicas, visual) no arroja ningún hallazgo nuevo. La edición puede entregarse.

## 1. Verificación de fix1 (ronda 1 → este ciclo)

### M1 — P5, caja «OS JOVENS EM NÚMEROS»: las 3 líneas en PT ✓
- SVG `p5-jovens.svg` (elementos de texto 94–99, mismo particionado en dos líneas que el núcleo):
  `A Fuvest tem cerca de 31,7 mil / convocados para a 2ª fase.` ·
  `A Unesp tem 65.706 candidatos para / 5.850 vagas.` ·
  `A CCXP26 foi de quinta, 3, a / domingo, 6.` — byte a byte idénticas al núcleo
  (`core-pt/svg/p5-jovens.svg`, mismos elementos 93–98).
- PDF impreso y web: las tres frases en PT presentes (`A Unesp tem 65.706 candidatos para`,
  `A CCXP26 foi de quinta, 3, a`); las versiones ES (`La Unesp tiene…`, `La CCXP26 fue…`)
  aparecen **solo** en las notas de P8 67/68 (ver abajo), 0 ocurrencias en el cuerpo.
- Card P5 visto: caja legible, 3 líneas en PT, sin desborde de la caja ni invasión de la columna vecina.

### m1 — «Construye» (7 instr) ✓
- `Construye` ×7 en SVG y en PDF: P3 ex. 44–46 (×3) + P8 ex. 133–136 (×4).
- Forma larga `Construye frases con estas palabras` ×0; forma anterior `Construcción de frases` ×0
  (SVG, PDF impreso y web). Los títulos de sección `D CONSTRUA AS FRASES` siguen en PT (núcleo congelado).
- Card P3 ex. 44–46 y card P8 ex. 133–136 vistos: `Construye` limpio en los siete, sin desborde a la
  columna siguiente; ex. 133 con holgura clara ante la regla de `G NA BILHETERIA` y el chip B1 de ex. 145
  (el defecto de run 1 — la `s` final tachada/tapada — desaparece). La variante corta es la alternativa
  que el propio informe de ronda 1 ofrecía (`Construye frases con estas palabras` **o** `Forma frases` /
  `Construye`); la forma larga no pasaba oclusión en run 1, así que la elección está justificada y
  documentada en FIX1-LOG.md §1.

### m2 — «Responde» (3 instr) ✓
- `Responde` ×3 en SVG y en PDF (P5 ex. 80–82); `¿Verdadero o falso?` ×0 en toda la edición.
- Card P5 visto: `Responde` en los tres + cola PT `Verdadeiro ou falso?` intacta en cada enunciado;
  cabecera de sección `D VERDADEIRO OU FALSO?` en PT.

### Q67/Q68/Q82 — notas de P8 en español, sin cambios ✓
- P8: `67. A — La Unesp tiene 65.706 candidatos para 5.850 plazas.` ·
  `68. A — La CCXP26 fue del jueves 3 al domingo 6.` ·
  `82. Falso — Falso: la CCXP26 fue del jueves 3 al domingo 6.` — presentes verbatim, 1/1/1.
- La nota del 68 cita la misma frase CCXP26 y sigue la misma regla (nota de respuesta en español, intacta).

### Errata del KIT ✓
- KIT declara ahora texto del web PDF **47.991 bytes** (medido: `pdftotext` print = web = 47.991) y
  `.text.md` **1.037 líneas** (medido: 40.867 B / 1.037 líneas) — ambos coinciden con lo medido en este ciclo.
  Print PDF 13.533.378 B / sha256 `4241cc4d…` y web PDF 1.045.946 B / sha256 `d0c991e5…` coinciden con el KIT.

## 2. Verificaciones que pasaron (ciclo integral, ronda 2)

- **Numeración:** 1–150 continua, sin falta ni repetición (`p8.py extract --total 150` = 150/150).
  Distribución: P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 · P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150.
- **Respuestas — 150/150 re-derivadas:** cada clave contrastada con su enunciado (letras y valores) y cada
  nota de P8 en español contrastada con enunciado + clave. **Todas correctas** (detalle en §4). Ninguna nota
  contradice a su enunciado.
- **Grupos de huecos verbales (lección Q75, verificación específica):** 16–20 (presente: compara/fecham/
  recebemos/começa/cai), 40–43 (pasado: acendeu/abriu/estreou/acendeu), 60–64 (pasado: venceu/marcou/
  empataram/venceu/terminou), 76–79 (futuro: começará/farão/sairá/sairá), 93–96 (presente: prevê/sai/
  acompanha/decidem), 101–103 (em/na/é), 105–107 (pasado: venceu/marcou/empataram), 109–111 (futuro de
  subjuntivo: chegar/ganhar/tiver — las notas dicen explícitamente «futuro de subjuntivo», no presentan el
  infinitivo como respuesta; 111 `tiver` es la forma irregular correcta de `ter`). 104: nota «la forma de
  «nós» es «comparamos»» ✓. 112: B «levantar», nota ««cuando» + futuro pide el subjuntivo «levantar»» ✓.
- **Texto print = web:** `pdftotext` de los dos PDF idéntico (47.991 bytes cada uno), simple y `-layout`
  (103.621 bytes cada uno, diff 0); capa de texto presente en los dos; web PDF 1.045.946 B < 7 MB; 8 pp.
  en ambos; pie «Página N de 8» en 8/8.
- **P8 fuente mínima:** **9,75 pt** medidos (PyMuPDF, p. 8 de ambos PDF; mín. 9,75, máx. 34,5) — igual al
  mínimo de la concesión SOP §1.1 (≥ 9,75). El KIT declara el mismo valor.
- **Manchete P1:** 34 caracteres sin espacio (≤ 56). **Texto modelo ex. 150:** 85 palabras por el criterio
  declarado en el KIT (sin contar el guion aislado «—»; 86 contándolo) — dentro de 80–100, recalculado
  de forma independiente.
- **Fechas y días de la semana:** todos conferidos con `date` (America/Sao_Paulo) — 28 nov sáb · 29 nov dom ·
  30 nov lun · 2 dic mié · 3 dic jue · 5 dic sáb · 6 dic dom · 7 dic lun · 8 dic mar · 9 dic mié · 10 dic jue ·
  12 dic sáb · 13 dic dom · 15 dic mar · 16 dic mié · 17 dic jue · 18 dic vie · 20 dic dom · 21 dic lun ·
  25 dic vie · 26 dic sáb · 3 ene 2027 dom · 6 ene 2027 mié · 26 ene 2027 mar · 27 ene 2027 mié.
  «Qui 10 — faltam 15 dias para o Natal» ✓ (10 → 25 dic = 15 días). Las fechas citadas en las notas en
  español (11: «el día 20 cae en domingo» ✓; 30: «sábado 5, a las 19:00» ✓; 118: «domingo 13» ✓;
  119: «domingo 6» ✓; 130: «El lunes 7» ✓; 132: «El domingo 13» ✓) coinciden con el calendario.
- **Aritmética del mínimo (P6):** 1.621 × 1,0493 × 1,023 = 1.740,04 → R$ 1.741 ✓; 120/1.621 = 7,40% ✓;
  1.741 − 1.621 = 120 ✓.
- **TO-FILL (7 ítems, 12 marcadores):** 12 nodos de texto en los SVG de la edición, multiconjunto
  idéntico verbatim al núcleo (comparación exacta normalizada por espacios); 12 ocurrencias en `.text.md`.
  Ningún marcador contiene resultado, vencedor o fecha pre-escritos. La nota de P4 («esta edição fechou
  em 30 de novembro…») declara el corte con honestidad.
- **Congelado PT (re-auditoría posicional propia, sin la exclusión circular de `freeze_adjudicate2.py`):**
  reutilizado `adjudicate_fix1.py` (supervivencia de fragmentos privados de cada literal BODY del núcleo,
  ≥15 car., por página + chequeo dual-use sobre el freeze diff). Resultado: exactamente los **29 fallos
  legítimos** pre-fix, conjunto **idéntico** al de run 2 de fix1 (`diff adj-run2-sorted.txt
  adj-proof2-sorted.txt` vacío); **0 regresiones dual-use, 0 fallos nuevos**. Las 29 son todas mobiliario
  o capa de explicación (ver FIX1-LOG.md §5). Ninguna cadena congelada del núcleo fue retirada fuera de
  esas 29; las 4 invitaciones `E você?` siguen la regla documentada (pregunta PT verbatim + cola de
  instrucción traducida). CJK añadido: 3 caracteres, todos U+3000 (separadores de mobiliario).
- **Capa de explicación en español nativo:** instrucciones, glosarios (25 ítems, P2–P6, todos los headwords
  aparecen en el texto), resúmenes P7 y notas de P8 leídos íntegramente — español nativo, sin calcos del
  portugués ni del chino. Términos correctos: «Adviento», «la crasis», «plazas» (vagas universitarias),
  «cuota» (parcela del 13.º), «el 13.º», espacio ante `%` («7,5 %», «14 %»).
- **P7 «FRASES DA SEMANA»:** 8/8 citas literales de los textos de esta edición, con la página correcta
  (P1 ×2, P2, P3 ×2, P4, P5, P6); glosas en español sin hechos nuevos. **«ERROS COMUNS»:** los 4 ítems
  dentro de su caja. **«CARTAS DOS LEITORES»:** ejemplo marcado como no real («EXEMPLO DA REDAÇÃO» +
  nota en español «Ejemplo de la redacción — no es una carta real…»), promesa pasada al VOL.8, ninguna
  carta fabricada. **«A PRÓXIMA SEMANA» (VOL.8):** dom 20 · lun 21 (17h50) · mar 15 · mié 16 ·
  jue 17 · sáb 26 · vie 25 — todos los días de la semana conferidos con `date`.
- **Glosarios y ejercicios de enlace:** mapeos 25–28 (a-parcela, b-desconto, c-feriado, d-recesso),
  52–55 (b-rebaixamento, a-rodada, d-piloto, c-taça), 70–75, 97–100, 141–144 correctos. Cuadro P3 en una
  sola línea con las 6 palabras («árvore · vela · acender · estreia · inventa · Natal»; ex. 39 tiene su
  palabra-respuesta en el cuadro) ✓. Títulos de sección con sus ítems en la misma columna (P2 «D AS
  PALAVRAS» + 25–28; P4 «B AS PALAVRAS» + 52–55; P5 «C O FUTURO DO PRESENTE» + 76–79) ✓.
- **Imágenes:** 5/5 PD/CC0 con leyenda y crédito (Mané Garrincha / Luis Dantas; «A Adoração do Menino»,
  Honthorst 1619–1620; biblioteca / Gary Todd CC0; «Os Lusíadas» 1572; Rua 25 de Março, Ferrigno 1894);
  cortes verificados visualmente; P8: imagen + leyenda terminan antes de la regla RESPOSTAS.
- **ABSTRACT.txt:** un párrafo en español, sin comillas ASCII, con los temas reales de la edición (final de
  la Copa Grêmio × Palmeiras dom 6, tetra, rodada 38, Fuvest/Unesp, 2ª parcela del 13.º, árbol de Ibirapuera,
  mínimo previsto R$ 1.741), «150 ejercicios», «niveles A2–B2», «VOL.7». Sin hechos fuera de la edición.
- **`.text.md`:** 40.867 B / 1.037 líneas; el registro final de respuestas (líneas 1022–1037, sección
  «Answers») coincide con la clave de P8 en los 150 números y con mi re-derivación independiente;
  refleja fielmente la edición (líneas 577/579 con las frases PT de M1; 12 marcadores TO-FILL).
- **Barrido de desborde de texto:** `sweep_text_overflow.py` (derecho > 1890 o y > 2690): **0 flags** en los
  8 SVG. Sin política internacional; sin aniversario como tema; sin salario mínimo de Portugal. Niveles
  [A2]/[B1]/[B2] en todos los ejercicios; progresión por página conforme al KIT y al directorio «NESTA
  EDIÇÃO» de P1.
- **8 cards vistos uno a uno:** sin desbordes, solapamientos, líneas finas sobre texto ni títulos huérfanos.
  P1: banda de idioma sin huecos; foto Mané Garrincha con pie completo. P2: cajas VOCÊ SABIA? / E VOCÊ?
  íntegras. P3: Honthorst sin corte de rostros; `Construye` limpio en 44–46. P4: tabla «A SEMANA DO
  FUTEBOL» legible; nota de cierre visible. P5: caja M1 en PT + `Responde` ×3 (ver §1). P6: gráfico de
  barras proporcional (2027 ligeramente mayor que 2026). P7: cajas ERROS/A PALAVRA/CARTAS separadas;
  8 citas con su página. P8: `Construye` ×4 sin invasión de la columna siguiente; imagen + leyenda antes
  de la regla RESPOSTAS; respuestas legibles hasta el nº 150.

## 3. Portones mecánicos (re-ejecución independiente; salidas en `scratch-pt-es-proof2/`)

| Portón | Resultado |
|---|---|
| `gates.py` (edición) | **17/17 PASS** — FAILURES: none (`gates-proof2.log`) |
| `tools/p8.py extract --total 150` | **PASS** — noted set 150/150 (`p8-extract-proof2.json`) |
| `tools/p8.py compare` (núcleo vs edición) | **CLEAN** — missing=[] extra_count=0 keydiff=[] (`p8-compare-proof2.json`) |
| `tools/occlusion_audit.py svg --core svg` | **PASS** — selftest OK (6 clases disparadas, controles limpios), **0 flags**; NEW vs núcleo 0 (`occlusion-proof2.json`) |
| `tools/freeze.py baseline` | **PASS** — 8/8 SVG byte-idénticos (`freeze-baseline-proof2.json`) |
| `tools/freeze.py diff` (núcleo vs edición) | +362 / −365 cadenas latinas; CJK añadido 3 (todos U+3000) (`freeze-diff-proof2.json`) |
| Re-auditoría posicional del congelado (`adjudicate_fix1.py`, sin exclusión circular) | **29 fallos = exactamente los 29 legítimos** pre-fix; 0 regresiones dual-use; 0 nuevos (`adjudicate-proof2.log`, `adj-proof2-sorted.txt`) |
| Barrido de desborde (`sweep_text_overflow.py`) | **0 flags** (`sweep-proof2.log`) |
| print vs web `pdftotext` | **47.991 bytes cada uno, diff 0** (simple y `-layout`: 103.621 bytes cada uno, diff 0) |
| P8 fuente mínima (PyMuPDF, ambos PDF p. 8) | **9,75 pt** (≥ 9,75, concesión SOP §1.1) |
| 150 cuestiones | **150/150 re-derivadas** una a una (enunciado + clave + nota en español) |

## 4. Respuestas 1–150 — re-derivación independiente (resumen)

Enunciado, clave y nota en español verificados ítem a ítem contra el texto, las tablas y el gráfico.
Claves (todas confirmadas; la comparación mecánica `p8.py compare` CLEAN las iguala a las del núcleo, y la
ronda 2 del núcleo ya las había verificado contra los enunciados; el apéndice «Answers» de `.text.md`
coincide con esta lista en los 150 números):

- P1 (1–10): quarta · 52 · 6 · 2 · 81 · 57 · A · A · A · A
- P2 (11–28): A · B · B · B · A · compara · fecham · recebemos · começa · cai · 18 · 7,5 · 13 · 2027 · a · b · c · d
- P3 (29–46): A · A · A · B · B · árvore · vela · acender · estreia · inventa · Natal · acendeu · abriu · estreou · acendeu · A árvore acendeu no sábado. · A terceira vela é rosa. · O Natal é na sexta, 25 de dezembro.
- P4 (47–64): A · A · A · A · A · b · a · d · c · mais · menos · mais · menos · venceu · marcou · empataram · venceu · terminou
- P5 (65–82): A · B · A · A · B · vestibular · redação · convocados · vagas · chamada · portões · começará · farão · sairá · sairá · Verdadeiro · Falso · Falso
- P6 (83–100): B · B · A · B · B · A · A · A · A · A · prevê · sai · acompanha · decidem · previsão · mínimo · decreto · reajuste
- P7 (101–112): em · na · é · B · venceu · marcou · empataram · B · chegar · ganhar · tiver · B
- P8 (113–150): A · A · B · A · B · A · A · B · A · B · A · B · B · A · B · A · B · C · B · B · A · A · O 13º cai na sexta. · O Palmeiras venceu por 1 a 0. · A árvore tem 57 metros. · A final é no domingo, 6. · O Flamengo foi o campeão brasileiro de 2026. · A árvore vai acender no sábado. · Os jogadores do Palmeiras venceram o Estudiantes. · Em 2027, o mínimo será R$ 1.741. · b · a · c · d · A · A · A · A · A · ✓ (150, abierta)

Puntos delicados verificados explícitamente (lección Q75 — nota vs enunciado):
- 76–79: enunciados «(começar) / (fazer) / (sair) / (sair)» en futuro → notas «começará / farão / sairá /
  sairá» ✓ (formas conjugadas, nunca el infinitivo como respuesta).
- 104: enunciado «Nós ___ (comparar)…» (A. compara · B. comparamos · C. comparo) → nota «la forma de «nós» es «comparamos»» ✓.
- 109–111: enunciados «(chegar) / (ganhar) / (ter)» → notas «cuando + futuro de subjuntivo: chegar / si + futuro de subjuntivo: ganar / quien + futuro de subjuntivo: tiver» ✓.
- 112: «Quando ___ a taça…» (A. levanta · B. levantar · C. levante) → B «levantar», nota ««cuando» + futuro pide el subjuntivo «levantar»» ✓.
- 119: opciones (A. 6 · B. 20) → A; 20 dic 2026 es domingo, par real ✓.
- 82: enunciado «A CCXP26 foi só no sábado, 5.» → Falso; nota «la CCXP26 fue del jueves 3 al domingo 6» ✓ (la nota da el rango correcto, no repite el enunciado falso).
- 91: «Quien gana hasta R$ 5.000 no sufre retención de IR sobre el 13.º, por regla general.» ✓ (R$ 5 mil = R$ 5.000; «en regla» → «por regla general»).
- 128: «Honthorst es el pintor de «A Adoração do Menino» (1619–1620).» ✓ (las fechas vienen de la leyenda de P3).
- 13: «En la segunda cuota se descuentan el INSS y el Impuesto sobre la Renta.» ✓ (la nota 91 usa la abreviatura IR, como el núcleo; la 13 la desarrolla).
- 56–59: notas «81 es más que 74: mais» etc. repiten la palabra-respuesta PT tal como el enunciado `(mais / menos)` ✓.
- 137–140: notas «En el pasado, «é» se convierte en «foi»» / «En el futuro, usa «vai + infinitivo»» / «En el plural, «venceu» se convierte en «venceram»» ✓ coherentes con los enunciados de reescritura.
- 64: «Bortoleto ___ (terminar) em 10º no Catar.» → «terminou» ✓ (forma conjugada correcta; el dato «10º no Catar» es del enunciado del núcleo, ya verificado en sus rondas).
- 134: enunciado «o palmeiras / venceu / por 1 a 0» → «O Palmeiras venceu por 1 a 0.» ✓ (mayúscula inicial de frase).

## 5. Observaciones no bloqueantes (no son hallazgos; heredadas de la ronda 1, sin cambio)

1. **P1, consigna eliminada:** `O JORNAL SEMANAL PARA APRENDER — O BRASIL DE VERDADE, EM PORTUGUÊS, DO BRASIL`
   desaparece; la franja la ocupa la banda de idioma (`TEXTOS EN PORTUGUÉS / EXPLICACIONES EN ESPAÑOL — LA
   EDICIÓN…`). Igual en los 11 fan-outs pt: tratamiento sistemático del mobiliario, no error de pt-es. Sin hueco visual (card P1).
2. **`Nível de leitura`, `TODA SEMANA EM PORTUGUÊS`, `SÉTIMA EDIÇÃO` en PT** — igual en todos los fan-outs
   hermanos; mobiliario. `— Página n —` en P8 en PT — precedente W49, anotado en el KIT.
3. **P8, cabecera de respuestas:** «Una nota breve por respuesta ✓ marca el texto modelo» frente al núcleo
   «Cada questão traz uma nota curta. O ✓ marca a questão aberta.» — ambas describen el mismo ✓ del ítem 150
   (texto modelo de la pregunta abierta); aceptable.
4. **`150. Escritura`:** etiqueta nominal aceptable como nombre de tarea; la instrucción real sigue en PT en
   el enunciado congelado («Escreva 80–100 palavras…»).
5. **P5, caja «O PLANO DA FUVEST» (ítems 1–5) y «E VOCÊ?»** se quedan en PT ✓ (contenido congelado; solo la
   cola de instrucción del `E VOCÊ?` se traduce, según la regla documentada).

## 6. No verificado de forma independiente en este ciclo

Por límite de ámbito (los hechos del núcleo ya tienen dos rondas independientes con cero hallazgos en la
segunda): los detalles del filme «Amadeo» (104 min, 2D, sin IA, estreno mundial en Xangai jun 2026, 50ª
Mostra); la programación día a día de la CCXP26; la regla del IR del 13º (hasta R$ 5 mil/mes); las fechas
del INSS; el calendario escolar de SP; los puntos Haas 31 × Audi 29; los partidos «Grêmio × Mirassol» e
«Internacional × Cruzeiro»; el árbol de Villa-Lobos (55 m); los detalles del Natal Iluminado; el solsticio
de verano (lun 21, 17h50). El constructor cita el pool de tendencias para estos ítems. Nada de esto es un
hallazgo — es un límite declarado de esta ronda. Nota: las divergencias externas conocidas (Fuvest 31.681
vs 31.682; Unesp cursos 136 vs 137) están cubiertas por el texto («cerca de 31,7 mil»; nº de cursos omitido).

## Registro de la revisión

- Texto integral extraído de los 8 SVG (orden del documento) y de los 2 PDF y leído en su totalidad; 8 cards
  vistos uno a uno.
- Todas las fechas/días de la semana conferidos con `date` (America/Sao_Paulo); las 150 respuestas
  re-derivadas; aritmética del mínimo y conteo del texto modelo re-calculados; diff núcleo→edición revisado
  con re-auditoría posicional propia (`adjudicate_fix1.py`, 29 fallos legítimos, conjunto idéntico al de run 2).
- Herramientas re-ejecutadas por el revisor (no reutilizada la salida del constructor ni de fix1); salidas en
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-es-proof2/`
  (`gates-proof2.log`, `p8-extract-proof2.json`, `p8-compare-proof2.json`, `occlusion-proof2.json`,
  `freeze-baseline-proof2.json`, `freeze-diff-proof2.json`, `adjudicate-proof2.log`,
  `adj-proof2-sorted.txt`, `sweep-proof2.log`, `print.txt`, `web.txt`, `print-layout.txt`,
  `web-layout.txt`, `p1-capa.txt`–`p8-avaliacao.txt`).
- Recursos: ninguna renderización hecha por el revisor (solo lectura + herramientas); sin uso de la traba de
  renderización. Ningún código de construcción fue alterado.
