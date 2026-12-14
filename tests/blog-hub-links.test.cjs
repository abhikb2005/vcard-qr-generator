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
