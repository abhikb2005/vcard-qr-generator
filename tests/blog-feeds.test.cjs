const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const host = 'https://www.vcardqrcodegenerator.com';
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'blog_index.json'), 'utf8'));

test('the RSS feed lists every blog post with absolute www links', () => {
  const xml = fs.readFileSync(path.join(root, 'feed.xml'), 'utf8');

  assert.match(xml, /^<\?xml version="1\.0" encoding="UTF-8"\?>/);
  assert.match(xml, /<rss version="2\.0"/);
  assert.ok(xml.includes(`<atom:link href="${host}/feed.xml" rel="self"`), 'RSS feed needs a self link');
  assert.equal((xml.match(/<item>/g) || []).length, manifest.length, 'RSS feed needs one item per post');
  assert.equal((xml.match(/<pubDate>/g) || []).length, manifest.length, 'each RSS item needs a pubDate');

  const links = [...xml.matchAll(/<link>(.*?)<\/link>/g)].map((match) => match[1]);
  assert.ok(links.every((url) => url.startsWith(host)), 'RSS links must use the www host');
  const missing = manifest.map((post) => host + post.url).filter((url) => !xml.includes(`<link>${url}</link>`));
  assert.deepEqual(missing, [], 'every post in blog_index.json needs an RSS item');
});

test('the JSON feed lists every blog post in JSON Feed 1.1 format', () => {
  const feed = JSON.parse(fs.readFileSync(path.join(root, 'feed.json'), 'utf8'));

  assert.equal(feed.version, 'https://jsonfeed.org/version/1.1');
  assert.equal(feed.home_page_url, `${host}/blogs/`);
  assert.equal(feed.feed_url, `${host}/feed.json`);
  assert.equal(feed.items.length, manifest.length, 'JSON feed needs one item per post');

  for (const item of feed.items) {
    assert.ok(item.id && item.url && item.title && item.content_text && item.date_published, `incomplete item ${item.id}`);
    assert.ok(item.id.startsWith(host) && item.url.startsWith(host), 'JSON feed URLs must use the www host');
  }
  const listed = new Set(feed.items.map((item) => item.url));
  const missing = manifest.map((post) => host + post.url).filter((url) => !listed.has(url));
  assert.deepEqual(missing, [], 'every post in blog_index.json needs a JSON feed item');
});

test('the blog hub and every blog post link both feeds in the head', () => {
  const pages = ['blogs/index.html', ...manifest.map((post) => `blog/${post.slug}/index.html`)];
  const problems = [];

  for (const rel of pages) {
    const file = path.join(root, rel);
    if (!fs.existsSync(file)) continue;
    const page = fs.readFileSync(file, 'utf8');
    if (page.includes('http-equiv="refresh"')) continue;
    const head = page.split('</head>')[0];
    const rss = head.match(/<link rel="alternate" type="application\/rss\+xml"[^>]*href="([^"]+)"/g) || [];
    const json = head.match(/<link rel="alternate" type="application\/feed\+json"[^>]*href="([^"]+)"/g) || [];

    if (rss.length !== 1 || !rss[0].includes(`${host}/feed.xml`)) problems.push(`${rel}: missing RSS feed link`);
    if (json.length !== 1 || !json[0].includes(`${host}/feed.json`)) problems.push(`${rel}: missing JSON feed link`);
  }

  assert.deepEqual(problems, [], 'every blog page needs one RSS link and one JSON feed link in the head');
});
