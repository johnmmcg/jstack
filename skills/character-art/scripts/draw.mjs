#!/usr/bin/env node
// Draw a shot list with Gemini. Files that already exist are skipped, so a rerun only fills the gaps.
//   node draw.mjs shots.json --out out [--only thinking,coffee] [--count 2] [--dry-run]
// The key comes from GEMINI_API_KEY and is never printed. Reference files are read relative to the shot list.
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const flag = (name, fallback) => (args.includes(`--${name}`) ? args[args.indexOf(`--${name}`) + 1] : fallback);
const listFile = args[0];
if (!listFile || listFile.startsWith('--')) {
  console.error('usage: draw.mjs shots.json --out out [--only a,b] [--count 2] [--dry-run]');
  process.exit(1);
}
const list = JSON.parse(fs.readFileSync(listFile, 'utf8'));
const here = path.dirname(path.resolve(listFile));
const out = path.resolve(flag('out', 'out'));
const count = Number(flag('count', '1'));
if (!Number.isInteger(count) || count < 1) {
  console.error('--count must be a whole number, 1 or more');
  process.exit(1);
}
const names = flag('only') ? flag('only').split(',') : Object.keys(list.shots);
const unknown = names.filter((n) => !list.shots[n]);
if (unknown.length) {
  console.error(`not in the shot list: ${unknown.join(', ')}`);
  process.exit(1);
}
const missing = list.references.filter((r) => !fs.existsSync(path.join(here, r.file)));

const queue = [];
for (let i = 1; i <= count; i++) {
  for (const name of names) {
    const file = path.join(out, `${name}-${i}.png`);
    if (!fs.existsSync(file)) queue.push({ name, file, tries: 0 });
  }
}
const cost = list.pricePerImage ? `, about $${(queue.length * list.pricePerImage).toFixed(2)}` : '';
console.log(`${queue.length} to draw with ${list.model}${cost}`);

if (args.includes('--dry-run')) {
  for (const q of queue) console.log(`  ${path.basename(q.file)}: ${list.shots[q.name]}`);
  for (const r of missing) console.log(`  missing reference: ${r.file}`);
  process.exit(0);
}
if (missing.length) {
  console.error(`missing reference: ${missing.map((r) => r.file).join(', ')}`);
  process.exit(1);
}
if (!process.env.GEMINI_API_KEY) {
  console.error('set GEMINI_API_KEY first');
  process.exit(1);
}

const { GoogleGenAI } = await import('@google/genai');
const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY, httpOptions: { apiVersion: 'v1beta', timeout: 300_000 } });
const type = (f) => ({ '.png': 'image/png', '.webp': 'image/webp' })[path.extname(f).toLowerCase()] ?? 'image/jpeg';
const references = list.references.flatMap((r) => [
  { type: 'text', text: r.label },
  { type: 'image', mime_type: type(r.file), data: fs.readFileSync(path.join(here, r.file)).toString('base64') },
]);
fs.mkdirSync(out, { recursive: true });

let failed = 0;
async function draw(shot) {
  const text = ['Draw a new picture by the same illustrator.', list.shots[shot.name], ...list.rules].join('\n');
  const result = await ai.interactions.create({
    model: list.model,
    input: [...references, { type: 'text', text }],
    response_format: { type: 'image', aspect_ratio: list.aspect, image_size: list.size, mime_type: 'image/png', background: 'transparent' },
  });
  if (!result.output_image?.data) throw new Error('the model returned no image');
  fs.writeFileSync(shot.file, Buffer.from(result.output_image.data, 'base64'));
  console.log(`drew ${path.basename(shot.file)}`);
}
async function worker() {
  for (let shot; (shot = queue.shift()); ) {
    try {
      await draw(shot);
    } catch (error) {
      const message = String(error.message ?? error).slice(0, 200);
      // Out of credits or a bad key fails the same way every time.
      if ([401, 402, 403].includes(error.status)) {
        console.error(`stopped: ${message}`);
        process.exit(1);
      }
      if (++shot.tries < 3) queue.push(shot);
      else {
        failed++;
        console.error(`gave up on ${path.basename(shot.file)}: ${message}`);
      }
    }
  }
}
await Promise.all(Array.from({ length: 4 }, worker));
process.exit(failed ? 1 : 0);
