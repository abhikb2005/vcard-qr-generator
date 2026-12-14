const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const pagePath = path.join(root, 'vcard-qr-checker.html');
const preferredHost = 'https://www.vcardqrcodegenerator.com';

test('the checker page exists with all three tools and a canonical URL', () => {
  const page = fs.readFileSync(pagePath, 'utf8');

  assert.match(page, /<title>[^<]*checker/i, 'the title must name the checker');
  assert.match(page, /id="qr-file"/, 'the page needs the QR image reader');
  assert.match(page, /src="\/jsqr\.min\.js"/, 'the page must load the local QR decoder');
  assert.match(page, /id="payload"/, 'the page needs the vCard text tool');
  assert.match(page, /id="width"/, 'the page needs the print size tool');
  assert.match(
    page,
    /<link rel="canonical" href="https:\/\/www\.vcardqrcodegenerator\.com\/vcard-qr-checker\.html"/,
    'the canonical URL must use the www host'
  );
  assert.doesNotMatch(page, /name=["']robots["'][^>]*noindex/i, 'the page must not be noindex');
});

test('the QR decoder is served from the site, not a third-party CDN', () => {
  const decoderPath = path.join(root, 'jsqr.min.js');
  assert.ok(fs.existsSync(decoderPath), 'jsqr.min.js must be in the site root');
  const decoder = fs.readFileSync(decoderPath, 'utf8');
  assert.ok(decoder.length > 50000, 'the decoder file must contain the library');
  assert.match(decoder, /jsQR/, 'the decoder must expose jsQR');
});

test('the sitemap lists the checker page', () => {
  const sitemap = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');

  assert.ok(
    sitemap.includes(`${preferredHost}/vcard-qr-checker.html`),
    'the checker page must be in the sitemap'
  );
});
