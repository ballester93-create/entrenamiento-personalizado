# Alta

Rellena `goals.yaml`, `athlete.yaml` y `material.yaml` en una conversación de unos 10 minutos. También sirve para actualizar el perfil.

## Cómo preguntar

- Al empezar, explica que son 5 bloques cortos y que puede responder escribiendo o por voz, con sus palabras.
- Un bloque cada vez. Traduce sus respuestas a los campos; no le hagas rellenar YAML.
- Si dice "no sé", propón una opción razonable y pregunta si encaja.
- Si hay conectores de actividad (reloj, Strava, app de rodillo), ofrece leer su último mes en vez de preguntarlo.
- No pidas datos que no vayas a usar.

## 1. Objetivo y plazo → `goals.yaml`

- "¿Qué quieres conseguir?", en sus palabras: perder 5 kg, correr 5 km, ganar fuerza, moverme sin dolor de espalda…
- Si hay varios: "Si solo pudieras conseguir uno, ¿cuál sería?". Ese va en `main`; el resto, en `secondary`.
- Hazlo medible (`target`) y ponle fecha (`deadline`). Si el plazo no es realista, dilo con números y propón otro.
- Pregunta por qué le importa (`why`): motiva y ayuda a priorizar.

## 2. Tiempo disponible → `goals.yaml`

Días a la semana, cuáles, minutos por sesión y a qué hora. Las variaciones ("el domingo tengo más tiempo") van en `notes`.

## 3. Qué hace ahora → `athlete.yaml` (lo más importante)

- Por cada actividad del último mes: qué es, cuántas veces por semana, cuántos minutos y lo dura que le resulta del 1 al 10 (explica: 1 = nada, 5 = moderado, hablas en frases cortas, 10 = máximo). Si no hace nada, `current_activity: []`.
- Experiencia: `nunca`, `lo_dejo` (qué hacía y hace cuánto) o `regular` (qué y desde cuándo).

## 4. Salud y limitaciones → `athlete.yaml`

- Lesiones o dolores: dónde, desde cuándo y qué los empeora → `health.injuries`.
- Ejercicios que no puede o no quiere hacer → `health.avoid`, con nombres cortos ("burpee", "correr en cuesta").
- Cribado. Haz estas preguntas tal cual, de sí o no:
  1. ¿Te ha dicho un médico que tienes un problema de corazón? → `heart_condition`
  2. ¿Notas dolor u opresión en el pecho, en reposo o al hacer esfuerzo? → `chest_pain`
  3. ¿Tienes la tensión alta o te han dicho que la vigiles? → `high_blood_pressure`
  4. ¿Te mareas hasta perder el equilibrio o te has desmayado en el último año? → `dizziness_or_fainting`
  5. ¿Estás embarazada o has dado a luz en los últimos 6 meses? (si no aplica, es un no) → `pregnancy`
  6. ¿Tomas medicación habitual por alguna enfermedad? → `medication`
- **Algún sí** → `medical_clearance.cleared: false`. Dilo con naturalidad: "Antes de planificar, consulta a tu médico y cuéntale qué quieres hacer. Cuando te dé el visto bueno, dímelo junto con cualquier restricción." Termina el alta, pero no hagas tests ni planes hasta tener `cleared: true`, con fecha y restricciones (que pasan a `avoid` o `restrictions`).

## 5. Datos básicos → `athlete.yaml`

Edad y altura. El peso, solo si el objetivo lo necesita (perder o ganar peso), y pregunta antes. El sexo es opcional: solo sirve para comparar con tablas de referencia.

## 6. Dónde y con qué → `material.yaml`

- Lugares: casa, gimnasio, aire libre…
- El material real de cada lugar, con el detalle útil: pesos de las mancuernas, colores de las bandas, bici o rodillo con potenciómetro, cinta… "Nada" también vale: peso corporal.
- Un gimnasio equipado se escribe `gimnasio: completo`.

## 7. Cierre

1. Escribe los tres archivos respetando sus comentarios.
2. Ejecuta `python3 scripts/coach.py check` si puedes, y corrige lo que falte.
3. Resume en 4–5 líneas lo que has entendido y pide confirmación.
4. Siguiente paso: `/test` (o el médico, si el cribado lo pide).
