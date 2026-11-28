# entreno

Un entrenador personal hecho de archivos de texto. Tus datos van en YAML y el método en Markdown, y una IA (Claude, ChatGPT…) planifica cada día la sesión de mañana y aprende de tu feedback.

- **Solo archivos.** Sin app ni servidor. Un script de Python opcional valida la sesión y genera el HTML.
- **Empieza desde donde estás.** El plan parte de lo que haces ahora, no de lo que te gustaría hacer.
- **Primero la salud.** Si el cribado da algún "sí", primero el médico y luego el plan.

## Cómo funciona

```
/alta ─► /test ─► /plan ─► entrenas con el HTML ─► /feedback ─┐
           ▲        ▲                                          │
           │        └────────────── cada día ──────────────────┘
           └────────── cada 6–8 semanas
```

| Comando | Qué hace | Escribe |
|---|---|---|
| `/alta` | Entrevista de 10 min: objetivo, tiempo, actividad actual, salud y material | `goals.yaml` `athlete.yaml` `material.yaml` |
| `/test` | Elige tus tests según tu perfil y objetivo, te guía y fija tu nivel | `tests.yaml` |
| `/plan` | Crea el bloque de 6–8 semanas y la sesión de mañana, validada y en HTML | `plan.yaml` `sessions/AAAA-MM-DD.yaml` |
| `/feedback` | Encuesta de 1 minuto, por texto o por voz | `sessions/AAAA-MM-DD.yaml` |

La sesión en HTML está pensada para el móvil: marcas las series, cuenta los descansos y al terminar genera el feedback (con dictado por voz) para pegarlo en el chat.

## Empezar

### Claude Code

```bash
git clone <url-de-tu-copia> entreno && cd entreno
pip install pyyaml
claude            # y escribe /alta
```

### Claude (web o app) o ChatGPT

1. Crea un **Proyecto**.
2. Pega el contenido de `AGENTS.md` en sus instrucciones.
3. Sube `coach/*.md`, los `.yaml` de la raíz, `templates/session.yaml` y `templates/session.html`.
4. Escribe "alta". Como la app no puede guardar archivos, el coach te devuelve cada YAML actualizado para que lo guardes y lo vuelvas a subir.

### Probar con el atleta de ejemplo

```bash
python3 scripts/coach.py check 2026-11-29 --root examples/ana
python3 scripts/coach.py render 2026-11-29 --root examples/ana   # abre el .html generado
```

## Plan diario automático

- **Claude Code en la nube** (claude.ai/code): crea una tarea programada diaria sobre tu repositorio, por ejemplo a las 20:00, con el prompt `/plan`. Recibes el enlace a la sesión.
- **En tu ordenador**, con cron:

  ```cron
  0 20 * * * cd ~/entreno && claude -p "/plan" --allowedTools "Read,Write,Edit,Bash(python3 scripts/coach.py:*)"
  ```

- **ChatGPT**: una tarea programada en el proyecto con "planifica mi sesión de mañana", si tu plan incluye tareas.

## Validación

`scripts/coach.py check` comprueba la sesión contra tus archivos antes de entregarla:

- perfil completo y cribado respondido (con algún "sí" sin alta médica, no hay plan);
- día disponible y duración dentro de tus minutos;
- lugar y material existentes en `material.yaml`;
- ningún ejercicio de `health.avoid`;
- RPE entre 1 y 10, saltos de carga de más del 10 % y carga semanal de más de 1,3 × la media de las 3 semanas anteriores;
- calentamiento, bloque terminado y test pendiente.

Con errores, `render` no genera el HTML.

## Estructura

```
AGENTS.md            instrucciones del coach (cualquier IA)
CLAUDE.md            importa AGENTS.md + notas para Claude Code
goals.yaml           objetivo principal, secundarios, plazo y tiempo
athlete.yaml         actividad actual, experiencia, salud y datos básicos
material.yaml        lugares y material de cada uno
tests.yaml           batería de tests, resultados y nivel
plan.yaml            bloque actual y semana tipo
sessions/            una sesión por día: plan + feedback (.yaml) y visor (.html)
coach/               método y flujos: alta, test, plan, feedback
templates/           formato de la sesión y visor HTML
scripts/coach.py     validar y generar el HTML
examples/ana/        atleta de ejemplo completo (ficticio)
.claude/skills/      comandos /alta /test /plan /feedback
```

## Privacidad

Tus archivos contienen datos de salud. Si subes tu copia a GitHub, que sea en un repositorio **privado**.

## Aviso

Son pautas generales de entrenamiento para adultos; no sustituyen a un médico ni a un profesional del ejercicio. Ante dolor, mareo o cualquier duda de salud, para y consulta.

## Licencia

[MIT](LICENSE)
