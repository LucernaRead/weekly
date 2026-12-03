# WEEKLY-KIT — A Lucerna VOL.7 · Fan-out PT, lector ES · 2026-W50

Edición: `2026-w50-pt-es` (lengua meta pt, lengua del lector es).
Semana: lun 2026-12-07 – dom 2026-12-13. VOL.7.
Núcleo: `production/2026-w50/core-pt/` (edición `2026-w50-pt-pt`).
Huella del núcleo (verificada antes del fan-out):
impresión `A-Lucerna-VOL7.pdf` 13.532.846 bytes, sha256
`b3577f8f46e997d11287c471ed8866eede8cbcab5f1bc8892367583489de987e`;
web `2026-w50-pt-pt.web.pdf` 1.045.401 bytes, sha256
`74ae2fd6bc37b03b9c78e4403766ebaf24d56b185ab24cc4b0564f30febcf029`;
texto `2026-w50-pt-pt.text.md` 40.625 bytes, sha256
`be2907ca178ca1509288c3a0444c728547544587fef80b9a174586c42fc49132`.
El texto en lengua meta, las cifras, los hechos y las claves de
respuestas están CONGELADOS desde el núcleo — solo la capa de
explicación se reescribe en español, de forma nativa (nunca traducida
desde el chino simplificado, nunca traducida por máquina).
Construcción: `hidden_files/w50/scratch-pt-fanout-A/` (transform50.py +
tables_es50.py + make_gates50.py + freeze_adjudicate2.py +
export_text50.py, maquinaria del fan-out PT de W49 adaptada para W50).

## Entregables

- PDF de impresión: `A-Lucerna-VOL7.pdf`, 13.533.378 bytes, 8 páginas,
  sha256 `4241cc4d035582039ba450a6e9c35cdd3aeab190fa11bf976abae35a0b704b06`.
- PDF web: `2026-w50-pt-es.web.pdf`, 1.045.946 bytes, 8 páginas,
  47.991 bytes de texto, sha256
  `d0c991e5c3a5eb5cc72f380d17f6ea024722c919b3dc447b21f9867ae5721294`.
- Texto: `2026-w50-pt-es.text.md`, 40.867 bytes, 1037 líneas,
  sha256 `c481cde10bff4860b1ffef75d59109deb418d2dc5d392d47b488d9b06e760df9`.
- Tarjetas: `cards/` pp. 1–8 PNG, 1950×2700.
- ABSTRACT.txt: una línea en español, sin comillas ASCII,
  491 bytes,
  sha256 `1e3faecfc47ad078947dfe9630e149295ec2229fe939e1ad2f58c226ec240b66`.
- Huecos TO-FILL ×7 (12 apariciones: p. 1×2, p. 4×6, p. 5×4) pasados
  sin cambios; la ronda de relleno es el 2026-12-06, no esta tarea.

## Registros de controles

- `run.py`: salida 0, TOTAL 150, por nivel A2 48 / B1 71 / B2 31, por
  página 10/18/18/18/18/18/12/38, por tipo Completa la frase 74 /
  Opción múltiple 49 / Vocabulario 12 / Construcción de frases 7 /
  Verdadero o falso 3 / Reescribe 4 / Escritura 1, texto modelo
  85 palabras, 0 FLOW OVERFLOW. (Ejecutado en una copia scratch del
  código de construcción de la edición; los 8 SVG de la copia son
  byte-idénticos a los SVG de la edición. Un primer intento en el
  directorio de la edición bajo el bloqueo de render fue terminado con
  SIGTERM mientras esperaba el bloqueo; no se escribió nada.)
- `gates.py`: **17/17 PASS**, FAILURES: none (control de citas p. 7:
  las 8 citas cuentan 2×; lemas del glosario conservados en el render:
  0 faltantes; líneas del masthead p. 1 dentro de 1820:
  {330: 1414.7, 372: 941.8}; colisiones en la misma línea base 0;
  línea base máx. de la zona de citas p. 7: 2136.67, fuera del cuadro
  de vista previa).
- `occlusion_audit.py`: autoprueba OK (6 clases plantadas disparadas,
  controles limpios en silencio); **0 marcas** (núcleo 0 marcas;
  NUEVAS vs núcleo 0).
- `p8.py extract --total 150`: conjunto anotado = **150 de 150**.
  `p8.py compare` vs núcleo: **CLEAN**, missing=[] extra=[] keydiff=[].
- `freeze.py baseline` (autorreproducción): **8/8 SVG byte-idénticos**.
- `freeze.py diff` núcleo vs edición: caracteres CJK añadidos 3, todos
  U+3000 (separadores de mobiliario); 362 cadenas latinas añadidas —
  toda la capa de explicación traducida (mobiliario, instrucciones,
  notas, notas de respuestas p. 8). Las cadenas retiradas son esa misma
  capa de explicación en portugués; ninguna cadena congelada del núcleo
  fue retirada.
- Prueba decisiva del congelado PT (`freeze_adjudicate2.py`): 383 cadenas
  congeladas renderizadas en el núcleo; **379 presentes verbatim** en
  los SVG de la edición. Las 4 cadenas ausentes son las cuatro
  invitaciones `E você?`, cada una una pregunta portuguesa congelada
  seguida de una cláusula de instrucción traducida (clave ETVOUS →
  español): la mitad de la pregunta está presente verbatim, solo la
  cola de instrucción se tradujo, exactamente según la regla del
  fan-out.
- Capa de texto impresión/web: 8 páginas cada una, 47.991 bytes de
  texto cada una, texto normalizado (espacios) **byte-idéntico**.
- Fuente mínima de la zona de respuestas p. 8: **9,75pt** (PyMuPDF,
  ambos PDF p. 8; mín. 9,75, máx. 34,5). El mínimo SOP §1.1 es 9,75pt;
  la edición usa el valor mínimo (notas de respuestas de content8.py a
  13 unidades SVG, reducidas de 13,5 en el núcleo, porque las notas
  traducidas son más largas que las portuguesas).
- Revisión visual: las 8 tarjetas vistas (pp. 1–8). Mobiliario en
  español en todo (masthead, pie, línea de página, instrucciones,
  glosario, rincón de lectores, clave de respuestas); texto portugués,
  cifras, hechos y claves sin cambios; imágenes + créditos 5/5; sin
  desbordes, sin solapamientos, sin portugués extraviado en la capa de
  explicación.

## Corrección fix1 (proofread round1, 2026-11-30)

Registro completo: `hidden_files/w50/scratch-pt-es-fix1/FIX1-LOG.md`.
Hallazgos round1: 1 medio (M1) + 2 menores (m1, m2) + errata KIT.
- **M1** — caja P5 «OS JOVENS EM NÚMEROS»: las líneas 2–3 estaban en ES
  por sustitución global de `EX_NOTES` en el fan-out; restauradas a PT
  verbatim del núcleo (`A Unesp tem 65.706 candidatos para 5.850 vagas.`
  / `A CCXP26 foi de quinta, 3, a domingo, 6.`). Notas P8 67/68/82
  siguen en ES, sin cambios.
- **m1** — «Construcción de frases» → **`Construye`** (7 instr: P3 ex.
  44–46, P8 ex. 133–136). La forma larga que pedía el informe
  (`Construye frases con estas palabras`) no pasó oclusión en run 1
  (1 flag LINEX nuevo en P8 ex. 133); se usó la alternativa que el
  propio informe ofrece.
- **m2** — «¿Verdadero o falso?» → **`Responde`** (3 instr: P5 ex. 80–82).
- Re-render run 2 (2026-11-30 21:05–21:06Z; el intento de las 19:22Z quedó
  interrumpido y los PDF eran aún los de run 1): solo p3/p5/p8 cambiaron.
  Puertas re-corridas en run 2: gates.py 17/17 PASS; p8 extract 150/150;
  p8 compare CLEAN; occlusion 0 flags; freeze baseline 8/8; freeze diff
  +362/−365; pdftotext print = web (47.991 B); P8 mín. 9,75pt.
  Adjudicación posicional de congelado: exactamente los 29 fallos
  legítimos pre-fix, 0 regresiones dual-use, 0 fallos nuevos.
  Verificación visual: P5 caja 3 líneas PT; P3 ex. 44–46 y P8 ex. 133–136
  `Construye` sin desborde (ex. 133 con holgura ante la regla G y el chip
  145); P5 ex. 80–82 `Responde` + cola PT `Verdadeiro ou falso?`.
- Erratas KIT corregidas con valores medidos: texto web PDF 47.121 →
  47.991 bytes; `.text.md` 1.038 → 1.037 líneas.
- Pendiente fuera de esta edición: corrección estructural de la
  maquinaria compartida (`transform50.py` paso 7: sustitución posicional
  en vez de global por clave; la exclusión por tabla de traducción de
  `freeze_adjudicate2.py` es circular para literales de doble uso).

## Notas

- El separador p. 8 sigue en PT (`— Página n —`), según el precedente W49.
- El primer render de esta edición chocó con Disk quota exceeded (el
  disco compartido estaba en su cuota de ~105G: el render escribió las
  8 tarjetas pero falló al escribir el PDF de impresión, salida 120);
  el render se repitió tras liberar 74M de antiguo scratch de gel W47
  (`tools/scratch/freeze-core-de-pre` + `freeze-core-de-post`, ambos
  solo reproducciones build-copy + SVG; sus JSON de veredicto se
  conservaron). El segundo intento salió completo.
