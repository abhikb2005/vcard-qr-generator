"""Add the newsletter backend wiring: Worker endpoint, KV binding, privacy note.

The signup form posts to /api/v1/newsletter on the Cloudflare Worker. This
script adds the handler and route to workers/router.js, binds the account KV
namespace in wrangler.toml, and updates the privacy policy. Each edit checks
for the existing text first, so repeat runs are no-ops.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

HANDLER = r'''
const NEWSLETTER_EMAIL_PATTERN = /^[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+$/;

function normalizeNewsletterEmail(value) {
  if (typeof value !== 'string') return '';
  const email = value.trim().toLowerCase();
  if (email.length > 254 || !NEWSLETTER_EMAIL_PATTERN.test(email)) return '';
  return email;
}

async function handleNewsletterSignup(request, env) {
  const noStore = { 'cache-control': 'no-store' };
  if (request.method !== 'POST') {
    return apiError('method_not_allowed', 'Use POST to subscribe to the newsletter.', 405, 'Send a JSON body with an email field.', {}, { ...noStore, allow: 'POST, OPTIONS' });
  }

  const contentType = String(request.headers.get('content-type') || '').toLowerCase();
  let payload = {};
  try {
    if (contentType.includes('application/json')) {
      payload = await request.json();
    } else if (contentType.includes('application/x-www-form-urlencoded')) {
      payload = Object.fromEntries(new URLSearchParams(await request.text()));
    } else {
      return apiError('unsupported_media_type', 'Send JSON or form-encoded data.', 415, 'Use content-type application/json.', {}, noStore);
    }
  } catch {
    return apiError('invalid_body', 'The request body is not valid.', 400, 'Send a JSON body with an email field.', {}, noStore);
  }

  if (!payload || typeof payload !== 'object') {
    return apiError('invalid_body', 'The request body is not valid.', 400, 'Send a JSON body with an email field.', {}, noStore);
  }

  if (typeof payload._honey === 'string' && payload._honey.trim()) {
    return json({ ok: true, subscribed: true }, 200, noStore);
  }

  const email = normalizeNewsletterEmail(payload.email);
  if (!email) {
    return apiError('invalid_email', 'Enter a valid email address.', 400, 'Use an email address such as name@example.com.', {}, noStore);
  }

  const store = env && env.SUBSCRIBERS_KV;
  if (!store) {
    return apiError('newsletter_unavailable', 'Newsletter signup is not configured.', 503, 'Set the SUBSCRIBERS_KV binding on the Worker.', {}, noStore);
  }

  const source = typeof payload.source === 'string' ? payload.source.slice(0, 200) : '';
  const record = { email, source, created_at: new Date().toISOString() };
  try {
    await store.put(`newsletter:${email}`, JSON.stringify(record), { metadata: { source } });
  } catch {
    return apiError('newsletter_unavailable', 'We could not save your email right now.', 503, 'Try again later.', {}, noStore);
  }

  return json({ ok: true, subscribed: true }, 200, noStore);
}

'''

KV_BINDING = '''# Newsletter signup storage (newsletter:<email> keys).
# Reuses the account KV namespace that the F5Bot worker also binds.
[[kv_namespaces]]
binding = "SUBSCRIBERS_KV"
id = "635f63196e834de9a4047d09eadffbbb"

'''


def patch_router() -> bool:
    path = ROOT / "workers/router.js"
    text = path.read_text(encoding="utf-8")
    changed = False
    if "async function handleNewsletterSignup" not in text:
        anchor = "export default {\n  async fetch(request, env, ctx) {"
        if anchor not in text:
            raise SystemExit("router.js: fetch handler anchor not found")
        text = text.replace(anchor, HANDLER + anchor, 1)
        changed = True
    if "apiPath === '/v1/newsletter'" not in text:
        anchor = "    if (apiPath === '/v1/health') {\n      return json({ ok: true, service: 'vcard-qr-generator-api', version: API_VERSION });\n    }\n"
        if anchor not in text:
            raise SystemExit("router.js: health route anchor not found")
        replacement = anchor + "\n    if (apiPath === '/v1/newsletter') {\n      return handleNewsletterSignup(request, env);\n    }\n"
        text = text.replace(anchor, replacement, 1)
        changed = True
    if changed:
        path.write_text(text, encoding="utf-8")
    return changed


def patch_wrangler() -> bool:
    path = ROOT / "wrangler.toml"
    text = path.read_text(encoding="utf-8")
    if "SUBSCRIBERS_KV" in text:
        return False
    marker = "# [[d1_databases]]"
    if marker not in text:
        raise SystemExit("wrangler.toml: D1 marker not found")
    text = text.replace(marker, KV_BINDING + marker, 1)
    path.write_text(text, encoding="utf-8")
    return True


def patch_privacy() -> bool:
    path = ROOT / "privacy-policy.html"
    text = path.read_text(encoding="utf-8")
    changed = False
    if "Last Updated: April 6, 2026" in text:
        text = text.replace("Last Updated: April 6, 2026", "Last Updated: December 15, 2026", 1)
        changed = True
    if "Newsletter Emails:" not in text:
        old = "                <p><strong>Analytics:</strong>"
        new = '''                <p><strong>Newsletter Emails:</strong> If you sign up for product updates, we collect your email
                    address, the page where you signed up, and the signup date, and store them in Cloudflare Workers KV.
                    We use this information only to send occasional product updates and QR code tips. We never sell or
                    share your email address. You can ask us to remove your email at any time by writing to <a
                        href="mailto:contact@vcardqrcodegenerator.com"
                        class="text-blue-600 dark:text-blue-400 hover:underline">contact@vcardqrcodegenerator.com</a>.</p>
                <p><strong>Analytics:</strong>'''
        if old not in text:
            raise SystemExit("privacy-policy.html: analytics paragraph not found")
        text = text.replace(old, new, 1)
        changed = True
    if "Cloudflare Workers KV</strong> — storage for newsletter signup emails" not in text:
        old_li = "                    <li><strong>Supabase</strong> — database and authentication</li>"
        if old_li not in text:
            raise SystemExit("privacy-policy.html: Supabase list item not found")
        text = text.replace(old_li, old_li + "\n                    <li><strong>Cloudflare Workers KV</strong> — storage for newsletter signup emails</li>", 1)
        changed = True
    if changed:
        path.write_text(text, encoding="utf-8")
    return changed


def main() -> int:
    results = {
        "router": patch_router(),
        "wrangler": patch_wrangler(),
        "privacy": patch_privacy(),
    }
    changed = [name for name, did_change in results.items() if did_change]
    print(f"Newsletter backend patched: {', '.join(changed) if changed else 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
