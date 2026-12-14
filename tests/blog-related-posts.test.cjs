const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'blog_index.json'), 'utf8'));

function pageFor(post) {
  return path.join(root, 'blog', post.slug, 'index.html');
}

test('every blog post links to other posts in a related block', () => {
  const problems = [];

  for (const post of manifest) {
    const file = pageFor(post);
    if (!fs.existsSync(file)) {
      problems.push(`${post.slug}: page is missing`);
      continue;
    }
    const page = fs.readFileSync(file, 'utf8');
    if (page.includes('http-equiv="refresh"')) continue; // redirect stub

    const block = page.match(/<!-- related-posts:start -->([\s\S]*?)<!-- related-posts:end -->/);
    if (!block) {
      problems.push(`${post.slug}: no related block`);
      continue;
    }

    const links = [...block[1].matchAll(/href="(\/blog\/[^"]+)"/g)].map((match) => match[1]);
    if (links.length < 4) problems.push(`${post.slug}: only ${links.length} related links`);
    if (new Set(links).size !== links.length) problems.push(`${post.slug}: duplicate related links`);
    if (links.includes(post.url)) problems.push(`${post.slug}: links to itself`);
  }

  assert.deepEqual(problems, []);
});
