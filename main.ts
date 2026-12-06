// news-image-20261205: the front page is rendered at build time (build.py +
// headless Playwright + Chromium) and shipped as entry.png; this program only
// copies it to the output directory. Node 22, standard library only, no network.
import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));

// Local report of the gate's picture limits, so a local run shows a problem
// before submission. The gate itself decides; this only prints to stderr.
const buf = readFileSync(src);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngSig.every((v, i) => buf[i] === v);
if (!isPng) console.error('main.ts: entry.png is not a PNG');
else {
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  const problems = [];
  if (buf.length > 1048576) problems.push(`entry.png is ${buf.length} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) problems.push(`entry.png is ${width}x${height} (max 1024x1024)`);
  for (const p of problems) console.error(`main.ts: ${p}`);
  if (problems.length === 0) console.error(`main.ts: copied entry.png (${buf.length} bytes, ${width}x${height})`);
}
