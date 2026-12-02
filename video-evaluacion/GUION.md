# Video promocional: evaluación gratuita SebaMad

**Idea central:** antes de tratar el dolor, hay que entenderlo. La evaluación gratuita es tu punto de partida.

- **A quién le habla:** personas con dolor o problemas de movilidad que no saben por dónde empezar.
- **Llamado a la acción (uno solo):** hacer la evaluación gratuita en sebamad.cl.
- **Respaldo:** la analogía del dolor como alarma es un recurso educativo (coherente con la educación en neurociencia del dolor), no una afirmación diagnóstica.
- **Formato:** 34 s, sin audio (la web reproduce en silencio por defecto); todo el mensaje está en pantalla.

| Tiempo | Escena | Texto en pantalla |
|---|---|---|
| 0–4,6 s | Gancho (fondo claro, palabra «dolor» de fondo) | EVALUACIÓN GRATUITA · ¿Te duele y no sabes por dónde **empezar?** |
| 4,6–10,4 s | Analogía (fondo marino) | El dolor es una **alarma.** · Antes de apagarla, conviene entender qué la está activando. |
| 10,4–16,6 s | Qué es | Tu evaluación gratuita · **Movilidad**: cómo te estás moviendo hoy · **Dolor**: qué te molesta y desde cuándo |
| 16,6–23,4 s | Cómo funciona | 1 Eliges movilidad o dolor · 2 Respondes a tu ritmo · 3 Conoces tu punto de partida real |
| 23,4–28,2 s | Prudencia clínica | No reemplaza una consulta. · Te ayuda a dar el primer paso con información, no con suposiciones. |
| 28,2–34 s | Llamado (fondo marino) | Haz tu evaluación **gratuita.** · sebamad.cl · Sebastián · SebaMad |

## Archivos

- `salida/evaluacion-16x9.mp4`: 1920×1080, para la sección o portada de la web en escritorio.
- `salida/evaluacion-9x16.mp4`: 1080×1920, para móvil, reels e historias.
- `salida/*-poster.jpg`: imagen de portada mientras carga el video.

## Insertar en la página web

Sube los MP4 y los pósters a la biblioteca de medios y reemplaza las rutas:

```html
<video autoplay muted loop playsinline preload="metadata"
       poster="/ruta/evaluacion-16x9-poster.jpg"
       style="width:100%;height:auto;display:block"
       aria-label="Video: evaluación gratuita de movilidad o dolor en sebamad.cl">
  <source media="(max-width: 700px)" src="/ruta/evaluacion-9x16.mp4" type="video/mp4">
  <source src="/ruta/evaluacion-16x9.mp4" type="video/mp4">
</video>
```

Pon el botón real de la evaluación justo debajo del video: el video invita, el botón convierte.

## Verificar antes de publicar

- Que los pasos «Eliges movilidad o dolor / Respondes a tu ritmo / Conoces tu punto de partida real» describan cómo funciona hoy la evaluación en sebamad.cl.
- Que la evaluación siga siendo gratuita.
