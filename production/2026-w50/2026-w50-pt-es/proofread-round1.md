# PROOFREAD — RONDA 1 (independiente) — 2026-W50 pt-es

**Edición:** 2026-W50, semana de 7 a 13 de diciembre de 2026 · **VOL.7** · lengua meta portugués, lengua del lector español
**Calibrador:** independiente (sin relación con la construcción ni con el fan-out) · **Fecha:** 2026-11-30
**Objeto verificado:** print PDF `A-Lucerna-VOL7.pdf` (13.533.562 B, 8 pp., sha256 `8491e8644ef8ccfed208a0e3e9c536e4d98b8d858032d017434554b6d5aa1937`),
web PDF `2026-w50-pt-es.web.pdf` (1.046.131 B, 8 pp., sha256 `7327e5f150b0304344dc7169c19932cae8a96d7a55e87b5b56c031e58dcd16ac`),
8 SVG (`svg/`), 8 cards PNG (`cards/`), `2026-w50-pt-es.text.md` (40.871 B, sha256 `4021d96853d88d21808ccd0ab205239b4da1c69687409a7cc584b86b040a6d4d`),
`ABSTRACT.txt` (491 B, sha256 `1e3faecfc47ad078947dfe9630e149295ec2229fe939e1ad2f58c226ec240b66`).
Los seis SHA-256 / tamaños coinciden con los declarados en el KIT — los ficheros verificados son los finales.
Núcleo de referencia: `production/2026-w50/core-pt/` (print sha256 `b3577f8f46e997d11287c471ed8866eede8cbcab5f1bc8892367583489de987e`,
web sha256 `74ae2fd6bc37b03b9c78e4403766ebaf24d56b185ab24cc4b0564f30febcf029`), con rondas 1 y 2 de calibración independientes ya cerradas (ronda 2: cero hallazgos).
**Método:** lectura integral del texto extraído de los 8 SVG (orden del documento) + `pdftotext` de los dos PDF;
conferencia visual de los 8 cards uno a uno; revisión completa del diff núcleo→edición (`freeze.py diff --json`,
366 cadenas latinas añadidas / 365 retiradas, revisadas una a una); verificación de fechas con `date`
(America/Sao_Paulo); **las 150 respuestas re-derivadas una a una** contra enunciado, texto y tablas, y cada nota
de respuesta en español contrastada con su enunciado y su clave (lección Q75: la comparación mecánica no
detecta una nota que contradiga al enunciado); re-ejecución independiente de las herramientas
(`gates.py`, `p8.py`, `occlusion_audit.py`, `freeze.py`).
**Ningún código de construcción fue alterado** — solo este informe.

## Conclusión

**NO FINALIZADO — 3 problemas (1 medio + 2 menores).**
El constructor debe corregir, re-renderizar la edición y someterla a un nuevo ciclo completo de revisión
(SOP §8.4: cualquier hallazgo → corregir fuente → re-renderizar → nuevo ciclo integral; cero problemas en
un ciclo entero = finalizado). El hallazgo medio (M1) es un defecto del mecanismo de fan-out, no de esta
edición sola: afecta a los 11 fan-outs pt de W50 (verificado en pt-en/pt-fr/pt-de) y la corrección pertenece
a la maquinaria compartida (`scratch-pt-fanout-A/`), con re-render de la familia.

## 1. Verificaciones que pasaron (ciclo integral, ronda 1)

- **Numeración:** 1–150 continua, sin falta ni repetición (`p8.py extract --total 150` = 150/150).
  Distribución: P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 · P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150.
- **Respuestas — 150/150 re-derivadas:** cada clave contrastada con su enunciado (letras y valores) y cada
  nota de P8 en español contrastada con enunciado + clave. **Todas correctas** (detalle en §4). Ninguna nota
  contradice a su enunciado: los enunciados con infinitivo entre paréntesis (16–20, 40–43, 60–64, 76–79,
  93–96, 101–103, 105–107, 109–111) tienen nota con la forma conjugada correcta, nunca con el infinitivo
  como respuesta; las notas de 56–59 repiten la palabra-respuesta en PT (`mais`/`menos`) tal como el
  enunciado; 80–82 conservan el valor `Verdadeiro`/`Falso` en PT con la explicación en español.
- **Texto print = web:** `pdftotext` de los dos PDF idéntico (48.129 bytes cada uno), simple y `-layout`
  (103.707 bytes cada uno, diff 0); capa de texto presente en los dos; web PDF 1.046.131 B < 7 MB; 8 pp.
  en ambos; pie «Página N de 8» en 8/8.
- **P8 fuente mínima:** **9,75 pt** medidos (PyMuPDF, p. 8 de ambos PDF; mín. 9,75, máx. 34,5) — igual al
  mínimo de la concesión SOP §1.1 (≥ 9,75). El KIT declara el mismo valor.
- **Manchete P1:** 34 caracteres sin espacio (≤ 56). **Texto modelo ex. 150:** 85 palabras por el criterio
  declarado en el KIT (sin el guion aislado) — dentro de 80–100.
- **Fechas y días de la semana:** todos conferidos con `date` (America/Sao_Paulo) — 28 nov sáb · 29 nov dom ·
  2 dic mié · 3 dic jue · 5 dic sáb · 6 dic dom · 7 dic lun · 8 dic mar · 9 dic mié · 10 dic jue · 12 dic sáb ·
  13 dic dom · 18 dic vie · 20 dic dom · 21 dic lun · 25 dic vie · 26 dic sáb · 3 ene 2027 dom ·
  26 ene 2027 mar · 27 ene 2027 mié. «Qui 10 — faltam 15 dias para o Natal» ✓ (10 → 25 dic = 15 días).
  Las fechas citadas en las notas en español (11: «el día 20 cae en domingo» ✓; 30: «sábado 5, a las 19:00» ✓;
  118: «domingo 13» ✓; 119: «domingo 6» ✓; 130: «El lunes 7» ✓; 132: «El domingo 13» ✓) coinciden con el calendario.
- **Aritmética del mínimo (P6):** 1.621 × 1,0493 × 1,023 = 1.740,04 → R$ 1.741 ✓; 120/1.621 = 7,40% ✓.
- **TO-FILL (7 ítems A–G, 12 marcadores):** todos presentes **verbatim**, idénticos al núcleo (comparación
  exacta de los 12 marcadores): P1 resultado de la final + resultados de la rodada 38; P4 resultados de la
  rodada 38 + GP de Abu Dhabi + 4 líneas de la tabla; P5 tema de la redacción de la Fuvest + resultado/locales
  de la Unesp + destacados de la CCXP26 + fecha del Spotify Wrapped. Ningún marcador contiene resultado,
  vencedor o fecha pre-escritos. La nota de P4 («esta edição fechou em 30 de novembro…») declara el corte
  con honestidad.
- **Congelado PT (revisión propia del diff, no solo la del constructor):** las 366 cadenas latinas añadidas
  son todas capa de explicación en español (mobiliario, instrucciones, glosarios, notas de respuestas) y las
  365 retiradas son todas la misma capa en portugués — **salvo M1** (2 frases de contenido) y la consigna
  P1 (mobiliario, ver O1). CJK añadido: 3 caracteres, todos U+3000 (separadores de mobiliario). Ninguna
  cadena congelada del núcleo fue retirada fuera de M1; las 4 invitaciones `E você?` siguen la regla
  documentada (pregunta PT verbatim + cola de instrucción traducida).
- **Capa de explicación en español nativo:** instrucciones, glosarios (25 ítems, P2–P6, todos los headwords
  aparecen en el texto), resúmenes P7 y notas de P8 leídos íntegramente — español nativo, sin calcos del
  portugués ni del chino, salvo m1/m2. Términos correctos: «Adviento», «la crasis», «plazas» (vagas
  universitarias), «cuota» (parcela del 13.º), «el 13.º», espacio ante `%` («7,5 %», «14 %»).
- **P7 «FRASES DA SEMANA»:** 8/8 citas literales de los textos de esta edición, con la página correcta;
  glosas en español sin hechos nuevos. **«ERROS COMUNS»:** los 4 ítems dentro de su caja (corrección de la
  ronda 1 del núcleo confirmada en el card P7). **«CARTAS DOS LEITORES»:** ejemplo marcado como no real
  («EXEMPLO DA REDAÇÃO» + nota en español «Ejemplo de la redacción — no es una carta real…»), promesa
  pasada al VOL.8, ninguna carta fabricada.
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
- **`.text.md`:** exportado de la fuente de la edición; el registro final de respuestas (líneas 1023–1037)
  coincide con la clave de P8 en los 150 números; refleja fielmente la edición (incluye las líneas de M1,
  líneas 575–579 — el `.text.md` no añade ningún desvío propio).
- **Sin política internacional; sin aniversario como tema; sin salario mínimo de Portugal.** Niveles
  [A2]/[B1]/[B2] en todos los ejercicios; progresión por página conforme al KIT y al directorio «NESTA
  EDIÇÃO» de P1.
- **8 cards vistos uno a uno:** sin desbordes, solapamientos, líneas finas sobre texto ni títulos huérfanos
  (salvo M1, visible en el card P5). P1: banda de idioma sin huecos; P3: Honthorst sin corte de rostros;
  P6: gráfico de barras proporcional (2027 ligeramente mayor que 2026); P7: cajas ERROS/A PALAVRA/CARTAS
  separadas; P8: imagen + leyenda antes de la regla RESPOSTAS.

## 2. Portones mecánicos (re-ejecución independiente; salidas en `scratch-pt-es-proof1/`)

| Portón | Resultado |
|---|---|
| `gates.py` (edición) | **17/17 PASS** — FAILURES: none (`gates.log`) |
| `tools/p8.py extract --total 150` | **PASS** — noted set 150/150 (`p8-extract.log`) |
| `tools/p8.py compare` (núcleo vs edición) | **CLEAN** — missing=[] extra_count=0 keydiff=[] (`p8-compare.log`) |
| `tools/occlusion_audit.py svg --core svg` | **PASS** — selftest OK (6 clases disparadas, controles limpios), **0 flags**; NEW vs núcleo 0 (`occlusion.log`) |
| `tools/freeze.py baseline` | **PASS** — 8/8 SVG byte-idénticos (`freeze-baseline.log`) |
| `tools/freeze.py diff` (núcleo vs edición) | +366 / −365 cadenas latinas; CJK añadido 3 (todos U+3000); JSON completo en `freeze-diff.json`, listado revisado en `freeze-strings.txt` (`freeze-diff.log`) |
| print vs web `pdftotext` | **48.129 bytes cada uno, diff 0** (simple y `-layout`: 103.707 bytes cada uno, diff 0) |
| P8 fuente mínima (PyMuPDF, ambos PDF p. 8) | **9,75 pt** (≥ 9,75, concesión SOP §1.1) |
| 150 cuestiones | **150/150 verificadas** una a una (enunciado + clave + nota en español) |

## 3. Hallazgos

### MEDIO

**M1 — P5: dos de las tres líneas de la caja «OS JOVENS EM NÚMEROS» están traducidas al español; la caja queda en dos idiomas.**
- Posición: P5, columna derecha, caja «OS JOVENS EM NÚMEROS» (card `p5-jovens.png`, visible a simple vista).
- Texto impreso en la edición:
  - `A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.` (portugués — correcto)
  - `La Unesp tiene 65.706 candidatos para 5.850 plazas.` (español — **no debe estar aquí**)
  - `La CCXP26 fue del jueves 3 al domingo 6.` (español — **no debe estar aquí**)
- Evidencia: el núcleo (`core-pt/svg/p5-jovens.svg`, elementos de texto 93–98) trae las tres líneas en
  portugués; las cajas hermanas de esta misma edición se quedaron en portugués (P1 «A SEMANA EM NÚMEROS»,
  P4 «OS NÚMEROS», P6 «O CAMINHO ATÉ O NÚMERO» / «O QUE OS NÚMEROS DIZEM» / «LER OS NÚMEROS»). La caja
  es contenido del artículo — resume hechos del cuerpo en frases completas en PT — no capa de explicación
  (SOP §3: el núcleo son artículos, títulos y enunciados; la explicación son notas, glosarios,
  instrucciones y notas de respuestas). Si la caja debiera traducirse, las tres líneas estarían en español;
  el reparto 1 PT + 2 ES delata un accidente, no una decisión.
- Causa raíz (verificada en la maquinaria): `tables_es50.py` (`EX_NOTES`, líneas 120–121) contiene
  `"A CCXP26 foi de quinta, 3, a domingo, 6.": "La CCXP26 fue del jueves 3 al domingo 6."` y
  `"A Unesp tem 65.706 candidatos para 5.850 vagas.": "La Unesp tiene 65.706 candidatos para 5.850 plazas."`
  — entradas necesarias para traducir las notas de P8 67 y 82, donde esas mismas frases aparecen como
  cláusulas. `transform50.py`, paso 7 (reemplazo por forma citada en todos los ficheros fuente), las aplicó
  también a la lista `facts` de `content56.py` (líneas 33–36), donde cada frase es una cadena citada
  independiente. La primera línea no tiene entrada en `EX_NOTES` y se quedó en PT. La adjudicación de
  congelado del KIT (`freeze_adjudicate2.py`) excluye del conjunto congelado todo lo que está en las tablas
  de traducción, por lo que su 379/383 no podía detectar estas dos frases — el test es circular para ellas.
- Alcance: el mismo defecto está en los 11 fan-outs pt de W50 (verificado en pt-en, pt-fr y pt-de: la misma
  caja con las mismas dos líneas traducidas). La corrección pertenece a la maquinaria compartida
  (`scratch-pt-fanout-A/`): acotar el reemplazo de `EX_NOTES` al contexto de las notas de P8 (o reponer las
  líneas PT en la caja) y re-renderizar la familia.
- Corrección para esta edición: reponer verbatim del núcleo:
  - `A Unesp tem 65.706 candidatos para 5.850 vagas.`
  - `A CCXP26 foi de quinta, 3, a domingo, 6.`

### MENOR

**m1 — La instrucción «Construa» se renderiza como el sintagma nominal «Construcción de frases» (7 ocurrencias).**
- Posición: P3, ex. 44–46; P8, ex. 133–136. En cada ítem se lee, p. ej.: `133. Construcción de frases — o 13º / cai / na sexta → ___`.
- Evidencia: el núcleo trae el imperativo `Construa`; la edición pone el sustantivo `Construcción de frases`
  repetido como si fuera una instrucción. Se lee como un encabezado, no como una orden, y es inconsistente
  con los imperativos correctos de la misma edición: `Reescribe` (137–140), `Empareja` (25–28, 52–55,
  141–144), `Completa`. (Los títulos de sección `D CONSTRUA AS FRASES` se quedan correctamente en PT por
  ser núcleo congelado; solo la etiqueta por ítem está afectada.)
- Corrección: `Construye frases con estas palabras` (o `Forma frases` / `Construye`).

**m2 — P5, ex. 80–82: «Responda» se sustituye por «¿Verdadero o falso?», duplicando la cola del enunciado.**
- Posición: P5, sección D «VERDADEIRO OU FALSO?». Cada ítem se lee ahora:
  `¿Verdadero o falso? A segunda fase da Fuvest tem dois dias de prova. Verdadeiro ou falso?`
- Evidencia: el núcleo trae `Responda` + enunciado + `Verdadeiro ou falso?` (cola congelada del enunciado).
  La edición pregunta el tipo de cuestión dos veces (etiqueta ES + cola PT) y pierde el imperativo.
- Corrección: `Responde` (mantiene el imperativo) o suprimir la etiqueta por ítem (el título de sección ya
  declara el tipo).

## 4. Respuestas 1–150 — re-derivación independiente (resumen)

Enunciado, clave y nota en español verificados ítem a ítem contra el texto, las tablas y el gráfico.
Claves (todas confirmadas; la comparación mecánica `p8.py compare` CLEAN las iguala a las del núcleo, y la
ronda 2 del núcleo ya las había verificado contra los enunciados):

- P1 (1–10): quarta · 52 · 6 · 2 · 81 · 57 · A · A · A · A
- P2 (11–28): A · B · B · B · A · compara · fecham · recebemos · começa · cai · 18 · 7,5 · 13 · 2027 · a · b · c · d
- P3 (29–46): A · A · A · B · B · árvore · vela · acender · estreia · inventa · Natal · acendeu · abriu · estreou · acendeu · A árvore acendeu no sábado. · A terceira vela é rosa. · O Natal é na sexta, 25 de dezembro.
- P4 (47–64): A · A · A · A · A · b · a · d · c · mais · menos · mais · menos · venceu · marcou · empataram · venceu · terminou
- P5 (65–82): A · B · A · A · B · vestibular · redação · convocados · vagas · chamada · portões · começará · farão · sairá · sairá · Verdadeiro · Falso · Falso
- P6 (83–100): B · B · A · B · B · A · A · A · A · A · prevê · sai · acompanha · decidem · previsão · mínimo · decreto · reajuste
- P7 (101–112): em · na · é · B · venceu · marcou · empataram · B · chegar · ganhar · tiver · B
- P8 (113–150): A · A · B · A · B · A · A · B · A · B · A · B · B · A · B · A · B · C · B · B · A · A · O 13º cai na sexta. · O Palmeiras venceu por 1 a 0. · A árvore tem 57 metros. · A final é no domingo, 6. · O Flamengo foi o campeão brasileiro de 2026. · A árvore vai acender no sábado. · Os jogadores do Palmeiras venceram o Estudiantes. · Em 2027, o mínimo será R$ 1.741. · b · a · c · d · A · A · A · A · A · ✓ (150, abierta)

Puntos delicados verificados explícitamente (lección Q75 — nota vs enunciado):
- 104: enunciado «Nós ___ (comparar)…» (A. compara · B. comparamos · C. comparo) → nota «la forma de «nós» es «comparamos»» ✓ (no hay infinitivo como respuesta).
- 109–111: enunciados «(chegar) / (ganhar) / (ter)» → notas «cuando + futuro de subjuntivo: chegar / si + futuro de subjuntivo: ganhar / quien + futuro de subjuntivo: tiver» ✓.
- 112: «Quando ___ a taça…» (A. levanta · B. levantar · C. levante) → B «levantar», nota ««cuando» + futuro pide el subjuntivo «levantar»» ✓.
- 119: opciones (A. 6 · B. 20) → A; 20 dic 2026 es domingo, par real ✓ (corrección m1 de la ronda 1 del núcleo).
- 82: enunciado «A CCXP26 foi só no sábado, 5.» → Falso; nota «la CCXP26 fue del jueves 3 al domingo 6» ✓ (la nota da el rango correcto, no repite el enunciado falso).
- 91: «Quien gana hasta R$ 5.000 no sufre retención de IR sobre el 13.º, por regla general.» ✓ (R$ 5 mil = R$ 5.000; «en regla» → «por regla general»).
- 128: «Honthorst es el pintor de «A Adoração do Menino» (1619–1620).» ✓ (las fechas vienen de la leyenda de P3).
- 13: «En la segunda cuota se descuentan el INSS y el Impuesto sobre la Renta.» ✓ (la nota 91 usa la abreviatura IR, como el núcleo; la 13 la desarrolla).
- 56–59: notas «81 es más que 74: mais» etc. repiten la palabra-respuesta PT tal como el enunciado `(mais / menos)` ✓.
- 137–140: notas «En el pasado, «é» se convierte en «foi»» / «En el futuro, usa «vai + infinitivo»» / «En el plural, «venceu» se convierte en «venceram»» ✓ coherentes con los enunciados de reescritura.

## 5. Observaciones no bloqueantes (no son hallazgos)

1. **P1, consigna eliminada:** `O JORNAL SEMANAL PARA APRENDER — O BRASIL DE VERDADE, EM PORTUGUÊS, DO BRASIL`
   desaparece; la franja la ocupa la banda de idioma (`TEXTOS EN PORTUGUÉS / EXPLICACIONES EN ESPAÑOL — LA
   EDICIÓN…`). Igual en los 11 fan-outs pt (verificado pt-en/pt-fr/pt-de): tratamiento sistemático del
   mobiliario, no error de pt-es. Sin hueco visual (card P1).
2. **`Nível de leitura`, `TODA SEMANA EM PORTUGUÊS`, `SÉTIMA EDIÇÃO` en PT** — igual en todos los fan-outs
   hermanos; mobiliario. `— Página n —` en P8 en PT — precedente W49, anotado en el KIT.
3. **P8, cabecera de respuestas:** «Una nota breve por respuesta ✓ marca el texto modelo» frente al núcleo
   «Cada questão traz uma nota curta. O ✓ marca a questão aberta.» — ambas describen el mismo ✓ del ítem 150
   (texto modelo de la pregunta abierta); aceptable.
4. **`150. Escritura`:** etiqueta nominal aceptable como nombre de tarea; la instrucción real sigue en PT en
   el enunciado congelado («Escreva 80–100 palavras…»).
5. **Errata del KIT (no bloqueante, no es defecto de la edición):** el KIT declara 47.121 bytes de texto del
   web PDF; medido: 48.129 bytes (`pdftotext` simple; print = web idénticos). El KIT declara 1.038 líneas
   en `.text.md`; medido: 1.037 líneas (40.871 bytes ✓, sha256 ✓). Los hashes y los portones que importan
   (print = web, `p8.py`, `occlusion`, `freeze`) pasan.
6. **P5, caja «O PLANO DA FUVEST» (ítems 1–5) y «E VOCÊ?»** se quedan en PT ✓ (contenido congelado; solo la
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
- Todas las fechas/días de la semana conferidos con `date`; las 150 respuestas re-derivadas; aritmética del
  mínimo y conteo del texto modelo re-calculados; diff núcleo→edición revisado cadena a cadena
  (`freeze-diff.json` / `freeze-strings.txt`).
- Herramientas re-ejecutadas por el revisor (no reutilizada la salida del constructor); salidas en
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-es-proof1/`
  (`gates.log`, `p8-extract.log`, `p8-compare.log`, `occlusion.log`, `freeze-baseline.log`,
  `freeze-diff.log`, `freeze-diff.json`, `freeze-strings.txt`, `print.txt`, `web.txt`, `pg1.txt`–`pg8.txt`,
  `cpg1.txt`–`cpg8.txt`, `core-vs-edition.diff`, `tofill-ed.txt`).
- Recursos: ninguna renderización hecha por el revisor (solo lectura + herramientas); sin uso de la traba de
  renderización. Ningún código de construcción fue alterado.
