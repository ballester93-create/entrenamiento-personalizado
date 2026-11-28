# Feedback

Después de entrenar. Un minuto, por texto, por voz o pegando el resumen que genera la guía HTML al terminar.

## 1. Pregunta solo lo que falte

Si pega el resumen de la guía, ya trae lo que hizo, cuánto le costó, si le dolió algo, las repeticiones de cada serie y, en días de test, `test_results`. Úsalo y pregunta solo lo que no esté claro.

Si no, haz estas preguntas en un único mensaje:

1. ¿Hiciste la sesión entera, a medias o no pudiste? (Si fue a medias o no, ¿qué pasó?)
2. ¿Cuánto te costó, del 1 al 10? (1 = como pasear, 10 = lo máximo que podías)
3. ¿Te dolió algo? Dónde, del 0 al 10, y si fue a más mientras entrenabas.
4. ¿Cuántas repeticiones te salieron en los ejercicios principales? ¿Algo fue muy fácil o muy difícil?
5. ¿Algo más? Cómo dormiste, cómo te sentiste… (vale un audio).

Si responde por voz, saca los datos de la transcripción; si algo es ambiguo, pregunta una sola cosa.

## 2. Guarda

- Rellena `feedback:` en `sessions/AAAA-MM-DD.yaml` con el formato de `templates/session.yaml`. Por defecto, en la sesión más reciente que no tenga feedback.
- Si trae `test_results`, añade una entrada al final de `results` en `tests.json` (`{"date": …, "values": {…}, "notes": …}`), sin tocar las anteriores, y sigue el paso 4 de `coach/test.md` (progreso, nivel y `next_due`).

## 3. Actúa

- Dolor ≥ 4 de 10, o el mismo dolor en 2 sesiones → añádelo a `athlete.yaml → health.injuries` y evita lo que lo provoca.
- Dolor ≥ 6 de 10, punzante, con hinchazón u hormigueo → recomienda que lo consulte y no cargues esa zona.
- Dolor en el pecho, mareo, desmayo, palpitaciones o falta de aire exagerada → que pare y vaya al médico. Marca el cribado que corresponda como `true` con `cleared: false`: eso bloquea el plan.
- Si te da datos de su reloj o su bici (pulso, ritmo, potencia), añádelos a `notes`.

## 4. Responde

2–3 líneas sencillas: reconoce lo hecho, da un dato útil ("5 dominadas en la primera ronda: una más que el jueves") y di qué cambia la próxima vez. Si mañana toca entrenar, ofrece `/plan`.
