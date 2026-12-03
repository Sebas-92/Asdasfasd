// Monta la capa gráfica (composicion.html, fondo transparente) sobre el video del avatar.
// Uso: node video-guia/render.mjs <avatar.mp4> [horizontal|vertical|todos]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { spawn } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const dir = path.dirname(fileURLToPath(import.meta.url));
const avatar = path.resolve(process.argv[2]);
const arg = process.argv[3] || 'todos';
const FPS = 30;
const salida = path.join(dir, 'salida');
fs.mkdirSync(salida, { recursive: true });

// El avatar llega en 1080×1920. En horizontal se recorta a 1080×1350 y se ubica a la derecha.
const base = {
  horizontal: { w: 1920, h: 1080, filtro: 'crop=1080:1350:0:230,scale=864:1080[av];color=c=0xF8FBFB:s=1920x1080:r=30[bg];[bg][av]overlay=1056:0:shortest=1[b]' },
  vertical: { w: 1080, h: 1920, filtro: 'scale=1080:1920[av];color=c=0x0A2832:s=1080x1920:r=30[bg];[bg][av]overlay=0:0:shortest=1[b]' },
};
const lista = arg === 'todos' ? Object.keys(base) : [arg];
const browser = await chromium.launch();
for (const f of lista) {
  const { w, h, filtro } = base[f];
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.goto(pathToFileURL(path.join(dir, 'composicion.html')).href + `?formato=${f}`);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForFunction(() => [...document.images].every((i) => i.complete));
  const fin = await page.evaluate(() => window.DURACION);
  const total = Math.round(fin * FPS);
  const mp4 = path.join(salida, `guia-${f === 'horizontal' ? '16x9' : '9x16'}.mp4`);
  const ff = spawn('ffmpeg', ['-y', '-i', avatar, '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-filter_complex', `[0:v]fps=${FPS},tpad=stop_mode=clone:stop_duration=8,${filtro};[b][1:v]overlay=0:0:eof_action=pass,format=yuv420p[o]`,
    '-map', '[o]', '-map', '0:a', '-af', 'apad', '-t', String(fin),
    '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', mp4],
    { stdio: ['pipe', 'ignore', 'inherit'] });
  const listo = new Promise((ok, mal) => ff.on('close', (c) => (c === 0 ? ok() : mal(new Error('ffmpeg ' + c)))));
  for (let i = 0; i < total; i++) {
    await page.evaluate((t) => window.render(t), i / FPS);
    const buf = await page.screenshot({ type: 'png', omitBackground: true });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (i % (FPS * 10) === 0) console.log(`${f}: ${i / FPS}s / ${fin}s`);
  }
  ff.stdin.end();
  await listo;
  console.log('Listo:', mp4);
  await page.close();
}
await browser.close();
