const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const start = '<!-- newsletter-form:start -->';
const end = '<!-- newsletter-form:end -->';
const endpoint = 'https://vcardqrcodegenerator.com/api/v1/newsletter';

function read(file) {
  return fs.readFileSync(path.join(root, file), 'utf8');
}

function pagePaths() {
  const files = [
    'index.html',
    'blogs/index.html',
    'alternatives/index.html',
    'vcard-qr-checker.html',
    'bulk-qr-code.html',
    'logo-qr-code.html',
    'qr-code-with-logo.html',
    'dynamic-qr-code-generator.html',
    'dynamic-qr-guide.html',
    'vcard-qr-code-guide.html',
    'blog/qr-code-and-vcard-guide/index.html',
    'guides/digital-business-card-qr-code-generator/index.html',
  ];
  for (const dir of ['blog', 'p']) {
    const base = path.join(root, dir);
    const stack = [base];
    while (stack.length) {
      const current = stack.pop();
      for (const entry of fs.readdirSync(current, { withFileTypes: true })) {
        const full = path.join(current, entry.name);
        if (entry.isDirectory()) stack.push(full);
        else if (entry.name === 'index.html') files.push(path.relative(root, full).split(path.sep).join('/'));
      }
    }
  }
  return [...new Set(files)];
}

test('public content pages have one newsletter signup form block', () => {
  const pages = pagePaths();
  assert.ok(pages.length >= 140, `expected many pages, got ${pages.length}`);
  for (const page of pages) {
    const html = read(page);
    assert.equal(html.split(start).length - 1, 1, `${page} needs one start marker`);
    assert.equal(html.split(end).length - 1, 1, `${page} needs one end marker`);
    const block = html.slice(html.indexOf(start), html.indexOf(end) + end.length);
    assert.ok(block.includes(`action="${endpoint}"`), `${page} form action`);
    assert.ok(block.includes('name="email"'), `${page} email input`);
    assert.ok(block.includes('type="email"'), `${page} email type`);
    assert.ok(block.includes('required'), `${page} required email`);
    assert.ok(block.includes('name="_honey"'), `${page} honeypot`);
    assert.ok(block.includes('<script src="/newsletter.js" defer></script>'), `${page} signup script`);
    assert.ok(block.includes('href="/privacy-policy.html"'), `${page} privacy link`);
    assert.ok(html.lastIndexOf('</body>') > html.indexOf(end), `${page} block must be inside body`);
  }
});

test('newsletter script posts JSON to the signup endpoint', () => {
  const js = read('newsletter.js');
  assert.ok(js.includes(endpoint));
  assert.ok(js.includes('data-newsletter-form'));
  assert.ok(js.includes("method: 'POST'"));
  assert.ok(js.includes('newsletter_signup'));
  assert.ok(js.includes('Please enter a valid email address'));
});

test('worker exposes the newsletter endpoint with KV storage', () => {
  const router = read('workers/router.js');
  assert.ok(router.includes("apiPath === '/v1/newsletter'"));
  assert.ok(router.includes('async function handleNewsletterSignup'));
  assert.ok(router.includes('env.SUBSCRIBERS_KV'));
  assert.ok(router.includes('newsletter:${email}'));
  const wrangler = read('wrangler.toml');
  assert.ok(wrangler.includes('binding = "SUBSCRIBERS_KV"'));
});

test('privacy policy describes newsletter email storage', () => {
  const policy = read('privacy-policy.html');
  assert.ok(policy.includes('Newsletter Emails:'));
  assert.ok(policy.includes('Cloudflare Workers KV'));
});
