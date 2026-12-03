# Mis respuestas

Frases cortas. Mejor concreto que largo.

## Parte 1 · La semana que viene (media página como máximo)

Es la tercera vez este mes que el robot se rompe de forma parecida.

**¿Parche rápido o arreglo de fondo? (elige uno):**
Arreglo de fondo.

**Qué harías, en concreto:**
Primeramente pediría a Butaquia una API sencilla para no tener que averiguar qué campos cambia cuándo.
Mientras, aplicaría los siguientes pasos:

1. Parser menos frágil + respaldo con la tabla de sesiones: Usar la librería estándar de Python en lugar de regex manuales. Además, leer la tabla de sesiones sirve de respaldo si cambian los identificadores del bloque resumen.
2. Validar los datos antes de guardarlos: comprobar que llegan todos los cines y días con valores válidos. En caso de fallar algo, detener el informe y avisar sin sustituir por datos incompletos.
3. Añadir pruebas y/o alertas: usando formatos que ya fallaron y avisar si una descarga se queda incompleta antes de ser enviada.

**Cuánto tiempo te llevaría:**
Entre 4 y 6 horas. Se podría reducir si el cliente accede a hacer la API.

**¿Merece la pena ese tiempo? (sí o no, y por qué):**
Si, es la tercera vez en un mes que se envia un informe incorrecto al cliente. La propuesta de mejora no solo ayudaría a anticipar estos fallos ayudandonos a recuperar su confianza, sino que no se tardaría mucho en hacerlo.

## Parte 2 · La petición que elegiste

**Elijo (escribe solo una letra: A, B o C):**
A

**Por qué esta (3–5 líneas):**
Elegí A porque hay una discrepancia concreta entre los totales registrados y el cierre de Administración, posiblemente causada por contar reembolsos como ventas como se menciona en el correo. Corregirla evitaría sobrestimar los ingresos y haría que el dato fuera más fiable para la cadena. Además, podemos contrastar el resultado con el cierre que nos enviaron.

**Por qué no las otras dos (una línea cada una):**

- B ya tiene un cálculo del coste del descuento en el informe, por lo que no lo veo tan prioritario.

- C solo mejoraría la presentación; prefiero resolver primero una posible diferencia financiera.

**Qué has construido y cómo has comprobado que está bien:**

-En robot.py sustituí la lectura del bloque resumen por un parser con HTMLParser (_SessionsTableParser y read_session_totals) que lee la tabla de sesiones (class="sesiones") y separa las sesiones con estado realizada de las canceladas y reembolsadas. Si falta la tabla o aparece un formato o estado inesperado, lanza PageError.
-En schema.sql añadí a la tabla sales las columnas refunded_tickets y refunded_eur para guardar las cancelaciones aparte de tickets y total_eur (que pasan a ser netos).
-En report.py (build_report) actualicé tanto la tabla semanal como la del Martes Nimbo para mostrar Ingresos netos y una columna nueva de Devoluciones, más una nota explicativa al pie.

El resultado se comprobó mediante:
-La ejecución python3 run.py (run.py) de principio a fin y comprobación de la descarga de los 10 cines en los 7 días y el informe generado en salida/informe_semanal.txt.
-Comparación cine a cine con el cierre de Administración (correo/2026-11-30_cierre_semanal_cines_nimbo.txt): coinciden las entradas (66.909) y los ingresos netos (511.043,00 €) en los 10 cines.
-Verificación de que las devoluciones (2.185,80 €, repartidas entre Nimbo Puerto 381,60 €, Nimbo Arenal 1.267,60 € y Nimbo Alameda 536,60 €) explican la diferencia frente al total bruto anterior (513.228,80 €).

**Si has elegido B: ¿qué significa para ti «lo que cuesta»? (una frase):**

**Qué queda pendiente:**
La creación de tests unitarios.

## Parte 3 · Una idea de producto (5–10 líneas)

**Para quién:**
Los responsables operativos de cada cine y Dirección.

**Qué problema le resuelve:**
Si un cine sufre un problema técnico, cancela sesiones o cae en ventas respecto a su histórico, no se ve en el informe hasta el lunes a las 10:00.

**La versión más pequeña que harías primero:**
Tras cada ejecución nocturna de download_day, comparar el día de cada cine con el mismo día de la semana anterior y enviar un correo corto solo si las ventas caen más de un porcentaje (p. ej. 30 %) o si hay cancelaciones.

**Cómo sabrías que ha funcionado:**
Cuando salta un aviso, el gerente del cine confirma o actúa ese mismo día (revisando sala/taquilla) en lugar de enterarse el lunes siguiente, reaccionando así a tiempo antes de perder el fin de semana.



## Notas

**Qué se rompió:**
Un fallo impidió la generación del informe, ya que Butaquia había cambiado el idenficiador del total de ventas.

**Cómo lo comprobaste:**
-Viendo el error PageError al ejecutar python3 run.py y revisando el HTML de la web simulada (butaquia_web/server.py) hasta localizar id="recaudacion".
-Añadiendo el respaldo or read_field(page, "recaudacion") (en tu primer commit de Parte 1) y volviendo a ejecutar python3 run.py para confirmar que descargaba los 10 cines los 7 días y generaba salida/informe_semanal.txt.

**Qué harías después:**
-Añadir tests unitarios automáticos para robot.py (casos de HTML con formatos pasados que fallaron, sesiones canceladas sin reembolso o tablas vacías) y validaciones/alertas antes de enviar el informe. 
-Avanzar hacia la petición de una API a Butaquia o implementar la idea de la Parte 3.

**Qué hizo la IA y qué hiciste tú:**
Yo:

- Rastreé, identifiqué y solventé el error en el ejercicio 1 parte 1.
- Comprobé el código generado y redacté las respuestas de la parte 2.
- Ideé la parte 3.

Copilot:

- Ayudó a identificar arreglos para el ejercicio 2 parte 1.
- Complementó la justificación de A en la parte 2.
- Generó el código de la Parte 2.

**Algo en lo que la IA se equivocó o que tuviste que corregirle, y cómo te diste cuenta** (si no hubo nada, dilo tal cual):
Pylance avisaba de un error de tipo en robot.py con el código generado por Copilot en
-classes = dict(attrs).get("class", "").split()
-self.row.append("".join(self.cell).strip())
Se arregló cubriendo todos los casos posibles (que falte el atributo, sea None o sí exista).

**Algo que decidiste distinto de lo que te proponía la IA, y por qué** (si no hubo nada, dilo tal cual):
Para la segunda tarea, decidí modificar el reporte para que muestre también los datos de las entradas canceladas. Copilot sugirió simplemente filtrar las sesiones canceladas.

**Cuánto tardaste en cada parte:**

| Parte | Minutos |
|---|---|
| Parte 1 | 30 |
| Parte 2 | 25 |
| Parte 3 | 10 |
| Notas | 8 |
