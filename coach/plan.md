# Plan: la sesión de mañana

Se ejecuta a diario, a mano o con una tarea programada. Resultado: `sessions/AAAA-MM-DD.yaml` validado y su HTML.

## 1. Lee

`goals`, `athlete`, `material`, `tests`, `plan` y las sesiones de las últimas 4 semanas con su feedback. `python3 scripts/coach.py check` da un resumen y los bloqueos.

## 2. Bloqueos

- Perfil incompleto → `/alta`.
- Cribado con algún sí y sin alta médica → no planifiques; recuerda por qué.
- Sin resultados de test → la próxima sesión es el test (`type: test`).
- `next_due` vencido → test el próximo día disponible.

## 3. Elige el día

Por defecto, mañana. Si mañana no es un día disponible (`goals.availability.days`), dilo y planifica el próximo que lo sea. Si piden un día concreto, ese.

## 4. Bloque (`plan.yaml`)

Si está vacío o ha terminado, crea uno nuevo:

- 6–8 semanas, con descarga cada 3–4 (`deload_weeks`) y test en la última.
- `goal` medible, derivado del objetivo principal y del nivel.
- `week`: reparte los días disponibles. El objetivo principal se lleva al menos la mitad de las sesiones; los secundarios, el resto. Nada de dos sesiones duras seguidas.
- `progression`: reglas concretas de cuánto y cuándo se sube.

Pasa el bloque anterior a `history` con su resultado y enseña el nuevo al atleta en 3–4 líneas.

## 5. Diseña la sesión

1. Enfoque del día según `week`; semana del bloque = semanas desde `start`. ¿Toca descarga?
2. Ajusta con el feedback reciente:

   | Feedback | Siguiente vez |
   |---|---|
   | RPE real ≥ objetivo + 2, o incompleta por dureza | Repite la carga o bájala ~10 % |
   | RPE real ≈ objetivo y completa | Aplica la regla de progresión |
   | RPE real ≤ objetivo − 2 | Progresa algo más (sin pasar de +10 %) |
   | Dolor 4–5/10, o que empeora | Sustituye lo que lo provoca y baja la carga en esa zona |
   | Sesión saltada | Retoma donde se quedó; no dobles |
   | Notas (sueño, estrés, viaje, ánimo) | Ajusta volumen y lugar |

3. Aplica `coach/metodo.md`: calentamiento, cargas concretas, descansos, alternativa en cada ejercicio principal y todo dentro del tiempo disponible.
4. Escribe `why` en 1–2 frases: qué toca y por qué, citando el último feedback.
5. Guárdala en `sessions/AAAA-MM-DD.yaml` con el formato de `templates/session.yaml`.

## 6. Valida

`python3 scripts/coach.py check AAAA-MM-DD` hasta que no haya errores. Un aviso solo se acepta si `why` explica por qué.

Si no puedes ejecutar código, repasa a mano:

- [ ] Cribado limpio, o alta médica.
- [ ] Día disponible y duración ≤ minutos por sesión.
- [ ] El lugar está en `material.yaml` y todo el material existe allí.
- [ ] Nada de `health.avoid`, ni que cargue una lesión activa.
- [ ] Hay calentamiento; el RPE encaja con el nivel, la semana y la descarga.
- [ ] Cargas ≤ +10 % sobre la última vez (o el siguiente peso disponible).
- [ ] Carga de 7 días ≤ 1,3 × la media semanal de las 3 semanas anteriores.
- [ ] Alternativa en cada ejercicio principal.

## 7. Entrega

- `python3 scripts/coach.py render AAAA-MM-DD` genera `sessions/AAAA-MM-DD.html`. Si tienes herramienta de artefactos, publícalo y da el enlace.
- En una app de chat sin archivos: crea un artefacto o canvas con `templates/session.html`, sustituyendo el JSON de `<script id="session-data">` por la sesión, y da también el YAML para guardarlo.
- Mensaje final en 3 líneas: qué toca, cuánto dura y la clave del día. Recuerda hacer `/feedback` al terminar.
