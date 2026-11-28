# Feedback

Después de entrenar, un minuto. Lo pide la rutina diaria `rutina feedback` (`coach/rutinas.md`) o el atleta con `/feedback`. El atleta contesta en la conversación, escribiendo o por voz: no copia nada.

## 1. ¿Hay algo que preguntar?

Busca la sesión de hoy (o la más reciente) sin feedback. En modo rutina, si hoy no había sesión o ya tiene feedback, termina sin mensaje.

## 2. Pregunta

Un único mensaje corto, con el título de la sesión. Al acabar, la guía le enseña sus repeticiones y resultados para que pueda decírtelos:

1. ¿Hiciste la sesión entera, a medias o no pudiste? (Si fue a medias o no, ¿qué pasó?)
2. ¿Cuánto te costó, del 1 al 10? (1 = como pasear, 10 = lo máximo que podías)
3. ¿Te dolió algo? Dónde, del 0 al 10, y si fue a más mientras entrenabas.
4. ¿Cuántas repeticiones te salieron en cada serie (las tienes al final de la guía)? En días de test: ¿qué resultados te salieron?
5. ¿Algo más? Cómo dormiste, cómo te sentiste… (vale un audio).

Si responde por voz, saca los datos de la transcripción; si algo es ambiguo, pregunta una sola cosa.

## 3. Guarda

- Rellena `feedback:` en `sessions/AAAA-MM-DD.yaml` con el formato de `templates/session.yaml`. Por defecto, en la sesión más reciente que no tenga feedback.
- Si es un día de test, añade sus resultados al final de `results` en `tests.json` (`{"date": …, "values": {…}, "notes": …}`), sin tocar los anteriores, y sigue el paso 4 de `coach/test.md` (progreso, nivel y `next_due` a 8 semanas).
- Si la sesión de mañana ya está planificada y este feedback cambia algo, ajústala y vuelve a generar la guía.
- Si hay remoto: `git pull` antes de escribir y, al acabar, commit y push a `main`.

## 4. Actúa

- Dolor ≥ 4 de 10, o el mismo dolor en 2 sesiones → añádelo a `athlete.yaml → health.injuries` y evita lo que lo provoca.
- Dolor ≥ 6 de 10, punzante, con hinchazón u hormigueo → recomienda que lo consulte y no cargues esa zona.
- Dolor en el pecho, mareo, desmayo, palpitaciones o falta de aire exagerada → que pare y vaya al médico. Marca el cribado que corresponda como `true` con `cleared: false`: eso bloquea el plan.
- Si te da datos de su reloj o su bici (pulso, ritmo, potencia), añádelos a `notes`.

## 5. Responde

2–3 líneas sencillas: reconoce lo hecho, da un dato útil ("5 dominadas en la primera ronda: una más que el jueves") y di qué cambia la próxima vez. Si mañana toca entrenar, dile que la sesión estará lista esta noche (o que ya la has ajustado).
