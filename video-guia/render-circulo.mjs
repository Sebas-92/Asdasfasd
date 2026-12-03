// Video con la cara en un círculo: composicion-circulo.html de fondo y el avatar recortado en círculo encima.
// Uso: node video-guia/render-circulo.mjs <cara.mp4> [horizontal|vertical|todos]
// cara.mp4 sale de estabilizar.py: video cuadrado con la cara siempre del mismo tamaño y sin saltos de encuadre.
// Si junto al video hay un <nombre>-alfa.mp4 (de recortar.py), se usa el estilo «recorte»: solo cara y hombros, sin fondo.
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { spawn, execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const dir = path.dirname(fileURLToPath(import.meta.url));
const avatar = path.resolve(process.argv[2]);
const arg = process.argv[3] || 'todos';
const FPS = 30;
const alfa = [avatar.replace(/\.mp4$/, '-alfa.mp4')].find((p) => p !== avatar && fs.existsSync(p));
const salida = path.join(dir, 'salida');
fs.mkdirSync(salida, { recursive: true });

const browser = await chromium.launch();
for (const f of arg === 'todos' ? ['horizontal', 'vertical'] : [arg]) {
  const [w, h] = f === 'horizontal' ? [1920, 1080] : [1080, 1920];
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.goto(pathToFileURL(path.join(dir, 'composicion-circulo.html')).href + `?formato=${f}` + (alfa ? '&estilo=recorte' : ''));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForFunction(() => [...document.images].every((i) => i.complete));
  const { fin, B, s7 } = await page.evaluate(() => ({ fin: window.DURACION, B: window.BURBUJA, s7: window.CUES.s7 }));
  const mascara = alfa || path.join(salida, `mascara-${B.d}.png`);
  if (!alfa) execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'lavfi', '-i', `color=c=black:s=${B.d * 4}x${B.d * 4}`, '-vf',
    `format=gray,geq=lum='if(lte(hypot(X-${B.d * 2},Y-${B.d * 2}),${B.d * 2 - 2}),255,0)',scale=${B.d}:${B.d}:flags=lanczos`, '-frames:v', '1', mascara]);
  const total = Math.round(fin * FPS);
  const mp4 = path.join(salida, `guia-${alfa ? 'recorte' : 'circulo'}-${f === 'horizontal' ? '16x9' : '9x16'}.mp4`);
  const filtro = `[0:v]fps=${FPS},tpad=stop_mode=clone:stop_duration=8,scale=${B.w}:${B.h}:flags=lanczos,format=rgba[c];` +
    `[2:v]${alfa ? `fps=${FPS},tpad=stop_mode=clone:stop_duration=8,` : ''}format=gray,scale=${B.w}:${B.h}:flags=lanczos[m];[c][m]alphamerge,fade=t=out:st=${s7}:d=0.4:alpha=1[cara];` +
    `[1:v]format=rgba[base];[base][cara]overlay=${B.x}:${B.y}:eof_action=pass,format=yuv420p[o]`;
  const ff = spawn('ffmpeg', ['-y', '-i', avatar, '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', ...(alfa ? [] : ['-loop', '1']), '-i', mascara,
    '-filter_complex', filtro, '-map', '[o]', '-map', '0:a', '-af', 'apad', '-t', String(fin),
    '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', mp4],
    { stdio: ['pipe', 'ignore', 'inherit'] });
  ff.stdin.on('error', () => {});
  const listo = new Promise((ok, mal) => ff.on('close', (c) => (c === 0 ? ok() : mal(new Error('ffmpeg ' + c)))));
  for (let i = 0; i < total; i++) {
    await page.evaluate((t) => window.render(t), i / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (i % (FPS * 10) === 0) console.log(`${f}: ${i / FPS}s / ${fin}s`);
  }
  ff.stdin.end();
  await listo;
  console.log('Listo:', mp4);
  await page.close();
}
await browser.close();
