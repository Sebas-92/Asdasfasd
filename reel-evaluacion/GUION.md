# Reel 15 s: evaluación gratuita SebaMad (HyperFrames)

**Idea central:** antes de tratar el dolor, hay que entenderlo. **Llamado a la acción:** hacer la evaluación gratuita en sebamad.cl.
Formato 1080×1920, 30 fps, sin audio. Paleta e ilustraciones de `video-evaluacion/`.

| Tiempo | Escena | Texto en pantalla | Transición |
|---|---|---|---|
| 0–3,2 s | Gancho (`gancho.html`) | ¿Te duele y no sabes por dónde **empezar?** · burbujas ¿Reposo? ¿Ejercicio? ¿Esperar? | Círculo marino que se abre desde el punto de dolor |
| 3,2–6,2 s | Alarma (`alarma.html`) | El dolor es una **alarma.** Primero, entiende qué la activa. | Barrido hacia arriba |
| 6,2–12,4 s | Celular (`app.html`) | Respondes a tu **ritmo.** → Conoces tu punto de partida **real.** (toca «Dolor», intensidad 6/10, «Más de 3 meses», resumen) | Zoom a través de «Ver siguiente paso» |
| 12,4–15 s | Cierre (`cierre.html`) | Haz tu evaluación **gratuita.** · sebamad.cl · No reemplaza una consulta: te prepara para ella. | — |

## Archivos
- `salida/reel-evaluacion-9x16.mp4` y `salida/reel-evaluacion-9x16-poster.jpg`.
- Volver a renderizar: `node ../.claude/skills/hyperframes/scripts/plugin-cli.mjs render -q delivery -o salida/reel-evaluacion-9x16.mp4` desde esta carpeta.

## Verificar antes de publicar
- Pantallas ilustrativas: que se parezcan a la evaluación real (opciones Movilidad/Dolor, escala 0–10, pregunta de duración, resumen con «Qué te está pasando hoy / Qué conviene revisar / Tu siguiente paso»).
- Que el botón real diga «Ver siguiente paso» y que la evaluación siga siendo gratuita.
- Para Instagram: agregar música desde la app (el MP4 va sin audio).
