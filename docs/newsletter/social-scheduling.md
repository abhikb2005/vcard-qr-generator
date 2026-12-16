# Schedule the Scan & Grow social posts

The free scheduler is **Buffer**. Its Free plan has what this calendar needs:

- 3 connected channels. The calendar uses Pinterest, Instagram, and LinkedIn.
- 10 scheduled posts per channel at one time. The calendar has 10 posts for each channel.
- API access with 1 personal API key.
- Pinterest pins, Instagram carousels, and LinkedIn images are supported.

The Free plan has 1 API key and 1,000 API requests per channel in 30 days. This schedule uses a few requests per post, well below that limit.

## One-time setup (about 10 minutes)

1. Create a free Buffer account: <https://login.buffer.com/signup?product=buffer&plan=free>
2. In Buffer, go to **Settings → Channels** and connect:
   - your Pinterest account (a board is required; create one first if needed),
   - your Instagram business or creator account,
   - your LinkedIn profile or page.
3. Go to <https://publish.buffer.com/settings/api> and create a personal API key.
4. In GitHub, open the repository **Settings → Secrets and variables → Actions** and add:
   - `BUFFER_API_KEY` (required): the API key from step 3.
   - `BUFFER_ORG_ID` (only if your account has more than one Buffer organization).
   - `BUFFER_CHANNEL_PINTEREST`, `BUFFER_CHANNEL_INSTAGRAM`, `BUFFER_CHANNEL_LINKEDIN` (only if you have more than one channel on that platform).
   - `BUFFER_PINTEREST_BOARD` (only if the Pinterest account has more than one board). Use the board name or its service ID.
5. Do not put the API key in a file or commit it.

## Run the schedule

1. Open **Actions → Schedule Scan & Grow posts → Run workflow**.
2. Keep `apply` as `dry-run` and run it. Check the table: 30 posts, one per day, starting on a Monday.
3. Set `apply` to `APPLY` and run it again. Buffer will hold the posts and publish them at the chosen times.

The default is 09:00 UTC each day, starting on the next Monday. Set `start_date`, `time`, and `timezone` to change this. For example, start on `2026-12-21`, at `09:00`, in `Asia/Kolkata`.

The script skips a post when that channel already has a post at the same time, so a rerun will not make duplicates.

To run it locally instead:

```bash
export BUFFER_API_KEY="..."
python scripts/social/schedule_scan_grow.py --timezone Asia/Kolkata --start-date 2026-12-21
# Check the table, then:
python scripts/social/schedule_scan_grow.py --timezone Asia/Kolkata --start-date 2026-12-21 --apply
```

## Notes

- Instagram captions say "link in bio". Rotate your Instagram bio link to match the day's post. Buffer cannot rotate a bio link.
- Pinterest pins use the title, description, destination link, alt text, and board from the calendar.
- Instagram carousels send the slides in manifest order.
- Buffer's Free plan allows 10 queued posts per channel. Do not add other posts to these three channels while all 30 are queued.
- `assets/social/scan-and-grow/schedule-plan.csv` is a preview that starts on Monday 2026-12-21 at 09:00 UTC.
