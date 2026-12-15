const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const preferredHost = 'https://www.vcardqrcodegenerator.com';

function normalize(url) {
  return url.startsWith(preferredHost) ? url.slice(preferredHost.length) : url;
}

test('the blog hub links every manifest post without JavaScript', () => {
  const page = fs.readFileSync(path.join(root, 'blogs', 'index.html'), 'utf8');
  const manifest = JSON.parse(fs.readFileSync(path.join(root, 'blog_index.json'), 'utf8'));

  assert.ok(Array.isArray(manifest) && manifest.length > 0, 'blog_index.json must contain posts');

  const linked = new Set([...page.matchAll(/href="(\/blog\/[^"]+)"/g)].map((match) => match[1]));
  const missing = manifest.map((post) => normalize(post.url)).filter((url) => !linked.has(url));

  assert.deepEqual(missing, [], 'every post in blog_index.json needs a static link on /blogs/');
});

test('the blog hub uses the preferred canonical host', () => {
  const page = fs.readFileSync(path.join(root, 'blogs', 'index.html'), 'utf8');
  const canonical = page.match(/<link rel="canonical" href="([^"]+)"/);

  assert.ok(canonical, 'blogs/index.html needs a canonical link');
  assert.equal(canonical[1], `${preferredHost}/blogs/`);
});

test('the blog hub loads the consent script once and keeps the canonical host', () => {
  const page = fs.readFileSync(path.join(root, 'blogs', 'index.html'), 'utf8');
  const consent = page.match(/<script src="\/consent\.js"><\/script>/g) || [];

  assert.equal(consent.length, 1, 'blogs/index.html must load /consent.js exactly once');
  assert.equal((page.match(/<link rel="canonical"/g) || []).length, 1, 'blogs/index.html needs one canonical link');
  const apex = [...page.matchAll(/href="(https:\/\/vcardqrcodegenerator\.com\/[^"]*)"/g)].map((m) => m[1]);
  assert.deepEqual(apex, [], 'blogs/index.html internal links must use the www host');
});
