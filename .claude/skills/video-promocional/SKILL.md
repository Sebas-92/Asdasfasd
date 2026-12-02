---
name: video-promocional
description: Crea o edita videos promocionales animados de SebaMad (evaluación gratuita, RECUPERA, servicios) con la identidad visual de la marca y los renderiza a MP4 en 16:9 y 9:16. Usar cuando Sebastián pida un video para la web, un reel animado sin cámara, o cambiar textos, tiempos o colores del video de la evaluación.
---

# Video promocional SebaMad

Videos animados en ilustración 2D plana (personas, celular, computador, interfaz en vivo), hechos en HTML + SVG y grabados a MP4 cuadro a cuadro. Sin fotos generadas por IA, sin íconos de stock, sin degradados ni sombras.

## Archivos

- `video-evaluacion/composicion.html`: escenas, textos y animación. Cada `<section class="escena">` tiene `data-ini`/`data-fin` (segundos); los textos animados llevan `data-a` y `data-t` (segundo en que entran). Las ilustraciones son SVG y se animan en la función `render(t)` con los ayudantes `ruta` (trayectorias por fotogramas clave, p. ej. el dedo o el cursor), `pop`, `ripple` (toque) y `seleccionar` (opción marcada). `CORTES` define los barridos de transición y `DURACION` el largo total. Personajes sin rasgos faciales, colores planos de la paleta y piel #E7BFA0.
- `video-evaluacion/render.mjs`: graba el MP4 con Playwright + ffmpeg.
- `video-evaluacion/GUION.md`: guion, código para insertar en la web y lista de verificación.

Para un video nuevo, copia la carpeta `video-evaluacion/` con otro nombre y edita la composición.

## Flujo

1. Define una sola idea central, a quién le habla y un único llamado a la acción (reglas de la skill de contenido SebaMad: voz de terapeuta y profesor, sin promesas de cura, urgencia falsa, cifras ni testimonios inventados; incluir prudencia clínica).
2. Edita los textos o tiempos en `composicion.html`. Máximo unas 10 palabras por titular; una idea por escena; alterna fondo claro (#F8FBFB) y marino (#0A2832).
3. Revisa fotogramas antes de renderizar todo: abre `composicion.html?render=1&formato=vertical&t=12` (o `horizontal`) en el navegador, o captura con Playwright llamando a `window.render(t)`.
4. Renderiza: `node video-evaluacion/render.mjs todos 30` (o `horizontal` / `vertical`). Tarda alrededor de 1 min por formato. Resultados en `salida/`, con póster JPG.
5. Revisa el MP4, actualiza `GUION.md` y marca en "Verificar antes de publicar" cualquier dato que Sebastián deba confirmar. No inventes enlaces, precios ni fechas: usa [ENLACE], [PRECIO], [FECHA].

## Paleta e identidad

Fondo #F8FBFB · marino #0A2832 · petróleo #0E7080 · calipso #2CB6C4 · calipso medio #B6E8EC · calipso claro #DDF5F7 · líneas #B7DDE1 · tipografía Inter. QiLibrium usa otra línea visual: no aplicar esta paleta sin confirmarlo.

## Requisitos

Node 18+, Playwright con Chromium y ffmpeg en el PATH. En los scripts ESM, Playwright se carga con `createRequire` para que funcione también cuando está instalado de forma global.
