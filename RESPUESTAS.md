# Mis respuestas

Frases cortas. Mejor concreto que largo.

## Parte 1 · La semana que viene (media página como máximo)

Es la tercera vez este mes que el robot se rompe de forma parecida.

**¿Parche rápido o arreglo de fondo? (elige uno):**
Arreglo de fondo.

**Qué harías, en concreto:**
Primeramente pediría a Butaquia una API sencilla para no tener que averiguar qué campos cambia cuándo.
Mientras, aplicaría los siguientes pasos:
1. Parser menos frágil + respaldo con la tabla de sesiones: Usar la librería estándar de Python en lugar de regex manuales. Además leer la tabla <table class="sesiones"> sirve de respaldo si cambian los id del bloque resumen.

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
El propósito del robot es ayudar a calcular el ingreso del periodo. Si ese ingreso es erróneo, no tiene valor.

**Por qué no las otras dos (una línea cada una):**

**Qué has construido y cómo has comprobado que está bien:**

**Si has elegido B: ¿qué significa para ti «lo que cuesta»? (una frase):**

**Qué queda pendiente:**


## Parte 3 · Una idea de producto (5–10 líneas)

**Para quién:**

**Qué problema le resuelve:**

**La versión más pequeña que harías primero:**

**Cómo sabrías que ha funcionado:**


## Notas

**Qué se rompió:**

**Cómo lo comprobaste:**

**Qué harías después:**

**Qué hizo la IA y qué hiciste tú:**

**Algo en lo que la IA se equivocó o que tuviste que corregirle, y cómo te diste cuenta** (si no hubo nada, dilo tal cual):

**Algo que decidiste distinto de lo que te proponía la IA, y por qué** (si no hubo nada, dilo tal cual):

**Cuánto tardaste en cada parte:**

| Parte | Minutos |
|---|---|
| Parte 1 | |
| Parte 2 | |
| Parte 3 | |
| Notas | |
