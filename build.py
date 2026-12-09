"""Build the FACONE calendar site from events.py.

    python build.py

Writes into ./site/:
  index.html          the calendar page
  facone.ics          every event (the main subscribable feed)
  facone-<series>.ics one feed per series (e.g. facone-friday.ics)
  leaflet/            map software, loaded only when someone clicks "Show map"
  favicon.*, apple-touch-icon.png   tab and phone icons, copied from icons/

New venues are looked up on OpenStreetMap and saved in geocache.json (see geocode.py).

Upload the whole site/ folder to any web host. The page works out its own
feed URLs from wherever it is served, so nothing needs configuring.
"""
import datetime as dt
import json
import pathlib
import shutil

import geocode
from events import DATES, PAUSED, SERIES, TBA, VENUES

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "site"
TZ = "America/New_York"
WEEKDAY = {"thursday": 3, "friday": 4, "party": 5, "waltz": 6, "carlisle": 5, "scandia": 6, "rhythms": 2, "fountain": 1}


def eastern_iso(day, hhmm):
    """'2026-12-04T20:00:00-05:00': local Boston time with its UTC offset.
    US rule: daylight time from the 2nd Sunday of March to the 1st Sunday of November."""
    d = dt.date.fromisoformat(day)
    def nth_sunday(month, n):
        first = dt.date(d.year, month, 1)
        return first + dt.timedelta(days=(6 - first.weekday()) % 7 + 7 * (n - 1))
    dst = nth_sunday(3, 2) <= d < nth_sunday(11, 1)
    return f"{day}T{hhmm}:00{'-04:00' if dst else '-05:00'}"


def expand():
    events, problems = [], []
    for key, entries in DATES.items():
        if key in PAUSED:
            continue
        s = SERIES[key]
        for e in entries:
            e = {"date": e} if isinstance(e, tuple) else dict(e)
            d = dt.date(*e["date"])
            if key in WEEKDAY and d.weekday() != WEEKDAY[key]:
                problems.append(f"{key} {d}: expected weekday {WEEKDAY[key]}, got {d.strftime('%A')}")
            start, end = e.get("start"), e.get("end")
            if not start:
                start, end = s["time"]
            venue = VENUES[e.get("venue") or s["venue"]]
            events.append({
                "id": f"{key}-{d.isoformat()}",
                "series": key,
                "title": e.get("title") or s["name"],
                "date": d.isoformat(),
                "end_date": dt.date(*e["end_date"]).isoformat() if "end_date" in e else d.isoformat(),
                "start": start,
                "end": end,
                "venue": venue,
                "note": e.get("note", ""),
                "price": e.get("price", s["price"]),
                "url": e.get("url", s["url"]),
            })
    for e in events:  # for the per-event "+ Add to calendar" links
        e["start_iso"] = eastern_iso(e["date"], e["start"])
        e["end_iso"] = eastern_iso(e["end_date"], e["end"])
    events.sort(key=lambda x: (x["date"], x["start"]))
    return events, problems


# ---------- iCalendar ----------

VTIMEZONE = """BEGIN:VTIMEZONE
TZID:America/New_York
BEGIN:DAYLIGHT
TZOFFSETFROM:-0500
TZOFFSETTO:-0400
TZNAME:EDT
DTSTART:19700308T020000
RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU
END:DAYLIGHT
BEGIN:STANDARD
TZOFFSETFROM:-0400
TZOFFSETTO:-0500
TZNAME:EST
DTSTART:19701101T020000
RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU
END:STANDARD
END:VTIMEZONE""".split("\n")


def esc(text):
    return (text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n"))


def fold(line):
    """Fold to 75 octets per RFC 5545 without splitting UTF-8 characters."""
    out, cur, size = [], "", 0
    for ch in line:
        n = len(ch.encode("utf-8"))
        if size + n > (75 if not out else 74):
            out.append(cur)
            cur, size = "", 0
        cur += ch
        size += n
    out.append(cur)
    return "\r\n ".join(out)


def ics(events, name, desc):
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//FACONE community calendar//EN",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH", f"X-WR-CALNAME:{esc(name)}",
             f"X-WR-CALDESC:{esc(desc)}", f"X-WR-TIMEZONE:{TZ}",
             "REFRESH-INTERVAL;VALUE=DURATION:PT12H", "X-PUBLISHED-TTL:PT12H", *VTIMEZONE]
    for e in events:
        ds, de = e["date"].replace("-", ""), e["end_date"].replace("-", "")
        body = "\n".join(x for x in [e["note"], e["price"] and "Admission: " + e["price"],
                                     "Details: " + e["url"]] if x)
        lines += ["BEGIN:VEVENT", f"UID:{e['id']}@facone-calendar", f"DTSTAMP:{stamp}",
                  f"DTSTART;TZID={TZ}:{ds}T{e['start'].replace(':', '')}00",
                  f"DTEND;TZID={TZ}:{de}T{e['end'].replace(':', '')}00",
                  f"SUMMARY:{esc(e['title'])}", f"LOCATION:{esc(e['venue'])}",
                  f"DESCRIPTION:{esc(body)}", f"URL:{e['url']}",
                  f"CATEGORIES:{esc(SERIES[e['series']]['name'])}", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"


def main():
    events, problems = expand()
    for p in problems:
        print("WARNING:", p)
    OUT.mkdir(exist_ok=True)
    written = {"facone.ics"}
    (OUT / "facone.ics").write_bytes(ics(events, "FACONE Folk Dance Events",
                                         "Folk Arts Center of New England in-person events").encode("utf-8"))
    # Every series keeps its feed file, even when paused or between seasons, so
    # anyone subscribed sees its events vanish (and later return) instead of
    # their app hitting "not found" and freezing on a stale copy.
    # Every series that isn't paused is offered in Subscribe, even before it has dates.
    feeds = {"all": "facone.ics"}
    for key, s in SERIES.items():
        mine = [e for e in events if e["series"] == key]  # empty if paused
        fn = f"facone-{key}.ics"
        (OUT / fn).write_bytes(ics(mine, f"FACONE: {s['name']}", s["blurb"]).encode("utf-8"))
        written.add(fn)
        if key not in PAUSED:
            feeds[key] = fn
    for f in sorted(OUT.glob("*.ics")):
        if f.name not in written:
            print(f"WARNING: site/{f.name} is no longer generated. If it was ever online, people may be "
                  f"subscribed to it: put the series back in SERIES and add it to PAUSED instead.")
    # Map: one dot per venue, from saved coordinates (new venues are looked up once).
    coords = geocode.locate(sorted(VENUES.values()))
    places = {v: {"lat": c["lat"], "lon": c["lon"], "approx": c.get("approx", False)}
              for v, c in coords.items() if c}
    for v in sorted({e["venue"] for e in events} - places.keys()):
        print(f"WARNING: no map location for {v!r}; see geocache.json")
    shutil.copytree(ROOT / "leaflet", OUT / "leaflet", dirs_exist_ok=True)
    for icon in (ROOT / "icons").iterdir():  # tab and phone icons, served from the site root
        shutil.copy2(icon, OUT / icon.name)
    data = {
        "events": events,
        "places": places,
        "series": {k: {f: v[f] for f in ("name", "short", "color", "url", "blurb")}
                   for k, v in SERIES.items() if k not in PAUSED},
        "tba": [dict(t, venue=VENUES[t["venue"]]) for t in TBA],
        "feeds": feeds,
        "updated": dt.date.today().isoformat(),
    }
    page = (ROOT / "template.html").read_text(encoding="utf-8")
    page = page.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    (OUT / "index.html").write_text(page, encoding="utf-8")
    print(f"Wrote {len(events)} events, {len(feeds)} feeds, index.html -> {OUT}")


if __name__ == "__main__":
    main()
