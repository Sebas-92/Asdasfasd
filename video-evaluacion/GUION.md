# Video promocional: evaluación gratuita SebaMad

**Idea central:** antes de tratar el dolor, hay que entenderlo. La evaluación gratuita es tu punto de partida.

- **A quién le habla:** personas con dolor o problemas de movilidad que no saben por dónde empezar.
- **Llamado a la acción (uno solo):** hacer la evaluación gratuita en sebamad.cl.
- **Respaldo:** la analogía del dolor como alarma es un recurso educativo (coherente con la educación en neurociencia del dolor), no una afirmación diagnóstica.
- **Formato:** 42 s, sin audio (la web reproduce en silencio por defecto). Ilustración 2D plana con estética digital: pacientes usando la evaluación en vivo (toques, selecciones, barra de progreso) y barridos de transición en calipso y marino.

| Tiempo | Escena | Animación | Texto en pantalla |
|---|---|---|---|
| 0–5 s | Gancho | Paciente de pie con la mano en la zona lumbar; pulso calipso en el punto de dolor; aparecen burbujas «¿Reposo?», «¿Ejercicio?», «¿Esperar?» | ¿Te duele y no sabes por dónde **empezar?** |
| 5–10,5 s | Analogía (fondo marino) | Alarma de humo emitiendo ondas; entra una lupa con «?» | El dolor es una **alarma.** Antes de apagarla, conviene entender qué la está activando. |
| 10,5–17 s | Paso 1 | Paciente en el sofá con el celular; salen las opciones; zoom a la pantalla y el dedo toca «Dolor» | Eliges: **movilidad** o **dolor.** Desde el celular o el computador. |
| 17–25 s | Paso 2 | En la pantalla: toca la zona lumbar en el mapa corporal, desliza la intensidad y elige «Más de 3 meses»; la barra de progreso avanza | Respondes a tu **ritmo.** Dónde te molesta, cuánto y desde cuándo. |
| 25–30,5 s | Movilidad | Paciente mayor de espaldas frente al computador; el cursor elige «Con algo de molestia» | Cómo te mueves **hoy.** Preguntas simples sobre tu día a día. |
| 30,5–35,5 s | Paso 3 | Se dibuja un check, aparecen tres resultados y el botón «Ver siguiente paso» | Conoces tu punto de partida **real.** No reemplaza una consulta: te prepara para ella. |
| 35,5–42 s | Llamado (fondo marino) | Navegador: se escribe «sebamad.cl», carga la página y el cursor presiona «Hacer mi evaluación» | Haz tu evaluación **gratuita.** sebamad.cl · Sebastián · SebaMad |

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

- Las pantallas son ilustrativas: confirma que se parecen a tu evaluación real (mapa corporal, escala de intensidad 0–10, pregunta de duración, pregunta de movilidad, resumen final con «Qué te está pasando hoy / Qué conviene revisar / Tu siguiente paso»). Si alguna no existe, se cambia el texto en `composicion.html`.
- Los textos de los botones («Ver siguiente paso», «Hacer mi evaluación») deben coincidir con los de tu web.
- Que la evaluación siga siendo gratuita.
