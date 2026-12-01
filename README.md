# FACONE Events Calendar

An unofficial, one-page calendar of the in-person events run by the
[Folk Arts Center of New England](https://www.facone.org/programs-in-person-events.html),
with subscribable calendar feeds for Google Calendar, Apple Calendar, Outlook and
any other app that accepts an iCalendar (.ics) URL.

Live at **https://erichaines.com/facone/**, short link for sharing: **https://bit.ly/faconecal**

FACONE's event information is spread across a dozen pages; this collects it in one
place and lets people subscribe to everything, or just to the series they attend.

## How it works

| File | Purpose |
|------|---------|
| `events.py` | **All the event data.** The only file to edit when the schedule changes. |
| `template.html` | The page's HTML, CSS and JavaScript. |
| `build.py` | Reads `events.py`, writes `site/`. |
| `site/` | The generated website: `index.html`, `facone.ics` (all events), and `facone-<series>.ics` (one feed per series). |

## Updating

1. Edit `events.py` (dates, notes, venues, prices). Instructions are at the top of the file.
2. Run `python build.py` (Python 3, no extra packages). It warns if a date falls on the wrong weekday for its series.
3. Upload the contents of `site/` to the web server.

Subscribed calendars pick up changes on their own: each app re-downloads the feed
periodically (Google roughly every 8–24 hours, Apple and Outlook per their own settings).
Every event has a stable ID (series + date), so edited events update in place, new ones
appear and removed ones disappear. A one-time "Download .ics" import never updates.

To take a series off the page without losing its data, add its key to `PAUSED` in
`events.py`. World Rhythms is paused this way until FAC announces a new run.

**Never delete or rename a feed file.** Subscribers are tied to the exact URL, and if it
disappears their app freezes on its last copy. A paused series still gets its feed, just
with no events in it, so subscribers' copies empty out and refill if the series returns.
`build.py` warns if `site/` holds a feed it no longer generates.

Dates with no firm schedule yet go in the `TBA` list: they appear on the page under
"Dates to be announced" but not in the feeds.

## Hosting

Any static web host works. The page works out the feed URLs from wherever it is served,
so nothing needs configuring. The server should send `.ics` files as `text/calendar`
(most do by default).

## License

The code is under the [MIT License](LICENSE).

Event information © Folk Arts Center of New England; always check
[facone.org](https://www.facone.org/) for cancellations and changes.
