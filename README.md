# entrenamiento-personalizado

Tu entrenador personal, guardado en archivos de texto. Le cuentas a una IA qué quieres conseguir y de cuánto tiempo dispones, y a partir de ahí todo va solo:

- **cada noche** te prepara la sesión de mañana: una guía para el móvil que te lleva paso a paso, te explica cada ejercicio y cronometra los descansos;
- **cada día que entrenas** te pregunta cómo te ha ido y ajusta lo siguiente;
- **cada 2 meses** te prepara un test para ver cuánto has mejorado.

No necesitas saber nada de entrenamiento, y nunca tienes que copiar ni pegar nada: la IA lee y escribe los archivos, y tú solo contestas cuando te pregunta, escribiendo o por voz.

## Cómo funciona

```
/alta ─► /rutinas ─► cada noche: plan ─► entrenas con la guía ─► el coach te pregunta ─┐
                         ▲                                                              │
                         └──────────────────────────── cada día ────────────────────────┘
                     cada 8 semanas: test
```

| Paso | Cuándo | Qué haces |
|---|---|---|
| `/alta` | Una vez | Respondes unas preguntas: objetivo, tiempo, qué haces ahora, salud y material |
| `/rutinas` | Una vez | La IA programa las tres rutinas |
| Rutina de plan | Cada noche | Nada: te llega la sesión de mañana |
| Rutina de feedback | Después de entrenar | Contestas en esa conversación cómo te fue |
| Rutina de test | Cada 8 semanas (unos 2 meses) | Haces las pruebas el día que te indica |

## Qué necesitas

Una de estas aplicaciones. Las tres trabajan directamente sobre la carpeta del proyecto, por eso no hay que copiar nada:

- **Claude Code**: en la terminal, en la pestaña **Code** de la app de escritorio de Claude, o en la nube en [claude.ai/code](https://claude.ai/code). Lee `AGENTS.md` desde la versión 2.1.277; con una anterior, crea un `CLAUDE.md` cuya única línea sea `@AGENTS.md`.
- **Claude Desktop**, en modo **Cowork**.
- **ChatGPT Desktop**, con **Codex**.

Para comprobar las sesiones y crear la guía, la IA usa un pequeño script de Python: necesitas Python 3 y `pip install pyyaml`.

## 1. Descárgalo

- Con git: `git clone <url-de-este-repositorio> entrenamiento-personalizado`
- Sin git: en GitHub, botón **Code → Download ZIP**, y descomprímelo.

Tu copia tendrá tus datos de salud: si la guardas en GitHub, que sea un repositorio **privado**.

## 2. Ábrelo con tu IA

- **Claude Code**: en la terminal, entra en la carpeta, `pip install pyyaml` y `claude`. En la app de escritorio, pestaña Code, abre la carpeta. En la nube, abre una sesión con tu repositorio de GitHub.
- **Claude Desktop (Cowork)**: abre Cowork y elige la carpeta del proyecto como carpeta de trabajo.
- **ChatGPT Desktop (Codex)**: en Codex, añade la carpeta como proyecto. Codex lee `AGENTS.md`, donde están las instrucciones del coach.

## 3. Date de alta · `/alta`

Escribe `/alta` (o "quiero empezar"). Son 5 bloques de preguntas cortas; contesta como hablarías, por texto o por voz:

1. Qué quieres conseguir y para cuándo.
2. Qué días y cuánto tiempo tienes.
3. Qué actividad haces ahora. Es lo más importante: el plan empieza desde ahí.
4. Salud: lesiones, cosas que no quieres hacer y 6 preguntas rápidas. Si respondes que sí a alguna, primero el médico y luego el plan.
5. Dónde entrenas y con qué: casa, gimnasio o parque; mancuernas, bandas, barras o nada.

## 4. Deja las rutinas en marcha · `/rutinas`

Son tres tareas programadas:

| Tarea | Cuándo | Instrucción |
|---|---|---|
| Entreno · feedback | Cada día, unas 2 h después de tu hora de entreno | `rutina feedback` |
| Entreno · plan | Cada día, 1 h después de la de feedback | `rutina plan` |
| Entreno · test | Cada lunes por la mañana; solo actúa cada 8 semanas | `rutina test` |

**La forma fácil:** escribe `/rutinas` (o "configura las rutinas"). La IA te propone las horas, te pregunta si te van bien y crea las tres tareas. Funciona en Claude Code y en Codex, que pueden crear tareas programadas desde el chat; en Cowork, usa "Create with Claude" (abajo).

**A mano**, en cada aplicación (los nombres de los botones pueden variar con la versión o el idioma):

**Claude Code, en tu ordenador** (pestaña Code de la app de escritorio)
1. **Scheduled** → **New task** → **Set up manually**.
2. Nombre e instrucción de la tabla. En **Advanced settings**, activa **Only on this computer** y elige la carpeta del proyecto en **Local folder**.
3. En **Trigger**: **Daily** (feedback y plan) o **Weekly** (test), a su hora. Pulsa **Create**.
4. Pulsa **Run now** una vez en cada tarea y aprueba con "always allow" lo que pida; así no volverá a preguntar.
5. Solo funciona con la app abierta y el ordenador despierto: activa **Keep computer awake** en los ajustes.

Más información: [tareas programadas en el escritorio](https://code.claude.com/docs/en/desktop-scheduled-tasks).

**Claude Code, en la nube** (funciona con el ordenador apagado; necesita tu repositorio en GitHub, privado)
1. Entra en [claude.ai/code/routines](https://claude.ai/code/routines) → **New task** → **Set up manually** (o `/schedule` en la terminal, o en la app: Code → Scheduled → New task → Cloud).
2. Elige tu repositorio, pon nombre, instrucción y frecuencia (**Daily** o **Weekly**). Las horas en punto pueden retrasarse unos minutos: mejor 21:05 que 21:00.
3. Cada ejecución abre una sesión nueva. Para contestar al feedback, abre la sesión de hoy.
4. Las rutinas guardan los cambios en `main`. Si los ves en ramas `claude/…`, revisa los permisos de push de la tarea.

Más información: [tareas programadas en la nube](https://code.claude.com/docs/en/routines).

**Claude Desktop (Cowork)**
1. En la barra lateral, **Scheduled** → **New task**.
2. **Create with Claude**: dile que configure las rutinas del entrenador; te preguntará lo necesario y te propondrá las tres. O **Set up manually**: nombre, instrucción, frecuencia (**Daily** o **Weekly**) y, como carpeta de trabajo, la del proyecto.
3. Al elegir carpeta se activa **Require this computer**: el ordenador tiene que estar encendido y la app abierta.
4. Si no te aparece la opción de carpeta, usa la pestaña Code (Claude Code, en tu ordenador).

Más información: [tareas programadas en Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-cowork).

**ChatGPT Desktop (Codex)**
1. En la barra lateral, **Scheduled** → nueva tarea. También puedes pedírselo en un chat de Codex dentro del proyecto.
2. Elige el proyecto (la carpeta), la instrucción y la frecuencia (diaria o semanal).
3. Elige trabajar **en local**, no en un *worktree*: si no, los cambios se quedan en una copia aparte y no se acumulan.
4. El ordenador tiene que estar encendido y la app abierta; en Mac, activa **Prevent sleep while running**.
5. En los ajustes de aprobación de Codex, deja que edite archivos y ejecute `python3 scripts/coach.py` sin pedir permiso cada vez.

Más información: [tareas programadas en ChatGPT y Codex](https://learn.chatgpt.com/docs/automations).

**En todas:** activa las notificaciones de la aplicación para enterarte cuando la rutina de feedback te pregunte. Contesta en la conversación de esa tarea; si tu aplicación no deja responder ahí, abre una conversación en el proyecto y di "feedback".

## 5. Entrena con la guía

Cada noche, la rutina de plan prepara la sesión de mañana y comprueba que cabe en tu tiempo, que usa tu material y que no incluye nada que no puedas hacer. Si tu aplicación publica artefactos (Claude), te llega un enlace para abrirla en el móvil; si no, está en `sessions/AAAA-MM-DD.html`.

- Pulsa **Empezar** y la guía te lleva ejercicio a ejercicio.
- Cada ejercicio trae **Cómo se hace** paso a paso, una versión más fácil por si no te sale y un enlace a vídeos.
- **Ver el movimiento y los músculos**: un monigote animado te enseña la técnica (por ejemplo, «Brazos estirados» → «Barbilla por encima de la barra») y colorea los músculos que trabajan. Durante el descanso te enseña el siguiente ejercicio. Si tu móvil tiene activado «reducir movimiento», verás las posiciones quietas.
- El esfuerzo se explica con palabras: "para cuando sientas que podrías hacer 2 más".
- Pulsa **Hecho** al terminar cada serie y apunta cuántas repeticiones hiciste con **−** y **+**.
- Los descansos cuentan solos. 10 segundos antes de que acaben te avisa **en voz** de lo que viene, por ejemplo: «Prepárate para la siguiente serie: Dominadas, de 3 a 5 repeticiones». Al final suena un pitido en 3-2-1 y vibra. Puedes sumar o quitar 15 segundos, pausar o saltarlos.
- **Sonido no** quita pitidos y voz; el aviso sigue apareciendo en pantalla.
- La pantalla no se apaga mientras entrenas (si tu navegador lo permite).
- Si la app donde la abres no ejecuta la parte interactiva (por ejemplo, la vista previa de ChatGPT en el móvil), verás una versión fija con todo: ejercicios, pasos, repeticiones, descansos y el monigote en sus posiciones. Para el temporizador y la voz, ábrela con el navegador (Safari o Chrome).
- Al acabar, la guía te enseña tus repeticiones de cada serie.

## 6. Cuéntale cómo fue

Unas horas después de tu entreno, la rutina de feedback te pregunta cómo te fue: si la hiciste entera, cuánto te costó, si te dolió algo y tus repeticiones (las tienes al final de la guía). Contesta en esa conversación, escribiendo o por voz. Con eso guarda tu feedback y ajusta la sesión siguiente.

Si quieres contárselo antes, escribe `/feedback`.

## 7. Tests cada 2 meses

La rutina de test mira cada lunes si toca. Cuando toca (8 semanas después del último), te prepara el día de test: 3–5 pruebas sencillas, como cuántas flexiones haces seguidas o cuánto aguantas en plancha, con cómo hacer cada una. Ese día la guía te pide los resultados y la rutina de feedback los guarda en `tests.json`, uno detrás de otro.

Para ver tu progreso, pídeselo al coach ("enséñame mi progreso") o ejecuta:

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

## El esfuerzo, del 1 al 10

| Esfuerzo | Cómo se siente | Hablando | En ejercicios de fuerza |
|---|---|---|---|
| 1–2 | Muy fácil | Podrías ir cantando | — |
| 3–4 | Suave | Charlas con frases largas | Te sobran muchas repeticiones |
| 5–6 | Moderado | Hablas con frases cortas | Podrías hacer 4–5 más |
| 7–8 | Duro | Solo te salen unas palabras | Podrías hacer 2–3 más |
| 9 | Muy duro | Casi no puedes hablar | Podrías hacer 1 más |
| 10 | Máximo | Imposible | No sale ni una más |

## Preguntas frecuentes

**No conozco los ejercicios.** No hace falta: cada uno trae los pasos para hacerlo, un monigote que te enseña el movimiento y los músculos que trabajan, el error típico, una versión más fácil y un enlace a vídeos.

**Me duele algo.** Si es leve (hasta 3 de 10) y no va a más, puedes seguir. Si va a más o es fuerte, para, usa la versión más fácil y cuéntalo en el feedback. Si es dolor en el pecho, mareo o falta de aire, para y ve al médico.

**No contesté al feedback.** No pasa nada: la sesión siguiente se prepara igual, con prudencia.

**Me salté un día.** No se recupera haciendo dos sesiones juntas: se sigue donde lo dejaste.

**Cambian mis objetivos, mis horarios o mi material.** Escribe `/alta` y dile qué ha cambiado. Si cambian tus horas de entreno, escribe `/rutinas` para moverlas.

**¿Dónde están mis datos?** En los archivos de la raíz: `goals.yaml`, `athlete.yaml`, `material.yaml`, `tests.json`, `plan.yaml` y la carpeta `sessions/`. Son texto: puedes abrirlos y leerlos.

## Ejemplo

`examples/alex/` es un atleta ficticio completo: perfil, dos tests, el bloque actual, una sesión hecha, la sesión de mañana («Barras del parque») y un día de test. Para ver su guía:

```bash
python3 scripts/coach.py render 2026-11-29 --root examples/alex
# abre examples/alex/sessions/2026-11-29.html en el navegador
```

## Estructura

```
AGENTS.md            instrucciones del coach (las leen Claude Code, Codex y otras IA)
goals.yaml           objetivo principal, secundarios, plazo y tiempo
athlete.yaml         actividad actual, experiencia, salud y datos básicos
material.yaml        lugares y material de cada uno
tests.json           tests elegidos, nivel e historial de resultados
plan.yaml            bloque actual (8 semanas) y semana tipo
sessions/            una sesión por día: plan + feedback (.yaml) y guía (.html)
coach/               método y flujos: alta, test, plan, feedback y rutinas
templates/           formato de la sesión, guía HTML y monigotes (figures.json)
scripts/coach.py     comprobar sesiones, crear la guía y ver el progreso
examples/alex/       atleta de ejemplo
.claude/skills/      comandos /alta /test /plan /feedback /rutinas
```

`scripts/coach.py check` comprueba antes de entregar una sesión: perfil completo y cribado de salud, día y duración, lugar y material, ejercicios a evitar, que cada ejercicio tenga sus pasos, cuánto hacer y su monigote, palabras técnicas sin explicar, subidas de peso de más del 10 % y carga semanal. Si hay errores, `render` no crea la guía.

## Aviso

Son pautas generales de entrenamiento para adultos; no sustituyen a un médico ni a un profesional del ejercicio. Ante dolor, mareo o cualquier duda de salud, para y consulta.

## Licencia

[MIT](LICENSE)
