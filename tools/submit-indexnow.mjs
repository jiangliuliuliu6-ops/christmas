// Submit recently published, indexable URLs after the site deployment finishes.
// Usage: node tools/submit-indexnow.mjs https://christmas.puzzleflash.com/path/ [...]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const host = 'christmas.puzzleflash.com';
const key = fs.readFileSync(path.join(root, 'indexnow-key.txt'), 'utf8').trim();
if (!/^[a-f0-9]{32}$/i.test(key)) throw new Error('Invalid IndexNow key');

const urls = [...new Set(process.argv.slice(2))];
if (!urls.length) throw new Error('Pass at least one recently added or changed URL');
if (urls.length > 10000) throw new Error('IndexNow accepts at most 10,000 URLs per batch');

for (const raw of urls) {
  const url = new URL(raw);
  if (url.protocol !== 'https:' || url.hostname !== host || url.search || url.hash) {
    throw new Error(`URL must be a clean HTTPS URL on ${host}: ${raw}`);
  }
  // A URL can point at a directory with an index.html (https://host/about/)
  // or at a plain file (https://host/privacy.html).
  const asPath = path.join(root, decodeURIComponent(url.pathname));
  const localPath = fs.existsSync(asPath) && fs.statSync(asPath).isFile()
    ? asPath
    : path.join(asPath, 'index.html');
  if (!fs.existsSync(localPath)) throw new Error(`No local page for ${raw}`);
  const html = fs.readFileSync(localPath, 'utf8');
  if (/<meta[^>]+name=["']robots["'][^>]+content=["'][^"']*noindex/i.test(html)) {
    throw new Error(`Page is marked noindex: ${raw}`);
  }
}

const keyLocation = `https://${host}/indexnow-key.txt`;
const keyResponse = await fetch(keyLocation);
if (!keyResponse.ok || (await keyResponse.text()).trim() !== key) {
  throw new Error(`Published key is missing or does not match: ${keyLocation}`);
}

const response = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'content-type': 'application/json; charset=utf-8' },
  body: JSON.stringify({ host, key, keyLocation, urlList: urls }),
});
if (!response.ok) throw new Error(`IndexNow returned HTTP ${response.status}: ${await response.text()}`);
console.log(`Submitted ${urls.length} URL(s) to IndexNow (HTTP ${response.status}).`);
