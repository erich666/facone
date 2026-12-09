# FACONE Events Calendar

An unofficial, one-page calendar of the in-person events run by the
[Folk Arts Center of New England](https://www.facone.org/programs-in-person-events.html),
with subscribable calendar feeds for Google Calendar, Apple Calendar, Outlook and
any other app that accepts an iCalendar (.ics) URL.

Live at **https://erich666.github.io/facone/**, short link for sharing: **https://bit.ly/calfacone**
(the original address, https://erichaines.com/facone/, and the old short link
https://bit.ly/faconecal, which points to it, both redirect there).

FACONE's event information is spread across a dozen pages; this collects it in one
place and lets people subscribe to everything, or just to the series they attend.

## How it works

| File | Purpose |
|------|---------|
| `events.py` | **All the event data.** The only file to edit when the schedule changes. |
| `template.html` | The page's HTML, CSS and JavaScript. |
| `build.py` | Reads `events.py`, writes `site/`. |
| `.github/workflows/publish.yml` | Runs `build.py` and publishes `site/` to GitHub Pages on every push to `main`. |
| `watch.py`, `.github/workflows/watch.yml`, `watch/` | Daily check of FACONE's pages; see below. |
| `geocode.py`, `geocache.json`, `leaflet/` | The map; see below. |
| `icons/` | Tab and phone icons (FACONE's eight-pointed star, from [facone-org/facone-website](https://github.com/facone-org/facone-website)), copied into `site/`. |
| `site/` | The generated website (not stored in git): `index.html`, `facone.ics` (all events), and `facone-<series>.ics` (one feed per series). |

## Updating

1. Edit `events.py` (dates, notes, venues, prices). Instructions are at the top of the file.
2. Run `python build.py` (Python 3, no extra packages). It warns if a date falls on the wrong weekday for its series.
3. Open `site/index.html` to check it, then commit and push. GitHub Actions rebuilds and
   publishes the site in a minute or two (progress is on the repository's Actions tab).

You can also edit `events.py` right on github.com: committing the edit publishes it.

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

A series that hasn't announced its dates yet (Folk Dancing by the Fountain, for now) can
still be added to `SERIES` with an empty list in `DATES`. Its feed is published and offered
under Subscribe straight away, so people can subscribe early; give its `TBA` entry a
`"series"` key to add a "Subscribe now" link there. When the dates are announced, add them
to `DATES` and remove the `TBA` entry: subscribers get them automatically.

## Map

**Show map** (below the series buttons) opens a map with one dot per venue. Bigger
dots have more events, and a dot takes a series' color when only that series meets
there. Clicking a dot lists its events, and each date jumps to that event below. The
series buttons and "Show past events" filter the map too. Nothing for the map loads
until someone clicks Show map; then the map images come from OpenStreetMap.

- `build.py` finds each venue in `VENUES` (in `events.py`) on a map with `geocode.py`,
  which asks OpenStreetMap's [Nominatim](https://nominatim.org/) and saves the answer in
  `geocache.json`, so each venue is looked up only once. When you add a venue, run
  `python build.py` on your machine, check its dot, and commit `geocache.json` with
  `events.py`. (The GitHub build looks it up too, but can't save the result.)
- To fix a misplaced dot, edit its `lat`/`lon` in `geocache.json` and add
  `"manual": true`; to have a venue looked up again, delete its entry. A venue that
  can't be found is stored as `null`, and the build prints a warning.
- `leaflet/` is a copy of [Leaflet](https://leafletjs.com/) 1.9.4 (BSD 2-Clause
  license, in `leaflet/LICENSE`), copied into `site/` by the build so the page doesn't
  depend on another site for the map software.

## Noticing FACONE changes

The dates can't sensibly be read from FACONE's pages automatically: they are typed by hand,
in a different layout on each page, with old dates hidden in the page code. Instead, a
GitHub workflow checks every FACONE page this calendar uses once a day (about 6–7am
Boston time). It compares each page's visible text with the copy saved in `watch/`. When
something changed, it saves the new copy and opens an issue labelled `facone-changed`
showing the lines that changed, or adds a comment if that issue is already open.
GitHub e-mails you about it.

Then update `events.py` to match (or decide nothing needs changing) and close the issue.
To check right away, use **Run workflow** under *Watch FACONE pages* on the Actions tab,
or run `python watch.py` locally. The pages checked are the series, special-event and TBA
URLs in `events.py`, so a new series' page is watched once you add it there.

GitHub turns off scheduled workflows in a public repository after 60 days with no activity,
and e-mails the owner first. To prevent that, each daily run re-enables its own workflow,
which restarts the count. If the check ever stops anyway (no runs listed for *Watch FACONE
pages* on the Actions tab), open that workflow there and click **Enable workflow**, or push
any commit. The publishing workflow runs on every push, so the site itself is never affected.

## Hosting

GitHub Pages hosts it (Settings → Pages → Source: GitHub Actions). Any other static web
host also works: upload the contents of `site/`. The page works out the feed URLs from
wherever it is served, so nothing needs configuring. The server should send `.ics` files
as `text/calendar` (most do by default).

The site first lived at erichaines.com/facone/. The `.htaccess` file here, uploaded to that
folder on the (Apache) web server, permanently redirects everything there, feeds included, to
the new address so existing subscriptions keep working. It is not part of the GitHub site.

## License

The code is under the [MIT License](LICENSE).

Event information © Folk Arts Center of New England; always check
[facone.org](https://www.facone.org/) for cancellations and changes.
