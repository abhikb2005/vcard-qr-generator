# Buyer Outreach Pack (Idea 5)

Goal: contact past buyers of the logo QR code ($4.99) and bulk/dynamic plans. Ask for a review and one thing they want next. Use replies to guide the roadmap.

## Where buyer emails come from
- Dodo Payments: Payments API (`GET /payments`) returns customer email per payment.
- Supabase: `auth.users` / `profiles` table holds user emails for logged-in buyers.
- Need one of: `DODO_API_KEY`, or Supabase service role key + URL. Or export a CSV from the Dodo dashboard.

## Email 1: review + roadmap ask (send to all past buyers)

Subject: Quick question about your vCard QR code

Hi [Name],

You bought a [logo QR code / bulk pack / dynamic plan] from vCard QR Code Generator a while ago.

Two quick questions:

1. Did the code work well for you? A one-line reply or a short review on [G2 / Trustpilot / Google] would help a lot.
2. What is the one thing you wish the generator did next?

No rush. Even a one-word reply helps.

Thanks,
[Your name]
vCard QR Code Generator
https://www.vcardqrcodegenerator.com

## Email 2: follow-up (send 7 days later if no reply)

Subject: Re: Quick question about your vCard QR code

Hi [Name],

Following up on my note below. If the code worked, a quick review link is here: [review link]. If something broke, reply and I will fix it.

Thanks,
[Your name]

## What to do with replies
- Collect feature requests in a simple list. Build only what 2+ buyers ask for.
- Ask happy buyers for a public review or a short quote for the homepage.
- Tag each buyer by product (logo / bulk / dynamic) to see which sells best.

## Rules
- Send from a real address, not a no-reply.
- Send in small batches (10-20/day) to avoid spam filters.
- Stop emailing anyone who asks.
- Do not share buyer emails outside this list.