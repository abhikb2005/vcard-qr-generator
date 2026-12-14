const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const pagePath = path.join(root, 'alternatives', 'index.html');
const manifestPath = path.join(root, 'blog_index.json');

test('the alternatives hub lists every alternative post', () => {
  const page = fs.readFileSync(pagePath, 'utf8');
  const posts = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
  const alternatives = posts.filter((post) => post.url.includes('alternative'));

  assert.ok(alternatives.length >= 40, 'the hub needs the full set of comparison posts');
  for (const post of alternatives) {
    assert.ok(
      page.includes(`href="${post.url}"`),
      `the hub must link to ${post.url}`
    );
  }

  assert.match(
    page,
    /<link rel="canonical" href="https:\/\/www\.vcardqrcodegenerator\.com\/alternatives\/"/,
    'the hub canonical must use the www host'
  );
  assert.doesNotMatch(page, /name=["']robots["'][^>]*noindex/i, 'the hub must not be noindex');
});

test('the alternatives hub is in the sitemap', () => {
  const sitemap = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');
  assert.ok(
    sitemap.includes('https://www.vcardqrcodegenerator.com/alternatives/'),
    'the hub must be in the sitemap'
  );
});
