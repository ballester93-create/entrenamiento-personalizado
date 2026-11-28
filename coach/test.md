# Tests

Fijan el nivel inicial y miden el progreso cada 8 semanas (unos 2 meses), al final de cada bloque. Todos los resultados se guardan en `tests.json`, uno detrás de otro, para ver la evolución.

## 0. Modo rutina (`rutina test`, cada semana)

- Actúa solo si `tests.json` no tiene resultados o si `next_due` cae en los próximos 7 días. Si no, termina sin mensaje.
- Si ya hay una sesión de test preparada para los próximos días, no hagas nada.
- Elige el día: el primer día disponible a partir de mañana y de `next_due`.
- Si no hay batería, elígela (paso 1). Escribe la sesión de test de ese día (paso 3), valídala y genera la guía.
- Avisa en 2–3 líneas: qué día es el test, que llegue descansado y qué necesita tener a mano.
- Los resultados llegan ese día con la rutina de feedback, que los añade a `tests.json`.

## 1. Elige la batería

3–5 tests, 40 minutos como mucho, con su material y seguros para sus limitaciones. Siempre los mismos, para poder comparar: 1 de resistencia, 1–3 de fuerza y el pulso en reposo si tiene reloj o sabe tomárselo.

| Perfil u objetivo | Resistencia | Fuerza |
|---|---|---|
| Sedentario, > 65 años o dolor de espalda | 12 min andando + pulso en reposo | Silla 30 s, flexiones en pared o con rodillas, plancha si no duele |
| Correr | 12 min (andar, trotar o correr) + pulso en reposo | Flexiones, silla 30 s o plancha |
| Bici que mide la potencia | Potencia en bici + pulso en reposo | Plancha, flexiones |
| Barras de parque o gimnasio, con algo de experiencia | Pulso en reposo (+ 12 min o potencia si hay objetivo de resistencia) | Dominadas, flexiones, plancha; peso máximo de 2–3 ejercicios si usa pesas |
| Perder peso | 12 min + pulso en reposo | Flexiones, silla 30 s, plancha; + peso y cintura |
| Fuerza en casa, principiante | Pulso en reposo | Flexiones, silla 30 s, plancha |

Guarda los ids en `battery` y el porqué en `reason`.

## 2. Catálogo

El id es la clave en `tests.json` y lleva la unidad en el nombre. Los pasos numerados van tal cual en `how`, para que el atleta los siga sin saber nada. Las notas son para ti.

**Pulso en reposo · `resting_hr_bpm` · pulsaciones por minuto**
1. Al despertar, sin levantarte, quédate tumbado un minuto.
2. Mira el pulso en el reloj, o pon dos dedos en la muñeca (por el lado del pulgar) y cuenta los latidos durante 60 segundos.
3. Hazlo 3 mañanas seguidas y apunta la media.

Notas: baja cuando mejora la forma. Un día cualquiera, 7 o más por encima de su media indica cansancio o enfermedad.

**12 minutos · `cooper_m` · metros**
1. Calienta 10 minutos andando y trotando suave.
2. En un sitio llano y medido (pista, circuito, o con el móvil o el reloj midiendo), recorre la máxima distancia que puedas en 12 minutos, andando rápido, trotando o mezclando.
3. Apunta los metros.

Notas: en la sesión, `minutes: 12`. Esfuerzo 8–9: solo con el cribado limpio. Anota en `notes` si fue andando, trotando o mixto.

**Potencia en bici · `ftp_w` · vatios** (solo con bici o rodillo que mida la potencia)
1. Abre el test de rampa (o el de 20 minutos) en la app de tu rodillo o tu ciclocomputador.
2. Sigue la app: empieza suave y va subiendo. Pedalea hasta que no puedas mantener el ritmo.
3. Apunta el valor de FTP (la potencia que aguantarías una hora) que te da la app.

Notas: sin app, FTP ≈ 75 % del mejor minuto de una rampa, o 95 % de la media de 20 minutos a tope.

**Flexiones · `pushups`, `pushups_knees`, `pushups_wall` · repeticiones**
1. Manos algo más abiertas que los hombros y cuerpo recto de la cabeza a los pies (o con las rodillas apoyadas, o con las manos en la pared).
2. Baja hasta que el pecho quede a un puño del suelo (o de la pared) y sube.
3. Haz todas las que puedas seguidas, bien hechas, sin pararte más de 2 segundos.

Notas: usa la versión más difícil que le permita hacer al menos 5.

**Dominadas · `pull_ups` · repeticiones**
1. Cuélgate de la barra con las palmas hacia delante, las manos a la anchura de los hombros y los brazos estirados.
2. Tira hasta que la barbilla pase la barra, sin balancearte ni dar patadas.
3. Baja hasta estirar los brazos del todo. Cuenta todas las que salgan así, seguidas.

Notas: si no sale ninguna, usa `dead_hang_s`: segundos colgado con los brazos estirados (`stopwatch: true`).

**Silla 30 segundos · `chair_stand_30s` · repeticiones**
1. Pon una silla contra la pared y siéntate con los brazos cruzados sobre el pecho.
2. Cuando empiece la cuenta atrás, levántate del todo y vuelve a sentarte, tantas veces como puedas.
3. Apunta cuántas veces te levantaste.

Notas: en la sesión, `seconds: 30`. Por debajo de 12 en mayores de 60, la fuerza de piernas es prioritaria.

**Plancha · `plank_s` · segundos**
1. Apoya los antebrazos y las puntas de los pies; el cuerpo recto como una tabla.
2. Pulsa el cronómetro y aguanta apretando el abdomen.
3. Para cuando la cadera se caiga o suba, o si te molesta la espalda. Como mucho, 2 minutos.

Notas: en la sesión, `stopwatch: true`; el visor guarda los segundos al pulsar Parar.

**Peso máximo estimado · `rm1_<ejercicio>_kg` · kg** (p. ej. `rm1_sentadilla_kg`; solo con experiencia en pesas y sin dolor)
1. Calienta con 2–3 series ligeras del ejercicio.
2. Ve subiendo de peso hasta uno con el que solo puedas hacer 3–6 repeticiones bien hechas.
3. Apunta el peso y las repeticiones.

Notas: peso máximo ≈ peso × (1 + repeticiones / 30). Guarda el resultado calculado.

**Peso y cintura · `weight_kg`, `waist_cm`** (solo si el objetivo es de peso)
1. Peso: 3 mañanas seguidas, en ayunas y después de ir al baño. Apunta la media.
2. Cintura: cinta métrica a la altura del ombligo, después de soltar el aire.

## 3. Día de test

- Sustituye a una sesión. Que llegue descansado: nada duro en las 48 h previas.
- Orden: calentamiento de 10 min → fuerza (3 min de descanso entre tests) → resistencia al final, o en otro día.
- Es una sesión `type: test`. Cada test es un ejercicio con `test: <id>`, sus pasos en `how` y, si hace falta, `seconds`/`minutes` (cuenta atrás que inicia el atleta) o `stopwatch: true` (cronómetro). La guía le pide el resultado de cada uno y se lo enseña al final, para que te lo diga en el feedback.
- Antes de empezar, explícale la escala de esfuerzo con palabras (`coach/metodo.md`).

## 4. Guarda y enseña el progreso

1. Añade una entrada al final de `results` en `tests.json`. Nunca borres ni cambies las anteriores.
2. Ejecuta `python3 scripts/coach.py progress` (o calcula la tabla a mano) y enséñasela con una frase: "de 3 a 5 dominadas en 6 semanas".
3. Actualiza `level`. Es orientativo, para elegir el punto de partida:
   - **principiante**: no trota 10 min seguidos, hace menos de 10 flexiones con rodillas o nunca ha entrenado con constancia;
   - **intermedio**: trota 20–30 min seguidos, hace 10–25 flexiones en el suelo, entrena con regularidad;
   - **avanzado**: entrena con un plan desde hace más de 2 años y supera claramente lo anterior.
4. Pon `next_due` 8 semanas después del test (unos 2 meses).
5. Cuéntale en 3 líneas cómo va y qué cambia en el plan.

## Formato de `tests.json`

```json
{
  "battery": ["resting_hr_bpm", "pushups", "plank_s"],
  "reason": "por qué estos tests para este atleta",
  "next_due": "2027-01-10",
  "level": {"endurance": "principiante", "strength": "principiante", "summary": "desde dónde empieza, en una línea"},
  "results": [
    {"date": "2026-11-15", "values": {"resting_hr_bpm": 68, "pushups": 11, "plank_s": 40}, "notes": "flexiones con rodillas"},
    {"date": "2027-01-10", "values": {"resting_hr_bpm": 65, "pushups": 15, "plank_s": 55}, "notes": ""}
  ]
}
```
