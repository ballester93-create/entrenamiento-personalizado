# Tests

Fijan el nivel inicial y miden el progreso cada 6–8 semanas, al final de cada bloque. Los resultados van a `tests.yaml`.

## 1. Elige la batería

3–5 tests, 40 minutos como mucho, con el material que tiene y seguros para sus limitaciones. Siempre los mismos en cada repetición, para poder comparar: 1 de resistencia, 1–3 de fuerza y el pulso en reposo si puede tomárselo.

| Perfil u objetivo | Resistencia | Fuerza |
|---|---|---|
| Sedentario, > 65 años o dolor de espalda | 12 min andando + pulso en reposo | Silla 30 s, flexiones en pared o con rodillas, plancha si no duele |
| Correr | 12 min (andar, trotar o correr) + pulso en reposo | Flexiones, silla 30 s o plancha |
| Ciclismo con potenciómetro o rodillo | FTP + pulso en reposo | Plancha, flexiones |
| Fuerza en gimnasio, con ≥ 6 meses de experiencia | Pulso en reposo (+ 12 min si hay objetivo aeróbico) | 1RM estimado de 2–3 básicos + flexiones |
| Perder peso | 12 min + pulso en reposo | Flexiones, silla 30 s, plancha; + peso y cintura |
| Fuerza en casa, principiante | Pulso en reposo | Flexiones, silla 30 s, plancha |

Explica en `battery.reason` por qué esta batería y no otra.

## 2. Protocolos

El id de cada test es la clave en `tests.yaml` y lleva la unidad en el nombre.

**Pulso en reposo · `resting_hr_bpm`**
Al despertar, tumbado y antes de levantarse: 60 s con reloj o contando en la muñeca. Media de 3 mañanas. Sirve para ver la tendencia (baja al mejorar la forma) y como alerta diaria: ≥ 7 ppm sobre su media indica fatiga o enfermedad.

**12 minutos · `cooper_m`**
Calentar 10'. Recorrer la máxima distancia posible en 12' en llano (pista, circuito medido o GPS). Andando, a paso rápido sin correr. Anota en `notes` si fue andando, trotando o mixto. Si corre: VO₂máx estimado ≈ (metros − 504,9) / 44,73. Es un esfuerzo de RPE 8–9: solo con el cribado limpio.

**FTP · `ftp_w`**
En bici o rodillo con potencia, y con experiencia pedaleando. Test de rampa (FTP ≈ 75 % del mejor minuto) o 20' a tope tras calentar (FTP ≈ 95 % de la potencia media). Si la app lo calcula, usa su valor.

**Flexiones · `pushups`, `pushups_knees`, `pushups_wall`**
Máximo de repeticiones seguidas con buena técnica: cuerpo recto, pecho a un puño del suelo (o de la pared) y sin pausas de más de 2 s. Usa la variante más difícil que le permita hacer al menos 5.

**Silla 30 s · `chair_stand_30s`**
Silla de unos 43 cm contra la pared y brazos cruzados sobre el pecho. Levantarse del todo y sentarse el máximo de veces en 30 s. Por debajo de 12 en mayores de 60, la fuerza de piernas es prioritaria.

**Plancha · `plank_s`**
Sobre antebrazos, segundos hasta perder la línea (la cadera cae o sube). Parar si molesta la zona lumbar. Tope: 120 s.

**1RM estimado · `rm1_<ejercicio>_kg`** (p. ej. `rm1_sentadilla_kg`)
Solo con experiencia y sin dolor. Series de aproximación y subir hasta un peso que permita 3–6 repeticiones a RPE 9. 1RM ≈ peso × (1 + reps / 30). No se busca el 1RM real salvo en atletas experimentados y con ayuda.

**Peso y cintura · `weight_kg`, `waist_cm`** (solo si el objetivo es de peso)
Peso: media de 3 mañanas, en ayunas. Cintura: a la altura del ombligo, al final de una espiración.

**Intensidad del día a día**
El día del test, explica la escala RPE y la prueba del habla (`coach/metodo.md`) y pide el RPE al terminar cada prueba. Son las herramientas de todas las sesiones.

## 3. Día de test

- Sustituye a una sesión. Llegar descansado: nada duro en las 48 h previas.
- Orden: calentamiento de 10' → fuerza (3' de descanso entre tests) → resistencia al final, o en otro día.
- El pulso en reposo, las 3 mañanas anteriores.
- Planifícalo con `/plan` como una sesión `type: test`, con cada protocolo en las notas.

## 4. Registra y fija el nivel

1. Añade los resultados a `results` con la fecha y notas (variante, sensaciones, RPE).
2. Compara con el test anterior: cambio en % y una frase.
3. Actualiza `level`. Es orientativo, para elegir el punto de partida, no para juzgar:
   - **principiante**: no trota 10' seguidos, < 10 flexiones con rodillas o nunca ha entrenado con constancia;
   - **intermedio**: trota 20–30' seguidos, 10–25 flexiones en el suelo, entrena con regularidad;
   - **avanzado**: entrena con estructura desde hace más de 2 años y supera claramente lo anterior.
4. Pon `next_due` al final del bloque (6–8 semanas).
5. Cuéntale en 3 líneas desde dónde empieza y qué cambia en el plan.
