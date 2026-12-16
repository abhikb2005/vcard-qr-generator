# Scan & Grow — social graphics

Ready-to-post images for the 30-day calendar in `docs/newsletter/30-day-post-calendar.md`.

There are **66 PNG files** for **30 posts**: 10 Pinterest pins (1000 × 1500), 10 LinkedIn squares (1200 × 1200), and 10 Instagram carousels (1080 × 1350; 46 slides total).

## How to use

- Match the day number in the file name to the day in the calendar.
- Post Instagram slides in order (`-01`, `-02`, ...).
- Captions, titles, alt text, and links are in the calendar file.
- The QR codes are real. Scene codes open https://www.vcardqrcodegenerator.com/ and checklist codes open the free 10-Point QR Code Print Checklist.
- Before posting, check each QR code with a phone camera. You can swap in your own code later.

## Files

| Day | Platform | Tip | Files | Headline |
|---|---|---|---|---|
| 1 | Pinterest | 1 | `day-01-pinterest.png` | Save your contact in one scan. |
| 2 | Instagram | 1 | `day-02-instagram-01.png`<br>`day-02-instagram-02.png`<br>`day-02-instagram-03.png`<br>`day-02-instagram-04.png`<br>`day-02-instagram-05.png` | Your card goes in a drawer. Unless it has this. |
| 3 | LinkedIn | 1 | `day-03-linkedin.png` | A simple fix for the back of your card. |
| 4 | Pinterest | 2 | `day-04-pinterest.png` | One QR code. Five places. |
| 5 | Instagram | 2 | `day-05-instagram-01.png`<br>`day-05-instagram-02.png`<br>`day-05-instagram-03.png`<br>`day-05-instagram-04.png` | Stop making a new QR code for every flyer. |
| 6 | LinkedIn | 2 | `day-06-linkedin.png` | Stop making a new QR code for every flyer. |
| 7 | Pinterest | 3 | `day-07-pinterest.png` | 3 mistakes that cost you scans. |
| 8 | Instagram | 3 | `day-08-instagram-01.png`<br>`day-08-instagram-02.png`<br>`day-08-instagram-03.png`<br>`day-08-instagram-04.png`<br>`day-08-instagram-05.png` | 3 reasons no one scans your QR code. |
| 9 | LinkedIn | 3 | `day-09-linkedin.png` | 3 reasons no one scans your QR code. |
| 10 | Pinterest | 4 | `day-10-pinterest.png` | Your shop window can take bookings. |
| 11 | Instagram | 4 | `day-11-instagram-01.png`<br>`day-11-instagram-02.png`<br>`day-11-instagram-03.png`<br>`day-11-instagram-04.png`<br>`day-11-instagram-05.png` | Your shop is closed. Your window is still working. |
| 12 | LinkedIn | 4 | `day-12-linkedin.png` | Your shop is closed. Your window can still take bookings. |
| 13 | Pinterest | 5 | `day-13-pinterest.png` | Collect leads after you pack up. |
| 14 | Instagram | 5 | `day-14-instagram-01.png`<br>`day-14-instagram-02.png`<br>`day-14-instagram-03.png`<br>`day-14-instagram-04.png` | Do not go home with a pile of paper. |
| 15 | LinkedIn | 5 | `day-15-linkedin.png` | A hundred conversations. A pile of paper. |
| 16 | Pinterest | 6 | `day-16-pinterest.png` | The 3-second QR code test. |
| 17 | Instagram | 6 | `day-17-instagram-01.png`<br>`day-17-instagram-02.png`<br>`day-17-instagram-03.png`<br>`day-17-instagram-04.png` | The 3-second test for every printed QR code. |
| 18 | LinkedIn | 6 | `day-18-linkedin.png` | The 3-second test before you print. |
| 19 | Pinterest | 7 | `day-19-pinterest.png` | Ask for reviews at the happy moment. |
| 20 | Instagram | 7 | `day-20-instagram-01.png`<br>`day-20-instagram-02.png`<br>`day-20-instagram-03.png`<br>`day-20-instagram-04.png`<br>`day-20-instagram-05.png` | Ask for reviews at the happy moment. |
| 21 | LinkedIn | 7 | `day-21-linkedin.png` | Ask for reviews when customers are happiest. |
| 22 | Pinterest | 8 | `day-22-pinterest.png` | Which QR code wins? |
| 23 | Instagram | 8 | `day-23-instagram-01.png`<br>`day-23-instagram-02.png`<br>`day-23-instagram-03.png`<br>`day-23-instagram-04.png` | Which QR code wins? |
| 24 | LinkedIn | 8 | `day-24-linkedin.png` | A scan is not a sale. Track what happens next. |
| 25 | Pinterest | 9 | `day-25-pinterest.png` | 4 QR code ideas for local shops. |
| 26 | Instagram | 9 | `day-26-instagram-01.png`<br>`day-26-instagram-02.png`<br>`day-26-instagram-03.png`<br>`day-26-instagram-04.png`<br>`day-26-instagram-05.png` | 4 QR code ideas for local shops. |
| 27 | LinkedIn | 9 | `day-27-linkedin.png` | Copy one idea this week. |
| 28 | Pinterest | 10 | `day-28-pinterest.png` | QR code or tap card? Use both. |
| 29 | Instagram | 10 | `day-29-instagram-01.png`<br>`day-29-instagram-02.png`<br>`day-29-instagram-03.png`<br>`day-29-instagram-04.png`<br>`day-29-instagram-05.png` | QR code or tap card? You may not need to pick one. |
| 30 | LinkedIn | 10 | `day-30-linkedin.png` | Use both. If one fails, the other works. |

## Rebuild

```bash
pip install pillow 'qrcode[pil]'
# Download Poppins Regular, Medium, SemiBold, and Bold to /tmp/fonts
python scripts/social/generate_scan_grow_assets.py
```

Set `FONT_DIR` to use a different font folder. Set `SOCIAL_OUT` to write the files to a different folder.
