# Video: Guía Integral de Salud + guía semanal gratis

**Objetivo:** que la persona deje su correo en sebamad.cl → Guías («Quiero mi guía»).
**Idea central:** tu dolor, sueño, alimentación y estrés están conectados; la guía te ayuda a entender tu salud como un sistema.
**Formato:** Sebastián habla a cámara (gemelo digital de HeyGen, voz «Sebastián»), con cortes a fotos reales, páginas reales de la guía, el formulario de la web y la bandeja de correo. Subtítulos incluidos. 16:9 para la web y 9:16 para reels e historias.

## Guion (voz)

> ¿Sabías que tu dolor, tu sueño, lo que comes y tu estrés están conectados? Muchas veces tratamos cada síntoma por separado, pero la salud funciona como un sistema. Por eso preparé la Guía Integral de Salud. Trae un test inicial para ver qué área necesita más atención, mapas para entender tus patrones y un plan de catorce días para llevarlo a tu vida real. Es gratis. Déjame tu correo en sebamad.cl, en la sección Guías, y te la envío. Y cada semana te llegará una nueva guía con herramientas prácticas de salud, movimiento y bienestar. Nos leemos en tu correo.

## Lo que se ve

| Momento de la voz | Imagen |
|---|---|
| «tu dolor, tu sueño, lo que comes y tu estrés» | Cuatro fotos a pantalla completa con la palabra en grande (rodilla, descanso, portada de la guía, espalda) |
| «tratamos cada síntoma por separado… un sistema» | Dolor, Sueño, Alimentación y Estrés se conectan con «Tu salud» |
| «la Guía Integral de Salud» | Portada real de la guía · «Gratis · PDF de 16 páginas» |
| «test inicial… mapas… plan de catorce días» | Páginas reales 3, 2 y 15 de la guía |
| «Es gratis. Déjame tu correo…» | Formulario real de sebamad.cl/guias-de-salud-y-movimiento: se escribe un correo, se marca el consentimiento y se presiona «Quiero mi guía» → «¡Gracias!» |
| «cada semana te llegará una nueva guía» | Bandeja de correo: la guía PDF y títulos reales de tus artículos |
| «Nos leemos en tu correo» | Cierre: portada, «Tu Guía Integral de Salud, gratis», «Quiero mi guía», sebamad.cl · Guías |

Todo el contenido sale de tu página y de tu PDF; no hay cifras ni testimonios inventados.

## Cómo se genera

1. HeyGen: `create_video_from_avatar` con la vista vertical del gemelo «Seba» (`9d01ff53260840eb848d81ec2dd95f70`), voz `a293acb3bc87437cb51166e76234b5a7` (motor `heygen_voice`), 9:16, SRT activado.
2. Descarga el MP4 y el SRT en `assets/avatar.mp4` y `assets/avatar.srt`.
3. `python3 video-guia/sincronizar.py video-guia/assets/avatar.srt <duración>` → crea `cues.js` (tiempos de escena y subtítulos).
4. `node video-guia/render.mjs video-guia/assets/avatar.mp4 todos` → `salida/guia-16x9.mp4` y `salida/guia-9x16.mp4`.

## Verificar antes de publicar

- Que los correos semanales sigan este formato (título de un artículo/guía por semana) y que la Guía Integral se envíe al suscribirse.
- Las fotos de banco de imágenes de tu biblioteca: confirma que su licencia permite usarlas en video publicitario.
- El video está hecho con tu gemelo digital: conviene indicarlo si una plataforma lo exige (por ejemplo, la etiqueta de contenido generado con IA en Instagram o TikTok).

## Versión «cara en círculo» (`composicion-circulo.html`, `render-circulo.mjs`)

Solo se ve la cara de Sebastián en un círculo con anillo calipso que vibra mientras habla, abajo a la derecha en ambos formatos (en 9:16, sobre la zona de botones de Reels/TikTok), con el rótulo «Sebastián Madariaga · Kinesiólogo integrativo · SebaMad» en cristal, con logo y entrada animada. El resto de la pantalla son imágenes ligadas a cada frase, con efectos: enfoque (desenfoque → nítido), zoom de golpe en cada palabra, tarjetas de cristal esmerilado, foco de luz que se desplaza, barrido de luz y destello en los cortes, y subtítulos que resaltan la palabra que se está diciendo.

El avatar de HeyGen (Avatar III) alterna plano cercano y plano medio cada 3-6 s, y en el círculo eso se ve como un corte. Antes de renderizar, `python3 video-guia/estabilizar.py video-guia/assets/avatar.mp4 video-guia/assets/cara.mp4` detecta cada salto, iguala el tamaño de la cara en todos los tramos (cara más lejos: `K = 2.15`, sube el valor para alejarla más) y hace un fundido de 5 cuadros en cada salto. Necesita `pip install "opencv-python-headless<5"`.

`node video-guia/render-circulo.mjs video-guia/assets/cara.mp4 todos` → `salida/guia-circulo-16x9.mp4` y `salida/guia-circulo-9x16.mp4` (unos 4-5 min por formato).

## Versión «recorte» (solo cara y hombros, sin fondo)

Sin círculo ni fondo: la figura de Sebastián recortada, apoyada abajo a la derecha sobre las imágenes, con un halo calipso suave detrás que respira mientras habla y bordes que se desvanecen.

1. `pip install onnxruntime "opencv-python-headless<5"` y descarga el modelo Robust Video Matting en `video-guia/assets/modelos/` (no se sube al repositorio):
   `curl -L -o video-guia/assets/modelos/rvm_mobilenetv3_fp32.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx`
2. `python3 video-guia/recortar.py video-guia/assets/avatar.mp4 video-guia/assets/cuerpo` → `cuerpo.mp4` (color + audio) y `cuerpo-alfa.mp4` (transparencia). Quita el fondo e iguala el encuadre entre los saltos de plano de HeyGen (unos 3 min).
3. `node video-guia/render-circulo.mjs video-guia/assets/cuerpo.mp4 todos` → `salida/guia-recorte-16x9.mp4` y `salida/guia-recorte-9x16.mp4`. Al encontrar `cuerpo-alfa.mp4`, el script usa este estilo solo.
