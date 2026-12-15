const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const endpoint = 'https://vcardqrcodegenerator.com/api/v1/newsletter';
const page = 'qr-code-print-checklist.html';
const formStart = '<!-- newsletter-form:start -->';
const formEnd = '<!-- newsletter-form:end -->';
const promoStart = '<!-- checklist-promo:start -->';
const promoEnd = '<!-- checklist-promo:end -->';

function read(file) {
  return fs.readFileSync(path.join(root, file), 'utf8');
}

test('checklist page exists with canonical host, 10 checks, and newsletter form', () => {
  const html = read(page);
  assert.ok(html.includes('rel="canonical" href="https://www.vcardqrcodegenerator.com/qr-code-print-checklist.html"'));
  assert.equal((html.match(/<li>\s*<h2>/g) || []).length, 10, 'expected 10 checklist items');
  assert.ok(html.includes('The 10-Point QR Code Print Checklist'));
  assert.ok(html.includes('/vcard-qr-checker.html'));
  assert.ok(html.includes(formStart) && html.includes(formEnd), 'checklist page needs the newsletter form');
  assert.ok(html.includes('Want more QR tips like these?'));
  assert.equal(html.split('<script src="/newsletter.js" defer></script>').length - 1, 1);
});

test('home page and checker page have one checklist signup promo with the offer', () => {
  for (const file of ['index.html', 'vcard-qr-checker.html']) {
    const html = read(file);
    assert.equal(html.split(promoStart).length - 1, 1, `${file} needs one promo start marker`);
    assert.equal(html.split(promoEnd).length - 1, 1, `${file} needs one promo end marker`);
    const block = html.slice(html.indexOf(promoStart), html.indexOf(promoEnd) + promoEnd.length);
    assert.ok(block.includes('10-Point QR Code Print Checklist'), `${file} promo offer`);
    assert.ok(block.includes('href="/qr-code-print-checklist.html"'), `${file} promo checklist link`);
    assert.ok(block.includes(`action="${endpoint}"`), `${file} promo form action`);
    assert.ok(block.includes('data-newsletter-form'), `${file} promo form hook`);
    assert.ok(block.includes('name="email"') && block.includes('type="email"'), `${file} promo email input`);
    assert.ok(block.includes('data-newsletter-status'), `${file} promo status line`);
    assert.ok(block.includes('Get the checklist'), `${file} promo button text`);
    assert.ok(html.indexOf(promoEnd) < html.indexOf(formStart), `${file} promo sits above the footer form`);
  }
});

test('footer signup copy offers the checklist and links to the checklist page', () => {
  for (const file of ['index.html', 'blog/qr-code-and-vcard-guide/index.html', 'p/qr-code-for-plumber-chicago/index.html']) {
    if (!fs.existsSync(path.join(root, file))) continue;
    const html = read(file);
    const block = html.slice(html.indexOf(formStart), html.indexOf(formEnd) + formEnd.length);
    assert.ok(block.includes('Scan &amp; Grow') || block.includes('Scan & Grow'), `${file} footer copy names the newsletter`);
    assert.ok(block.includes('10-Point QR Code Print Checklist'), `${file} footer copy names the checklist`);
    assert.ok(block.includes('href="/qr-code-print-checklist.html"'), `${file} footer copy links the checklist`);
    assert.ok(block.includes('Get the checklist'), `${file} footer button text`);
  }
});

test('maintenance wiring builds the checklist page and adds it to the sitemap', () => {
  const workflow = read('.github/workflows/site-maintenance.yml');
  assert.ok(workflow.includes('python scripts/pseo/add_checklist_page.py'));
  assert.ok(workflow.includes('tests/newsletter-checklist.test.cjs'));
  assert.ok(workflow.indexOf('add_checklist_page.py') < workflow.indexOf('update_sitemap.py'), 'checklist page must exist before sitemap build');
  assert.ok(workflow.indexOf('add_checklist_page.py') < workflow.indexOf('add_newsletter_form.py'), 'promo anchors must be set before footer forms');
  const sitemapScript = read('scripts/pseo/update_sitemap.py');
  assert.ok(sitemapScript.includes('include(ROOT / "qr-code-print-checklist.html")'));
  const sitemap = read('sitemap.xml');
  assert.ok(sitemap.includes('https://www.vcardqrcodegenerator.com/qr-code-print-checklist.html'));
});
