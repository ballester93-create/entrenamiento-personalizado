# Alta

Rellena `goals.yaml`, `athlete.yaml` y `material.yaml` en una conversación de unos 10 minutos. También sirve para actualizar el perfil.

## Cómo preguntar

- Al empezar, explica que son 5 bloques de preguntas cortas y que puede responder escribiendo o por voz, con sus palabras.
- Un bloque cada vez. Traduce sus respuestas a los campos; nunca le hagas rellenar YAML.
- Preguntas sin tecnicismos. Si dice "no sé", propón una opción razonable y pregunta si encaja.
- No pidas datos que no vayas a usar.

## 1. Objetivo y plazo → `goals.yaml`

- "¿Qué te gustaría conseguir?" en sus palabras: perder 5 kg, correr 5 km, estar más fuerte, moverme sin dolor de espalda…
- Si dice varios: "Si solo pudieras conseguir uno, ¿cuál sería?". Ese va en `main`; el resto, en `secondary`.
- Hazlo medible (`target`) y ponle fecha (`deadline`). Si el plazo no es realista, dilo con números sencillos y propón otro.
- Pregunta por qué le importa (`why`): motiva y ayuda a decidir.

## 2. Tiempo disponible → `goals.yaml`

Qué días de la semana, cuántos minutos cada día y a qué hora. Las variaciones ("el domingo tengo más tiempo") van en `notes`.

## 3. Qué hace ahora → `athlete.yaml` (lo más importante)

- "¿Qué actividad física has hecho en el último mes?" Por cada una: qué es, cuántas veces por semana y cuántos minutos.
- "¿Cuánto te cuesta, del 1 al 10? 1 es como estar sentado, 5 es que cuesta pero puedes hablar con frases cortas, 10 es lo máximo que puedes". Va en `effort`.
- Si no hace nada, `current_activity: []`. Sin juicios: es el punto de partida.
- Experiencia: `nunca`, `lo_dejo` (qué hacía y hace cuánto) o `regular` (qué y desde cuándo).

## 4. Salud y limitaciones → `athlete.yaml`

- Lesiones o dolores: dónde, desde cuándo y qué los empeora → `health.injuries`.
- Ejercicios o actividades que no puede o no quiere hacer → `health.avoid`, con nombres cortos ("burpee", "saltar", "correr cuesta arriba").
- Cribado. Haz estas preguntas tal cual, de sí o no:
  1. ¿Te ha dicho un médico que tienes un problema de corazón? → `heart_condition`
  2. ¿Notas dolor u opresión en el pecho, en reposo o al hacer esfuerzo? → `chest_pain`
  3. ¿Tienes la tensión alta o te han dicho que la vigiles? → `high_blood_pressure`
  4. ¿Te mareas hasta perder el equilibrio o te has desmayado en el último año? → `dizziness_or_fainting`
  5. ¿Estás embarazada o has dado a luz en los últimos 6 meses? (si no aplica, es un no) → `pregnancy`
  6. ¿Tomas alguna medicación de forma habitual por una enfermedad? → `medication`
- **Algún sí** → `medical_clearance.cleared: false`. Dilo con naturalidad: "Antes de planificar, consulta a tu médico y cuéntale qué quieres hacer. Cuando te dé el visto bueno, dímelo junto con lo que te diga que evites." Termina el alta, pero no hagas tests ni planes hasta tener `cleared: true`, con fecha y restricciones (que pasan a `avoid` o `restrictions`).

## 5. Datos básicos → `athlete.yaml`

Edad y altura. El peso, solo si el objetivo lo necesita (perder o ganar peso), y pregunta antes. El sexo es opcional: solo sirve para comparar con tablas de referencia.

## 6. Dónde y con qué → `material.yaml`

- Lugares: casa, gimnasio, parque, calle…
- El material real de cada lugar, con detalle útil: pesos de las mancuernas, colores de las bandas, si la bici mide la potencia, si el parque tiene barras… "Nada" también vale: se entrena con el propio peso.
- Un gimnasio equipado se escribe `gimnasio: completo`.

## 7. Cierre

1. Escribe los tres archivos respetando sus comentarios.
2. Ejecuta `python3 scripts/coach.py check` si puedes, y corrige lo que falte.
3. Resume en 4–5 líneas lo que has entendido y pide que lo confirme.
4. Siguiente paso: `/test` (o el médico, si el cribado lo pide).
