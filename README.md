# entrenamiento-personalizado

Tu entrenador personal, guardado en archivos de texto. Le cuentas a una IA (Claude o ChatGPT) qué quieres conseguir y de cuánto tiempo dispones, y cada día te prepara la sesión de mañana: una página para el móvil que te guía paso a paso, te explica cómo se hace cada ejercicio, cronometra los descansos y al final te pregunta cómo fue para ajustar la siguiente.

**No necesitas saber nada de entrenamiento.**

## Cómo funciona

```
/alta ─► /test ─► /plan ─► entrenas con la guía ─► /feedback ─┐
           ▲        ▲                                          │
           │        └────────────── cada día ──────────────────┘
           └────────── cada 6–8 semanas
```

| Paso | Qué haces | Qué se guarda |
|---|---|---|
| `/alta` | Respondes unas preguntas: objetivo, tiempo, qué haces ahora, salud y material | `goals.yaml` `athlete.yaml` `material.yaml` |
| `/test` | Haces 3–5 pruebas sencillas para saber desde dónde empiezas | `tests.json` |
| `/plan` | Recibes la sesión de mañana | `plan.yaml` `sessions/AAAA-MM-DD.yaml` |
| `/feedback` | Cuentas cómo fue (1 minuto) | `sessions/AAAA-MM-DD.yaml` |

## Qué necesitas

- **Claude Code** (recomendado): guarda tus datos y prepara las sesiones él solo. Funciona en el ordenador o en [claude.ai/code](https://claude.ai/code). Para comprobar las sesiones y crear las páginas usa Python 3 con PyYAML.
- **O un Proyecto en Claude o ChatGPT** (web o app): funciona igual, pero tú guardas los archivos que te devuelve.

## 1. Descárgalo

- Con git: `git clone <url-de-este-repositorio> entrenamiento-personalizado`
- Sin git: en GitHub, botón **Code → Download ZIP**, y descomprímelo.

Si vas a guardar tu copia en GitHub, que sea un repositorio **privado**: tendrá tus datos de salud.

## 2. Ábrelo con tu IA

**Claude Code**

```bash
cd entrenamiento-personalizado
pip install pyyaml
claude
```

En claude.ai/code, abre una sesión con tu copia del repositorio.

**Claude o ChatGPT (web o app)**

1. Crea un **Proyecto**.
2. Copia el texto de `AGENTS.md` en las instrucciones del proyecto.
3. Sube estos archivos: `goals.yaml`, `athlete.yaml`, `material.yaml`, `tests.json`, `plan.yaml`, la carpeta `coach/` y la carpeta `templates/`.
4. Cuando el coach cambie un archivo, te lo dará completo: guárdalo y vuelve a subirlo para que lo tenga la próxima vez.

## 3. Date de alta · `/alta`

Escribe `/alta` (o "quiero empezar"). Son 5 bloques de preguntas cortas; contesta como hablarías, por texto o por voz:

1. Qué quieres conseguir y para cuándo.
2. Qué días y cuánto tiempo tienes.
3. Qué actividad haces ahora. Es lo más importante: el plan empieza desde ahí.
4. Salud: lesiones, cosas que no quieres hacer y 6 preguntas rápidas. Si respondes que sí a alguna, primero el médico y luego el plan.
5. Dónde entrenas y con qué: casa, gimnasio o parque; mancuernas, bandas, barras o nada.

## 4. Haz los tests · `/test`

El coach elige 3–5 pruebas según tu objetivo, por ejemplo cuántas flexiones haces seguidas o cuánto aguantas en plancha, y te explica cómo hacer cada una. El día del test la guía te pide cada resultado.

Los resultados se guardan en `tests.json`, uno detrás de otro, y se repiten cada 6–8 semanas. Para ver tu progreso, pídeselo al coach ("enséñame mi progreso") o ejecuta:

```bash
python3 scripts/coach.py progress
```

```
Test                   2026-10-04  2026-11-15         Cambio
─────────────────────  ──────────  ──────────  ─────────────
Pulso en reposo (ppm)          62          60    -2 (-3 %) ✓
Dominadas (rep.)                3           5   +2 (+67 %) ✓
Flexiones (rep.)               22          27   +5 (+23 %) ✓
Plancha (s)                    70          95  +25 (+36 %) ✓
```

## 5. Entrena · `/plan`

Cada día, escribe `/plan` (o "¿qué toca mañana?"). El coach prepara la sesión siguiente y comprueba que cabe en tu tiempo, que usa tu material y que no incluye nada que no puedas hacer. Recibes una página para el móvil:

- Pulsa **Empezar** y la página te lleva ejercicio a ejercicio.
- Cada ejercicio trae **Cómo se hace** paso a paso, una versión más fácil por si no te sale y un enlace a vídeos.
- El esfuerzo se explica con palabras: "para cuando sientas que podrías hacer 2 más".
- Pulsa **Hecho** al terminar cada serie y apunta cuántas repeticiones hiciste con **−** y **+**.
- Los descansos cuentan solos. 10 segundos antes de que acaben te avisa **en voz** de lo que viene, por ejemplo: «Prepárate para la siguiente serie: Dominadas, de 3 a 5 repeticiones». Al final suena un pitido en 3-2-1 y vibra. Puedes sumar o quitar 15 segundos, pausar o saltarlos.
- **Sonido no** quita pitidos y voz; el aviso sigue apareciendo en pantalla.
- La pantalla no se apaga mientras entrenas (si tu navegador lo permite).

## 6. Cuéntale cómo fue · `/feedback`

Al terminar, la página te hace 4 preguntas: si la hiciste entera, cuánto te costó, si te dolió algo y lo que quieras contar (también dictado por voz). Pulsa **Copiar resumen**, pégalo en el chat con `/feedback` y la próxima sesión se ajusta a cómo te fue.

## El esfuerzo, del 1 al 10

| Esfuerzo | Cómo se siente | Hablando | En ejercicios de fuerza |
|---|---|---|---|
| 1–2 | Muy fácil | Podrías ir cantando | — |
| 3–4 | Suave | Charlas con frases largas | Te sobran muchas repeticiones |
| 5–6 | Moderado | Hablas con frases cortas | Podrías hacer 4–5 más |
| 7–8 | Duro | Solo te salen unas palabras | Podrías hacer 2–3 más |
| 9 | Muy duro | Casi no puedes hablar | Podrías hacer 1 más |
| 10 | Máximo | Imposible | No sale ni una más |

## Plan automático cada día (opcional)

- **Claude Code en la nube** (claude.ai/code): crea una tarea programada diaria sobre tu repositorio, por ejemplo a las 20:00, con el texto `/plan`. Recibirás el enlace a la sesión.
- **En tu ordenador**, con cron:

  ```cron
  0 20 * * * cd ~/entrenamiento-personalizado && claude -p "/plan" --allowedTools "Read,Write,Edit,Bash(python3 scripts/coach.py:*)"
  ```

## Preguntas frecuentes

**No conozco los ejercicios.** No hace falta: cada uno trae los pasos para hacerlo, el error típico, una versión más fácil y un enlace a vídeos.

**Me duele algo.** Si es leve (hasta 3 de 10) y no va a más, puedes seguir. Si va a más o es fuerte, para, usa la versión más fácil y cuéntalo en `/feedback`. Si es dolor en el pecho, mareo o falta de aire, para y ve al médico.

**Me salté un día.** No pasa nada. No se recupera haciendo dos sesiones juntas: se sigue donde lo dejaste.

**Cambian mis objetivos, mis horarios o mi material.** Escribe `/alta` y dile qué ha cambiado.

**¿Dónde están mis datos?** En los archivos de la raíz: `goals.yaml`, `athlete.yaml`, `material.yaml`, `tests.json`, `plan.yaml` y la carpeta `sessions/`. Son texto: puedes abrirlos y leerlos.

## Ejemplo

`examples/alex/` es un atleta ficticio completo: perfil, dos tests, el bloque actual, una sesión hecha, la sesión de mañana («Barras del parque») y un día de test. Para ver su guía:

```bash
python3 scripts/coach.py render 2026-11-29 --root examples/alex
# abre examples/alex/sessions/2026-11-29.html en el navegador
```

## Estructura

```
AGENTS.md            instrucciones del coach (sirve para cualquier IA)
CLAUDE.md            importa AGENTS.md + notas para Claude Code
goals.yaml           objetivo principal, secundarios, plazo y tiempo
athlete.yaml         actividad actual, experiencia, salud y datos básicos
material.yaml        lugares y material de cada uno
tests.json           tests elegidos, nivel e historial de resultados
plan.yaml            bloque actual y semana tipo
sessions/            una sesión por día: plan + feedback (.yaml) y guía (.html)
coach/               método y flujos: alta, test, plan y feedback
templates/           formato de la sesión y guía HTML
scripts/coach.py     comprobar sesiones, crear la guía y ver el progreso
examples/alex/       atleta de ejemplo
.claude/skills/      comandos /alta /test /plan /feedback
```

`scripts/coach.py check` comprueba antes de entregar una sesión: perfil completo y cribado de salud, día y duración, lugar y material, ejercicios a evitar, que cada ejercicio tenga sus pasos y cuánto hacer, palabras técnicas sin explicar, subidas de peso de más del 10 % y carga semanal. Si hay errores, `render` no crea la página.

## Aviso

Son pautas generales de entrenamiento para adultos; no sustituyen a un médico ni a un profesional del ejercicio. Ante dolor, mareo o cualquier duda de salud, para y consulta.

## Licencia

[MIT](LICENSE)
