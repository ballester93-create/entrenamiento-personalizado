# Plan: la sesión de mañana

Se ejecuta a diario con la rutina `rutina plan` (`coach/rutinas.md`) o a mano con `/plan`. Resultado: `sessions/AAAA-MM-DD.yaml` validado y su guía HTML paso a paso.

## 1. Lee

`goals`, `athlete`, `material`, `tests.json`, `plan` y las sesiones de las últimas 4 semanas con su feedback. `python3 scripts/coach.py check` da un resumen y los bloqueos.

## 2. Bloqueos

- Perfil incompleto → `/alta`.
- Cribado con algún sí y sin alta médica → no planifiques; recuerda por qué.
- Sin resultados de test → la próxima sesión es el test (`type: test`, ver `coach/test.md`).
- `next_due` vencido → test el próximo día disponible.

## 3. Elige el día

Por defecto, mañana. Si piden un día concreto, ese.

- Si mañana no es un día disponible (`goals.availability.days`): en modo rutina, termina sin hacer nada; a mano, dilo y planifica el próximo día disponible.
- Si la sesión de ese día ya existe (por ejemplo, el test que preparó la rutina de test), no la rehagas: valídala, genera la guía y avisa.
- Si en los 2 días siguientes hay un test, la sesión es suave.

## 4. Bloque (`plan.yaml`)

Si está vacío o ha terminado, crea uno nuevo:

- 8 semanas (unos 2 meses), con semana suave en la 4 (`deload_weeks: [4]`) y test al final, que coincide con `next_due`.
- `goal` medible, derivado del objetivo principal y del nivel.
- `week`: reparte los días disponibles. El objetivo principal se lleva al menos la mitad de las sesiones; los secundarios, el resto. Nada de dos sesiones duras seguidas.
- `progression`: reglas concretas de cuánto y cuándo se sube.

Pasa el bloque anterior a `history` con su resultado y explícale el nuevo en 3–4 líneas sencillas.

## 5. Diseña la sesión

1. Qué toca según `week`; semana del bloque = semanas desde `start`. ¿Es semana suave?
2. Ajusta con el feedback reciente (las repeticiones hechas están en `feedback.exercises`):

   | Feedback | Siguiente vez |
   |---|---|
   | Esfuerzo real ≥ objetivo + 2, o incompleta por dureza | Repite o baja ~10 % |
   | Esfuerzo real ≈ objetivo y completa | Aplica la regla de progresión |
   | Esfuerzo real ≤ objetivo − 2, o repeticiones en el máximo del rango | Progresa algo más (sin pasar de +10 %) |
   | Dolor 4–5 de 10, o que empeora | Cambia lo que lo provoca y baja la carga en esa zona |
   | Sesión saltada | Sigue donde se quedó; no dobles |
   | Notas (sueño, estrés, viaje, ánimo) | Ajusta cantidad y lugar |

3. Escribe cada ejercicio para alguien que nunca lo ha hecho (`coach/metodo.md` → "Cómo hablar al atleta"): nombre sencillo, 2–4 pasos en `how`, error típico en `notes`, versión más fácil en `alt` y su monigote: `figure` (el movimiento más parecido de `python3 scripts/coach.py figures`) y `muscles` (los que trabajan).
4. Aplica el resto de `coach/metodo.md`: calentamiento, cargas concretas, descansos y todo dentro del tiempo disponible.
5. Escribe `why` en 1–2 frases para el atleta: qué toca y por qué, citando su último feedback. Cada bloque puede llevar su propio `why`.
6. Guárdala en `sessions/AAAA-MM-DD.yaml` con el formato de `templates/session.yaml`.

## 6. Valida

`python3 scripts/coach.py check AAAA-MM-DD` hasta que no haya errores. Un aviso solo se acepta si `why` explica por qué; las palabras técnicas se cambian o se explican.

Si no puedes ejecutar código, repasa a mano:

- [ ] Cribado limpio, o alta médica.
- [ ] Día disponible y duración ≤ minutos por sesión.
- [ ] El lugar está en `material.yaml` y todo el material existe allí.
- [ ] Nada de `health.avoid`, ni que cargue una lesión activa.
- [ ] Cada ejercicio tiene pasos (`how`), cuánto hacer (`reps`, `seconds`, `minutes` o `test`), versión más fácil si es exigente y monigote (`figure`, `muscles`).
- [ ] Sin siglas ni jerga, o explicadas entre paréntesis.
- [ ] Hay calentamiento; el esfuerzo encaja con el nivel, la semana y si es semana suave.
- [ ] Pesos ≤ +10 % sobre la última vez (o el siguiente disponible).
- [ ] Carga de 7 días ≤ 1,3 × la media semanal de las 3 semanas anteriores.

## 7. Entrega

- `python3 scripts/coach.py render AAAA-MM-DD` genera `sessions/AAAA-MM-DD.html`, una guía que lleva al atleta paso a paso. Si tienes herramienta de artefactos, publícala y da el enlace.
- Mensaje final en 3 líneas: qué toca, cuánto dura y lo más importante del día. Recuérdale que más tarde le preguntarás cómo fue (rutina de feedback) y que contestará en esa conversación.
- Si hay remoto: commit y push a `main`.
