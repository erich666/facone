"""Notice when FACONE changes one of its event pages.

    python watch.py

Fetches every facone.org page this calendar is built from (the URLs in
events.py), reduces each to its visible text, and compares it with the copy
saved last time in watch/. Changed pages are saved, and a readable report of
what changed is written to watch-report.md. Nothing is changed in events.py:
a person reads the report and updates the dates.

Exit status: 0 whether or not anything changed; 1 if no page could be fetched.
The daily GitHub workflow (.github/workflows/watch.yml) commits the new copies
and opens or updates an issue with the report.
"""
import difflib
import html
import pathlib
import re
import sys
import urllib.request

from events import BASE, DATES, SERIES, TBA

ROOT = pathlib.Path(__file__).resolve().parent
SNAP = ROOT / "watch"
REPORT = ROOT / "watch-report.md"
MAX_REPORT = 60000  # GitHub issue bodies are limited to 65536 characters


def pages():
    urls = [BASE + "/programs-in-person-events.html"]
    urls += [s["url"] for s in SERIES.values()]
    urls += [e["url"] for entries in DATES.values() for e in entries if isinstance(e, dict) and "url" in e]
    urls += [t["url"] for t in TBA]
    seen, out = set(), []
    for u in urls:
        if u.startswith(BASE) and u not in seen:
            seen.add(u)
            out.append(u)
    return out


def slug(url):
    return re.sub(r"[^a-z0-9]+", "-", url[len(BASE):].lower()).strip("-") or "home"


def visible_text(page):
    """The words a visitor sees. Comments are dropped: FACONE's pages keep many
    old, hidden dates in them. Links' addresses are dropped too, because Cloudflare
    rewrites some (e-mail links) on every visit."""
    s = re.sub(r"(?s)<!--.*?-->", "", page)
    s = re.sub(r"(?is)<(script|style|noscript|nav|header|footer|head)\b.*?</\1>", "", s)
    s = re.sub(r"(?i)<br\s*/?>|</(p|h\d|li|div|tr|td|th|section|article)>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    lines = (re.sub(r"\s+", " ", line).strip() for line in s.splitlines())
    return "\n".join(line for line in lines if line) + "\n"


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; facone-calendar-watch; +https://github.com/erich666/facone)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")


def main():
    SNAP.mkdir(exist_ok=True)
    changed, new, failed = [], [], []
    texts = {}
    for url in pages():
        try:
            texts[url] = visible_text(fetch(url))
        except Exception as err:  # keep the old copy; report it
            failed.append(f"- {url}: {err}")
    ok = len(texts)
    # Lines on more than half the pages are the site's menus and footer, not event
    # details; leaving them out stops one menu edit from flagging every page.
    # That list is worked out only on days when every page loads, and saved in
    # watch/_common.txt: counting with a page missing would shift which lines are
    # "common" and make unchanged pages look changed.
    common_file = SNAP / "_common.txt"
    if not failed or not common_file.exists():
        count = {}
        for text in texts.values():
            for line in set(text.splitlines()):
                count[line] = count.get(line, 0) + 1
        common = {line for line, n in count.items() if n > ok / 2} if ok >= 4 else set()
        common_file.write_text("".join(l + "\n" for l in sorted(common)), encoding="utf-8", newline="\n")
    else:
        common = set(common_file.read_text(encoding="utf-8").splitlines())
    for url, text in texts.items():
        text = "".join(line + "\n" for line in text.splitlines() if line not in common)
        path = SNAP / f"{slug(url)}.txt"
        if not path.exists():
            new.append(url)
        else:
            old = path.read_text(encoding="utf-8")
            if old != text:
                diff = difflib.unified_diff(old.splitlines(), text.splitlines(), "before", "after", n=2, lineterm="")
                changed.append((url, "\n".join(list(diff)[2:])))
        path.write_text(text, encoding="utf-8", newline="\n")

    parts = []
    if changed:
        parts.append("FACONE changed these event pages. Lines starting with `-` were removed and "
                     "`+` were added. Update `events.py` to match, if needed.\n")
        for url, diff in changed:
            parts.append(f"### [{url[len(BASE):]}]({url})\n\n```diff\n{diff}\n```\n")
    if new:
        parts.append("First copy saved (nothing to compare yet):\n" + "\n".join(f"- {u}" for u in new) + "\n")
    if failed and (changed or not ok):
        parts.append("Could not fetch:\n" + "\n".join(failed) + "\n")
    report = "\n".join(parts)
    if len(report) > MAX_REPORT:
        report = report[:MAX_REPORT] + "\n```\n\n(Report cut short: see the commit's changes in `watch/` for the rest.)\n"
    if changed:
        REPORT.write_text(report, encoding="utf-8")
    elif REPORT.exists():
        REPORT.unlink()
    print(f"{ok} pages checked, {len(changed)} changed, {len(new)} new, {len(failed)} failed")
    for line in failed:
        print(line)
    return 1 if not ok else 0


if __name__ == "__main__":
    sys.exit(main())
