const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const host = 'https://www.vcardqrcodegenerator.com';

const guides = [
  'vcard-qr-code-guide.html',
  'dynamic-qr-guide.html',
  'blog/qr-code-and-vcard-guide/index.html',
  'blog/how-to-scan-vcard-qr-code-android-iphone/index.html',
  'blog/phone-contact-qr-code-how-to/index.html',
  'blog/vcard-qr-code-generator/index.html',
  'blog/contact-qr-code-generator/index.html',
  'blog/add-logo-to-qr-code/index.html',
  'blog/qr-code-contact-card/index.html',
  'blog/vcard-qr-code/index.html',
  'blog/bulk-vcard-qr-codes-from-csv/index.html',
  'blog/generate-bulk-vcard-qr-codes-from-excel/index.html',
  'blog/email-vcard-qr-code-generator/index.html',
  'blog/vcard-export-guide/index.html',
  'blog/vcard-qr-code-download-guide/index.html',
  'blog/contact-qr-code-printing-guide/index.html',
];

function howtoBlocks(html) {
  const blocks = [];
  const pattern = /<script type="application\/ld\+json">\s*([\s\S]*?)\s*<\/script>/g;
  for (const match of html.matchAll(pattern)) {
    try {
      const data = JSON.parse(match[1]);
      if (data['@type'] === 'HowTo') blocks.push({ raw: match[1], data });
    } catch {
      // Other JSON-LD blocks are covered by their own checks.
    }
  }
  return blocks;
}

test('every step-by-step guide has one valid HowTo JSON-LD block', () => {
  for (const guide of guides) {
    const html = fs.readFileSync(path.join(root, guide), 'utf8');
    assert.equal(
      (html.match(/<!-- howto-schema:start -->/g) || []).length,
      1,
      `${guide} needs one howto-schema marker`
    );

    const blocks = howtoBlocks(html);
    assert.equal(blocks.length, 1, `${guide} needs one HowTo JSON-LD block`);

    const { data } = blocks[0];
    assert.equal(data['@context'], 'https://schema.org', `${guide} needs the schema.org context`);
    assert.ok(data.name && data.description, `${guide} needs a HowTo name and description`);
    assert.ok(Array.isArray(data.step) && data.step.length >= 3, `${guide} needs at least 3 steps`);
    for (const step of data.step) {
      assert.equal(step['@type'], 'HowToStep', `${guide} step must be a HowToStep`);
      assert.ok(step.name && step.text, `${guide} step needs a name and text`);
    }

    const canonical = html.match(/<link rel="canonical" href="([^"]+)"/);
    assert.ok(canonical, `${guide} needs a canonical link`);
    assert.equal(data.url, canonical[1], `${guide} HowTo url must match the canonical www URL`);
    assert.ok(data.url.startsWith(host + '/'), `${guide} HowTo url must use the www host`);
  }
});

test('pages without step-by-step instructions do not get HowTo schema', () => {
  for (const page of ['index.html', 'blogs/index.html', 'alternatives/index.html']) {
    const html = fs.readFileSync(path.join(root, page), 'utf8');
    assert.doesNotMatch(html, /<!-- howto-schema:start -->/, `${page} should not have HowTo schema`);
    assert.equal(howtoBlocks(html).length, 0, `${page} should not have HowTo JSON-LD`);
  }
});
