const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const read = (file) => fs.readFileSync(path.join(root, file), 'utf8');
const pricing = read('pricing.md');

const PLAN_LINES = [
  '- Price: $0',
  '- Price: $4.99 one-time',
  'Starter Batch: $9 one-time, up to 50 QR codes.',
  'Growth Batch: $19 one-time, up to 500 QR codes.',
  'Enterprise Batch: $29 one-time, unlimited QR codes.',
  'Branded Starter Batch: $11.99 one-time, up to 50 QR codes.',
  'Branded Growth Batch: $24.99 one-time, up to 500 QR codes.',
  'Branded Enterprise Batch: $39.99 one-time, unlimited QR codes.',
  'Starter: $5 per month, up to 5 editable dynamic QR codes.',
  'Growth: $9 per month, up to 50 editable dynamic QR codes.',
  'Business: $19 per month, unlimited editable dynamic QR codes.',
];

test('pricing.md lists every current plan and price', () => {
  for (const line of PLAN_LINES) {
    assert.ok(pricing.includes(line), `pricing.md is missing: ${line}`);
  }
  assert.doesNotMatch(pricing, /Standard CSV upload: free/i, 'bulk downloads are paid batches, not free');
});

test('pricing.md matches the bulk checkout and dashboard prices', () => {
  const bulk = read('bulk-qr-code.html');
  const bulkPrices = {};
  for (const match of bulk.matchAll(/(bulk_[a-z_]+):\s*\{[^}]*value:\s*([0-9.]+)/g)) {
    bulkPrices[match[1]] = match[2];
  }
  assert.deepEqual(bulkPrices, {
    bulk_starter: '9',
    bulk_growth: '19',
    bulk_enterprise: '29',
    bulk_starter_branded: '11.99',
    bulk_growth_branded: '24.99',
    bulk_enterprise_branded: '39.99',
  });

  const dashboard = read('vcard-qr-next/src/app/dashboard/DashboardClient.tsx');
  const tiers = {};
  for (const match of dashboard.matchAll(/(starter|growth|business):\s*\{\s*plan_id:\s*'[a-z]+',\s*plan_name:\s*'[A-Za-z]+',\s*value:\s*(\d+)/g)) {
    tiers[match[1]] = match[2];
  }
  assert.deepEqual(tiers, { starter: '5', growth: '9', business: '19' });

  for (const price of ['9', '19', '29', '11.99', '24.99', '39.99']) {
    assert.ok(pricing.includes(`$${price}`), `pricing.md is missing the bulk price $${price}`);
  }
  for (const name of ['Starter', 'Growth', 'Business']) {
    assert.ok(pricing.includes(`${name}: $`), `pricing.md is missing the dynamic plan ${name}`);
  }
});

test('the bulk page JSON-LD offers list every standard and branded batch', () => {
  const bulk = read('bulk-qr-code.html');
  const block = bulk.match(/<script type="application\/ld\+json">\s*(\{[\s\S]*?\})\s*<\/script>/);
  assert.ok(block, 'bulk-qr-code.html needs JSON-LD');

  const data = JSON.parse(block[1]);
  assert.equal(data.url, 'https://www.vcardqrcodegenerator.com/bulk-qr-code.html');
  const offers = Object.fromEntries(data.offers.map((offer) => [offer.name, offer.price]));
  assert.deepEqual(offers, {
    'Starter Batch': '9',
    'Growth Batch': '19',
    'Enterprise Batch': '29',
    'Branded Starter Batch': '11.99',
    'Branded Growth Batch': '24.99',
    'Branded Enterprise Batch': '39.99',
  });
});

test('the Worker pricing copy and agent docs match pricing.md', () => {
  const router = read('workers/router.js');
  const copy = router.match(/function pricingMarkdown\(\) \{\n  return `([\s\S]*?)`;\n\}/);
  assert.ok(copy, 'workers/router.js needs pricingMarkdown()');
  assert.equal(copy[1], pricing, 'the Worker pricing copy must match pricing.md');

  const llms = read('llms.txt');
  assert.ok(llms.includes('## Plans and Pricing'), 'llms.txt needs a plans section');
  for (const price of ['$4.99 one-time', '$11.99', '$24.99', '$39.99', '$19 (unlimited codes)']) {
    assert.ok(llms.includes(price), `llms.txt is missing ${price}`);
  }

  const llmsFull = read('llms-full.txt');
  assert.ok(llmsFull.includes('Bulk QR generator: one-time batches at $9'), 'llms-full.txt needs the bulk prices');
  assert.ok(llmsFull.includes('Dynamic QR dashboard: monthly plans at $5'), 'llms-full.txt needs the dynamic prices');
  assert.doesNotMatch(llmsFull, /Bulk CSV vCard QR generator: free/i, 'bulk is not free in llms-full.txt');

  const agents = read('AGENTS.md');
  assert.ok(agents.includes('Bulk QR Code: one-time batches at $9'), 'AGENTS.md needs the bulk prices');
  assert.ok(agents.includes('Dynamic QR plans: $5/mo'), 'AGENTS.md needs the dynamic prices');
  assert.doesNotMatch(agents, /Bulk QR Code: free for CSV upload/i, 'AGENTS.md must not call bulk free');

  const catalog = JSON.parse(read('.well-known/ai-catalog.json'));
  const entry = catalog.entries.find((item) => item.identifier === 'urn:air:vcardqrcodegenerator.com:doc:pricing');
  assert.ok(entry.description.includes('dynamic'), 'ai-catalog.json pricing entry must mention dynamic plans');
  assert.doesNotMatch(read('workers/router.js'), /Machine-readable pricing for free, logo, and bulk/);
});
