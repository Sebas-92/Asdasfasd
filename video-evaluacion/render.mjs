// Renderiza composicion.html a MP4 cuadro a cuadro (determinista).
// Uso: node video-evaluacion/render.mjs [horizontal|vertical|todos] [fps]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { spawn } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const dir = path.dirname(fileURLToPath(import.meta.url));
const salida = path.join(dir, 'salida');
fs.mkdirSync(salida, { recursive: true });

const arg = process.argv[2] || 'todos';
const fps = +(process.argv[3] || 30);
const formatos = {
  horizontal: { w: 1920, h: 1080, nombre: 'evaluacion-16x9' },
  vertical: { w: 1080, h: 1920, nombre: 'evaluacion-9x16' },
};
const lista = arg === 'todos' ? Object.keys(formatos) : [arg];

const browser = await chromium.launch();
for (const f of lista) {
  const { w, h, nombre } = formatos[f];
  const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  const url = pathToFileURL(path.join(dir, 'composicion.html')).href + `?render=1&formato=${f}`;
  await page.goto(url);
  await page.evaluate(() => document.fonts.ready);
  const duracion = await page.evaluate(() => window.DURACION);
  const total = Math.round(duracion * fps);
  const mp4 = path.join(salida, `${nombre}.mp4`);

  const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium',
    '-movflags', '+faststart', mp4], { stdio: ['pipe', 'ignore', 'inherit'] });
  const fin = new Promise((ok, mal) => ff.on('close', (c) => (c === 0 ? ok() : mal(new Error('ffmpeg ' + c)))));

  for (let i = 0; i < total; i++) {
    await page.evaluate((t) => window.render(t), i / fps);
    const buf = await page.screenshot({ type: 'png' });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (i % (fps * 5) === 0) console.log(`${f}: ${(i / fps).toFixed(0)}s / ${duracion}s`);
  }
  ff.stdin.end();
  await fin;

  // Póster (fotograma del llamado a la acción) para usar como portada en la web.
  await page.evaluate(() => window.render(40));
  await page.screenshot({ path: path.join(salida, `${nombre}-poster.jpg`), type: 'jpeg', quality: 88 });
  console.log('Listo:', mp4);
  await page.close();
}
await browser.close();
