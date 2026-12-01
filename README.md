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

Subscribed calendars pick up changes on their own; Google refreshes every 12–24 hours.

To take a series off the page and out of the feeds without losing its data, add its key to
`PAUSED` in `events.py`. World Rhythms is paused this way until FAC announces a new run.

Dates with no firm schedule yet go in the `TBA` list: they appear on the page under
"Dates to be announced" but not in the feeds.

## Hosting

Any static web host works. The page works out the feed URLs from wherever it is served,
so nothing needs configuring. The server should send `.ics` files as `text/calendar`
(most do by default).

Event information © Folk Arts Center of New England; always check
[facone.org](https://www.facone.org/) for cancellations and changes.
