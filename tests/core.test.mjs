import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import vm from 'node:vm';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const html = readFileSync(join(root, 'index.html'), 'utf8');
const match = html.match(/<script id="core-js">([\s\S]*?)<\/script>/);
assert.ok(match, 'core-js script block must exist');

const sandbox = { TextEncoder, TextDecoder, Uint8Array, Uint32Array, DataView, Set, Date, Math, Number, String, Array, Object, isFinite };
sandbox.globalThis = sandbox;
vm.runInNewContext(match[1], sandbox, { filename: 'core-js' });
const C = sandbox.SlimgCore;

test('formatBytes stays compact and readable', () => {
  assert.equal(C.formatBytes(0), '0 B');
  assert.equal(C.formatBytes(900), '900 B');
  assert.equal(C.formatBytes(1536), '1.5 KB');
  assert.equal(C.formatBytes(512 * 1024), '512 KB');
  assert.equal(C.formatBytes(2.5 * 1024 * 1024), '2.50 MB');
  assert.equal(C.formatBytes(120 * 1024 * 1024), '120 MB');
  assert.equal(C.formatBytes(-5), '0 B');
});

test('planResize shrinks proportionally and never upscales', () => {
  const plan = (...args) => ({ ...C.planResize(...args) });
  assert.deepEqual(plan(800, 600, 1920), { width: 800, height: 600, scaled: false });
  assert.deepEqual(plan(800, 600, 0), { width: 800, height: 600, scaled: false });
  assert.deepEqual(plan(4000, 3000, 1920), { width: 1920, height: 1440, scaled: true });
  assert.deepEqual(plan(3000, 4000, 1920), { width: 1440, height: 1920, scaled: true });
  assert.deepEqual(plan(1920, 1080, 1920), { width: 1920, height: 1080, scaled: false });
  assert.deepEqual(plan(1000, 1, 100), { width: 100, height: 1, scaled: true });
});

test('effectiveFormat resolves auto, target-size and PNG fallback', () => {
  assert.equal(C.effectiveFormat('auto', false), 'webp');
  assert.equal(C.effectiveFormat('auto', true), 'webp');
  assert.equal(C.effectiveFormat('jpeg', false), 'jpeg');
  assert.equal(C.effectiveFormat('jpeg', true), 'jpeg');
  assert.equal(C.effectiveFormat('webp', true), 'webp');
  assert.equal(C.effectiveFormat('png', false), 'png');
  assert.equal(C.effectiveFormat('png', true), 'webp');
  assert.equal(C.effectiveFormat('nonsense', false), 'webp');
});

test('baseName strips extensions, path junk and control characters', () => {
  assert.equal(C.baseName('photo.JPG'), 'photo');
  assert.equal(C.baseName('my  holiday   photo.png'), 'my holiday photo');
  assert.equal(C.baseName('a/b:c*d?e"f<g>h|i.png'), 'a_b_c_d_e_f_g_h_i');
  assert.equal(C.baseName('...hidden.png'), 'hidden');
  assert.equal(C.baseName('name.  .png'), 'name');
  assert.equal(C.baseName('.png'), 'image');
  assert.equal(C.baseName(''), 'image');
  assert.equal(C.baseName('中文 样片.jpeg'), '中文 样片');
  assert.equal(C.baseName('a\u0000b\nc.png'), 'a_b_c');
});

test('uniqueOutputName preserves Chinese names and avoids collisions', () => {
  const used = new Set();
  assert.equal(C.uniqueOutputName('压图样片-01.png', 'webp', used), '压图样片-01-slim.webp');
  assert.equal(C.uniqueOutputName('压图样片-01.PNG', 'webp', used), '压图样片-01-slim-2.webp');
  assert.equal(C.uniqueOutputName('压图样片-01.png', 'jpeg', used), '压图样片-01-slim.jpg');
  assert.equal(C.uniqueOutputName('压图样片-01.png', 'webp', used), '压图样片-01-slim-3.webp');
  assert.match(C.uniqueOutputName('x'.repeat(200) + '.png', 'png', new Set()), /^x{80}-slim\.png$/);
});

test('classifyFile accepts the six formats and explains rejections', () => {
  ['a.jpg', 'b.JPEG', 'c.png', 'd.webp', 'e.gif', 'f.bmp', 'g.avif'].forEach((name) => {
    assert.equal(C.classifyFile({ name, type: '' }).ok, true, name);
  });
  assert.equal(C.classifyFile({ name: 'blob', type: 'image/jpeg' }).ok, true);
  assert.equal(C.classifyFile({ name: 'x.heic', type: 'image/heic' }).ok, false);
  assert.match(C.classifyFile({ name: 'x.heic', type: '' }).reason, /HEIC/);
  assert.equal(C.classifyFile({ name: 'x.svg', type: 'image/svg+xml' }).ok, false);
  assert.match(C.classifyFile({ name: 'x.svg', type: '' }).reason, /SVG/);
  assert.equal(C.classifyFile({ name: 'note.txt', type: 'text/plain' }).ok, false);
  assert.equal(C.classifyFile({ name: 'noext', type: 'application/pdf' }).ok, false);
});

test('typeLabelForFile normalises JPEG to JPG', () => {
  assert.equal(C.typeLabelForFile({ name: 'a.JPEG', type: '' }), 'JPG');
  assert.equal(C.typeLabelForFile({ name: 'a.webp', type: '' }), 'WEBP');
  assert.equal(C.typeLabelForFile({ name: 'noext', type: 'image/jpeg' }), 'JPG');
  assert.equal(C.typeLabelForFile({ name: 'noext', type: 'image/png' }), 'PNG');
  assert.equal(C.typeLabelForFile({ name: '', type: '' }), 'IMG');
});

test('crc32 matches the canonical check vector', () => {
  assert.equal(C.crc32(new TextEncoder().encode('123456789')), 0xCBF43926);
  assert.equal(C.crc32(new Uint8Array()), 0);
});

function parseZip(bytes) {
  const dv = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  const eocd = bytes.length - 22;
  assert.equal(dv.getUint32(eocd, true), 0x06054b50);
  const count = dv.getUint16(eocd + 10, true);
  const cdOffset = dv.getUint32(eocd + 16, true);
  const dec = new TextDecoder();
  const entries = [];
  let p = cdOffset;
  for (let i = 0; i < count; i++) {
    assert.equal(dv.getUint32(p, true), 0x02014b50);
    const flags = dv.getUint16(p + 8, true);
    const method = dv.getUint16(p + 10, true);
    const crc = dv.getUint32(p + 16, true);
    const csize = dv.getUint32(p + 20, true);
    const usize = dv.getUint32(p + 24, true);
    const nlen = dv.getUint16(p + 28, true);
    const elen = dv.getUint16(p + 30, true);
    const clen = dv.getUint16(p + 32, true);
    const lho = dv.getUint32(p + 42, true);
    const name = dec.decode(bytes.subarray(p + 46, p + 46 + nlen));
    assert.equal(dv.getUint32(lho, true), 0x04034b50);
    const lnlen = dv.getUint16(lho + 26, true);
    const lelen = dv.getUint16(lho + 28, true);
    const data = bytes.subarray(lho + 30 + lnlen + lelen, lho + 30 + lnlen + lelen + csize);
    entries.push({ name, flags, method, crc, csize, usize, data });
    p += 46 + nlen + elen + clen;
  }
  assert.equal(p, cdOffset + dv.getUint32(eocd + 12, true));
  return entries;
}

test('makeZip writes a valid store-only archive with UTF-8 names', () => {
  const a = new TextEncoder().encode('hello slimg');
  const b = new Uint8Array([0, 1, 2, 250, 251, 252, 253, 254, 255]);
  const bytes = C.makeZip([
    { name: 'photo-slim.webp', data: a },
    { name: '中文样片-slim.webp', data: b }
  ], new Date(2026, 11, 26, 10, 20, 30));
  const entries = parseZip(bytes);
  assert.equal(entries.length, 2);
  assert.deepEqual(entries.map((e) => e.name), ['photo-slim.webp', '中文样片-slim.webp']);
  for (const e of entries) {
    assert.equal(e.flags & 0x0800, 0x0800, 'UTF-8 flag must be set');
    assert.equal(e.method, 0);
    assert.equal(e.crc, C.crc32(e.data));
    assert.equal(e.csize, e.data.length);
    assert.equal(e.usize, e.data.length);
  }
  assert.deepEqual(Array.from(entries[0].data), Array.from(a));
  assert.deepEqual(Array.from(entries[1].data), Array.from(b));
});

test('makeZip handles an empty archive and rejects oversized counts', () => {
  const empty = C.makeZip([], new Date());
  assert.equal(empty.length, 22);
  const dv = new DataView(empty.buffer);
  assert.equal(dv.getUint32(0, true), 0x06054b50);
  assert.equal(dv.getUint16(10, true), 0);
  assert.throws(() => C.makeZip(new Array(65536).fill({ name: 'x', data: new Uint8Array() })), /too many/);
});

test('index.html has no external runtime dependencies or telemetry', () => {
  assert.match(html, /connect-src 'none'/);
  assert.match(html, /default-src 'none'/);
  assert.doesNotMatch(html, /<script[^>]+src=/i);
  // Canonical metadata is allowed; stylesheets/preloads/external links are not.
  assert.doesNotMatch(html, /<link(?![^>]*rel=["']canonical["'])[^>]+href=["']https?:/i);
  assert.match(html, /<link rel="canonical" href="https:\/\/crx1314\.github\.io\/slimg\/">/);
  assert.match(html, /<meta property="og:image" content="https:\/\/crx1314\.github\.io\/slimg\/assets\/og-cover\.png">/);
  assert.doesNotMatch(html, /@import\s+url/i);
  assert.doesNotMatch(html, /\bfetch\s*\(/);
  assert.doesNotMatch(html, /XMLHttpRequest/);
  assert.doesNotMatch(html, /sendBeacon/);
  assert.doesNotMatch(html, /new\s+WebSocket/);
  assert.doesNotMatch(html, /google-analytics|gtag\(|plausible|umami/i);
});