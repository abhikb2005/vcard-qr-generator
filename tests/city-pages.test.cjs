const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const pDir = path.join(root, 'p');

const cityPages = fs
  .readdirSync(pDir, { withFileTypes: true })
  .filter((entry) => entry.isDirectory())
  .map((entry) => entry.name)
  .filter((name) => fs.existsSync(path.join(pDir, name, 'index.html')))
  .filter((name) => !['industries', '_next', '_not-found'].includes(name));

test('the city pages exist in a usable number', () => {
  assert.ok(cityPages.length >= 30, 'expected at least 30 city pages');
});

test('every city page has expanded, unique content', () => {
  const descriptions = new Map();

  for (const slug of cityPages) {
    const file = path.join(pDir, slug, 'index.html');
    const html = fs.readFileSync(file, 'utf8');

    assert.ok(
      html.includes('<!--city-expand:start-->') && html.includes('<!--city-expand:end-->'),
      `${slug} is missing the expanded content block`
    );
    assert.ok(
      /<link rel="canonical" href="https:\/\/www\.vcardqrcodegenerator\.com\/p\//.test(html),
      `${slug} canonical must use the www host`
    );
    assert.ok(
      html.includes('href="/vcard-qr-checker.html"'),
      `${slug} must link to the free QR checker`
    );
    assert.ok(html.includes('href="/p/"'), `${slug} must link back to the city hub`);

    const desc = html.match(/<meta name="description" content="([^"]*)"/);
    assert.ok(desc, `${slug} needs a meta description`);
    assert.ok(desc[1].length >= 120, `${slug} meta description is too short`);
    assert.ok(!descriptions.has(desc[1]), `${slug} shares its meta description with ${descriptions.get(desc[1])}`);
    descriptions.set(desc[1], slug);

    const schema = html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s);
    assert.ok(schema, `${slug} needs FAQ JSON-LD`);
    const data = JSON.parse(schema[1]);
    assert.equal(data['@type'], 'FAQPage', `${slug} JSON-LD must stay a FAQPage`);
    assert.ok(
      data.mainEntity.length >= 6,
      `${slug} needs at least 6 FAQ entries, found ${data.mainEntity.length}`
    );
    for (const question of data.mainEntity) {
      assert.ok(question.name && question.acceptedAnswer.text, `${slug} has an empty FAQ entry`);
    }

    const text = html
      .replace(/<script[\s\S]*?<\/script>/g, ' ')
      .replace(/<style[\s\S]*?<\/style>/g, ' ')
      .replace(/<[^>]+>/g, ' ')
      .replace(/\s+/g, ' ');
    const words = text.trim().split(' ').length;
    assert.ok(words >= 650, `${slug} needs more on-page text, found ${words} words`);
  }
});

test('the home page footer links to every city page', () => {
  const home = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  for (const slug of cityPages) {
    assert.ok(home.includes(`href="/p/${slug}/"`), `home page footer must link to /p/${slug}/`);
  }
});
