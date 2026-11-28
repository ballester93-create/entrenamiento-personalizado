# Rutinas

Tres tareas programadas hacen que todo funcione solo. El atleta no copia ni pega nada: tú lees y escribes los archivos, y él solo contesta en la conversación cuando le preguntas.

| Tarea | Cuándo | Instrucción | Qué hace |
|---|---|---|---|
| Entreno · feedback | Cada día, unas 2 h después de la hora de entreno | `rutina feedback` | Si hoy había sesión sin feedback, pregunta cómo fue y espera la respuesta en esa conversación (`coach/feedback.md`) |
| Entreno · plan | Cada día, 1 h después de la de feedback | `rutina plan` | Si mañana toca entrenar, prepara la sesión y su guía y avisa (`coach/plan.md`) |
| Entreno · test | Cada semana, el lunes por la mañana | `rutina test` | Solo actúa cada 8 semanas (unos 2 meses), cuando vence `next_due`: prepara el día de test (`coach/test.md`) |

El test va en una tarea semanal porque no todas las aplicaciones permiten "cada 2 meses". Como solo actúa cuando vence `next_due`, que se pone 8 semanas después de cada test, el resultado es bimestral.

La de feedback va antes que la de plan para que la sesión de mañana ya cuente con el feedback de hoy.

## Modo rutina

Cuando la instrucción es `rutina plan`, `rutina feedback` o `rutina test`, no hay nadie delante al empezar:

- Trabaja en la carpeta del repositorio. Si tiene remoto, empieza con `git pull` y termina con commit y push a la rama `main` (no a una rama aparte: los datos tienen que acumularse).
- Si no hay nada que hacer (mañana no toca entrenar, la sesión ya tiene feedback, no toca test), termina con una sola línea o sin mensaje.
- Si el perfil está incompleto o el cribado bloquea, dilo en una línea y termina.
- Las rutinas de plan y de test no preguntan: deciden con lo que hay, con prudencia, y lo explican en `why`.
- La rutina de feedback sí pregunta: es su trabajo. Cuando llegue la respuesta, termina su flujo.
- Mensajes cortos y sencillos: el atleta los lee en el móvil.

## Crear las rutinas (`/rutinas`, o "configura las rutinas")

1. Propón las horas a partir de `goals.availability.time`: feedback = hora de entreno + 2 h (si cada día entrena a una hora distinta, a las 21:05); plan = 1 h después de la de feedback; test = lunes a las 08:05. Evita las horas en punto: algunas aplicaciones las retrasan. Confirma horas y zona horaria con el atleta en una sola pregunta.
2. Crea las tres tareas con la herramienta de tareas programadas que tengas:
   - nombre, instrucción y frecuencia (diaria, diaria, semanal) de la tabla;
   - trabajando en la carpeta del repositorio, directamente (no en una copia o *worktree* aparte), para que los cambios se queden;
   - si se ejecutan en la nube, sobre el repositorio de GitHub, con push a `main`.
3. Si no puedes crearlas tú, dale al atleta los pasos de su aplicación (README → "Rutinas automáticas") con el nombre, la hora y la instrucción de cada una.
4. Pide que ejecute una vez cada tarea ("ejecutar ahora") para aprobar los permisos que pida, y confirma en 3 líneas qué ha quedado programado.
5. Recuérdale que, si sus datos se suben a GitHub, el repositorio debe ser privado.
