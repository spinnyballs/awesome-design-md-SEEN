// Inlines app/data.json into app/index.html so the page works on double-click (file://).
// Writes dist/standalone.html and electron/index.html (the page the desktop app loads).
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const html = readFileSync(join(root, 'app/index.html'), 'utf8');
const data = readFileSync(join(root, 'app/data.json'), 'utf8').replace(/<\//g, '<\\/');
const marker = '<script>\n{';
if (!html.includes(marker)) throw new Error('Could not find the main script in app/index.html');
const out = html.replace(marker, `<script type="application/json" id="dmd-data">${data}</script>\n${marker}`);

mkdirSync(join(root, 'dist'), { recursive: true });
writeFileSync(join(root, 'dist/standalone.html'), out);
writeFileSync(join(root, 'electron/index.html'), out);
console.log('Wrote dist/standalone.html and electron/index.html');
