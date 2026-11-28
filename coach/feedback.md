# Feedback

Después de entrenar. Un minuto, por texto, por voz o pegando el YAML que genera el visor HTML.

## 1. Pregunta solo lo que falte

Si pega el YAML del visor, úsalo y pregunta solo lo que falte o no esté claro. Si no, haz estas 5 preguntas en un único mensaje:

1. ¿La hiciste? Completa, parcial (¿qué faltó?) o no (¿por qué?).
2. Esfuerzo global, del 1 al 10.
3. ¿Dolor o molestia? Dónde, del 0 al 10, y si empeoró al entrenar.
4. ¿Algo demasiado fácil o difícil? Cargas o repeticiones reales, si cambiaron.
5. ¿Algo más? Sueño, energía, ánimo… (vale un audio).

Si responde por voz, saca los datos de la transcripción; si algo es ambiguo, pregunta una sola cosa.

## 2. Guarda

Rellena `feedback:` en `sessions/AAAA-MM-DD.yaml` con el formato de `templates/session.yaml`. Por defecto, en la sesión más reciente que no tenga feedback.

## 3. Actúa

- Dolor ≥ 4/10, o el mismo dolor en 2 sesiones → añádelo a `athlete.yaml → health.injuries` y evita lo que lo provoca.
- Dolor ≥ 6/10, punzante, con hinchazón u hormigueo → recomienda consultar y no cargues esa zona.
- Dolor en el pecho, mareo, desmayo, palpitaciones o falta de aire desproporcionada → que pare y vaya al médico. Marca el cribado que corresponda como `true` con `cleared: false`: eso bloquea el plan.
- Si hay datos de reloj o app (pulso, ritmo, potencia), añádelos a `notes`.

## 4. Responde

2–3 líneas: reconoce lo hecho, da un dato útil ("RPE 5 con tramos de 2' de trote: vamos bien") y di qué cambia la próxima vez. Si mañana toca entrenar, ofrece `/plan`.
