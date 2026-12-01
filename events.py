"""FACONE event data — the ONE file to edit when the schedule changes.

Then run:  python build.py
That regenerates site/index.html and the .ics feeds in site/.

Times are local Boston time (America/New_York). Dates are (year, month, day).
Data gathered from facone.org on 2026-12-01.
"""

BASE = "https://www.facone.org"

VENUES = {
    "arlington-heights": "50 Paul Revere Road, Arlington Heights, MA",
    "belmont": "365 Belmont Street, Belmont, MA",
    "carlisle": "First Religious Society (Carlisle UU Church), 27 School Street, Carlisle, MA",
    "concord": "Concord Scout House, 74 Walden Street, Concord, MA",
    "brookline": "United Parish in Coolidge Corner, 15 Marion Street, Brookline, MA",
    "scandia-dec": "St. John's Episcopal Church, 74 Pleasant Street, Arlington, MA",
    "scandia-fall": "Church of Our Saviour, Arlington, MA",
    "somerville": "Dormition of the Virgin Mary Greek Orthodox Church, 29 Central Street, Somerville, MA",
    "berlin": "12 Woodward Avenue, Berlin, MA",
    "copley": "Copley Square, Boston, MA",
}

# Series left out of the page and feeds for now (data kept below for easy revival).
# World Rhythms' fall 2026 run ended Nov 18; waiting to hear if FAC renews it.
PAUSED = {"rhythms"}

# Each series becomes a filter on the page and its own subscribable feed.
SERIES = {
    "thursday": {
        "name": "Thursday Night Folk Dancing",
        "short": "Thursday Night",
        "color": "#2a6f97",
        "url": BASE + "/programs/thursday-dance.html",
        "venue": "arlington-heights",
        "time": ("20:00", "22:30"),
        "blurb": "Experienced-level international folk dance: mostly request dancing, limited teaching.",
        "price": "$8 members / $10 non-members / $5 students (special events $10/$12/$7)",
    },
    "friday": {
        "name": "Friday Night Folk Dancing",
        "short": "Friday Night",
        "color": "#c0392b",
        "url": BASE + "/programs/friday-dance.html",
        "venue": "arlington-heights",
        "time": ("20:00", "22:30"),
        "blurb": "International folk dance with Marcie Van Cleave and guests. New dancers welcome; no partner needed.",
        "price": "$8 members / $10 non-members / $5 students (special events $10/$12/$7)",
    },
    "party": {
        "name": "Monthly Dance Party",
        "short": "Monthly Party",
        "color": "#8e44ad",
        "url": BASE + "/programs/monthly-dance-parties.html",
        "venue": "belmont",
        "time": ("20:00", "23:00"),
        "blurb": "International folk dancing with live music, in person and on Zoom.",
        "price": "$12 members / $15 general / $8 students; online free",
    },
    "waltz": {
        "name": "Mostly Waltz for Boston",
        "short": "Mostly Waltz",
        "color": "#d35400",
        "url": BASE + "/programs/mostly-waltz.html",
        "venue": "concord",
        "time": ("14:00", "17:30"),
        "blurb": "Sunday waltzing and other couple dances to live music. Lesson 2–3, open dancing 3–5:30.",
        "price": "$13 members / $15 non-members / $7 students",
    },
    "carlisle": {
        "name": "Carlisle Waltz Classes",
        "short": "Waltz Class",
        "color": "#b7950b",
        "url": BASE + "/programs/mostly-waltz-carlisle.html",
        "venue": "carlisle",
        "time": ("14:00", "16:00"),
        "blurb": "Progressive waltz classes with Tim Lamm. Lesson 2–3, practice 3–4.",
        "price": "$10 per class at the door, or series in advance",
    },
    "scandia": {
        "name": "Scandia Boston",
        "short": "Scandia",
        "color": "#1e8449",
        "url": BASE + "/programs/scandinavian-sundays-dance.html",
        "venue": "scandia-dec",
        "time": ("14:00", "17:00"),
        "blurb": "Swedish and Norwegian couple turning dances: workshop, then open dancing to live music.",
        "price": "$15 / $13 members / $7 students",
    },
    "rhythms": {
        "name": "World Rhythms: Folk Dance Across Cultures",
        "short": "World Rhythms",
        "color": "#16a085",
        "url": BASE + "/programs/world-rhythms.html",
        "venue": "brookline",
        "time": ("18:30", "20:30"),
        "blurb": "Movement and music from Europe, Asia, Africa and the Americas. All welcome.",
        "price": "$8 members / $10 general / $5 students",
    },
    "fountain": {
        "name": "Folk Dancing by the Fountain",
        "short": "Fountain",
        "color": "#6c7a1a",
        "url": BASE + "/programs/outdoor-summer-dances.html",
        "venue": "copley",
        "time": ("19:00", "21:00"),
        "blurb": "Free outdoor summer dances, Tuesday evenings in July and August. New dancers welcome; no partner needed.",
        "price": "Free (donations appreciated)",
    },
    "special": {
        "name": "Special Events",
        "short": "Special",
        "color": "#7b241c",
        "url": BASE + "/programs-in-person-events.html",
        "venue": None,
        "time": None,
        "blurb": "Annual events: New Year's Eve, Balkan Music Night, Victorian Ball and more.",
        "price": "",
    },
}

# Dates for each series. A tuple entry is (y, m, d); a dict entry overrides
# fields: date, title, note, start, end, end_date, venue, url, price.
DATES = {
    "thursday": [
        (2026, 9, 10), (2026, 9, 24), (2026, 10, 1), (2026, 10, 15), (2026, 11, 5),
        {"date": (2026, 11, 12), "note": "Live music: Romaniacs"},
        {"date": (2026, 11, 19), "note": "Yves Moreau Memorial Dance — live music: Pinewoods Band"},
        {"date": (2026, 12, 3), "note": "Live music: All Girl Band"},
        {"date": (2026, 12, 17), "note": "Live music: the Goats"},
        (2027, 1, 7), (2027, 1, 28), (2027, 2, 4), (2027, 2, 18),
        {"date": (2027, 3, 4), "note": "Live music: Zdravets"},
        (2027, 3, 18),
        {"date": (2027, 4, 1), "note": "Live music: All Girl Band"},
        (2027, 4, 15),
        {"date": (2027, 5, 6), "note": "Live music: Woodshed Band"},
        (2027, 5, 20), (2027, 6, 3), (2027, 6, 17),
    ],
    "friday": [
        (2026, 9, 18), (2026, 9, 25), (2026, 10, 2),
        {"date": (2026, 10, 16), "note": "Guest leaders: Dana Sussman & Jeanne Clifford"},
        {"date": (2026, 11, 6), "note": "Live music: Cambridge Folk Orchestra"},
        (2026, 11, 13), (2026, 12, 4), (2026, 12, 18), (2027, 1, 8),
        {"date": (2027, 1, 22), "note": "Bulgarian Night with Divi Zheni and Zornitsa (Tatiana Sarbinska, director)"},
        (2027, 2, 5),
        {"date": (2027, 2, 19), "note": "Croatian Night with Pajdaši"},
        (2027, 3, 5), (2027, 3, 19), (2027, 4, 2), (2027, 4, 16), (2027, 5, 7),
        {"date": (2027, 5, 21), "note": "Live music: All Girl Band"},
        (2027, 6, 4), (2027, 6, 11),
    ],
    "party": [
        {"date": (2026, 9, 26), "note": "Music: Hippo Birdie Two Goats (sponsored party — free admission)"},
        {"date": (2026, 10, 24), "note": "Music: All Girl Band"},
        {"date": (2026, 11, 28), "note": "Music: Pixton Wilson Wetstein"},
        {"date": (2027, 1, 30), "note": "Music: Dark Eyed Devojki"},
        {"date": (2027, 2, 27), "note": "Music: Flying Squirrel Orchestra (FAC Annual General Meeting)"},
        {"date": (2027, 3, 27), "note": "Music: Orkestar Banitsa"},
        {"date": (2027, 5, 1), "note": "Music: Shining Moon (sponsored 70th-birthday party)"},
        {"date": (2027, 6, 5), "note": "Music: Sladka — annual Mladost fundraiser"},
    ],
    "waltz": [
        {"date": (2026, 9, 20), "note": "Music: lydia ievins & Jean Monroe"},
        {"date": (2026, 10, 18), "note": "Music: Julie Metcalf & Lindsay Straw"},
        {"date": (2026, 11, 22), "note": "Music: Mary Lea, Kate Barnes, Robert Penny"},
        {"date": (2026, 12, 20), "note": "Music: Karen Axelrod, Anna Patton & Eden MacAdam-Somer"},
        (2027, 1, 24), (2027, 2, 21), (2027, 3, 14), (2027, 4, 18),
        {"date": (2027, 5, 16), "note": "Last dance of the season"},
    ],
    "carlisle": [
        {"date": (2026, 9, 12), "title": "Waltz Fundamentals: Survival Waltzing"},
        {"date": (2026, 9, 26), "title": "Waltz Fundamentals: Basic Right-Turning Waltz"},
        {"date": (2026, 10, 3), "title": "Waltz Fundamentals: More Turning and Twirls"},
        {"date": (2026, 10, 17), "title": "Waltz Fundamentals: Open Waltz and Other Variations"},
        {"date": (2026, 10, 31), "title": "Waltz Fundamentals: Endings and Social Aspects"},
        {"date": (2026, 11, 14), "title": "Cross-Step Waltz: The Basics"},
        {"date": (2026, 11, 28), "title": "Cross-Step Waltz: Grapevine Variations"},
        {"date": (2026, 12, 12), "title": "Cross-Step Waltz: Under-the-Arch Variations"},
        {"date": (2026, 12, 19), "title": "Cross-Step Waltz: Pivot Variations"},
    ],
    "scandia": [
        {"date": (2026, 10, 25), "venue": "scandia-fall", "start": "15:30", "end": "18:30",
         "note": "Teaching: Morty Isaacson & Laura Stern. Music: Brian Wilson, Marilyn Butler & Sammy Wetstein"},
        {"date": (2026, 11, 8), "venue": "scandia-fall", "start": "15:30", "end": "18:30",
         "note": "Teaching: Tom Roby & Laura Stern. Music: Brian Wilson, Marilyn Butler & Sammy Wetstein"},
        {"date": (2026, 12, 13), "note": "Teaching: Tom Roby & Laura Stern. Music: Brian Wilson, lydia ievins"},
    ],
    "rhythms": [
        (2026, 9, 16), (2026, 9, 23), (2026, 9, 30), (2026, 10, 7), (2026, 10, 14),
        (2026, 10, 21), (2026, 10, 28),
        {"date": (2026, 11, 4), "start": "19:30", "end": "21:30", "note": "Starts an hour later than usual"},
        (2026, 11, 11), (2026, 11, 18),
    ],
    # 2027 dates not announced yet. Its feed is already published, so people can
    # subscribe now and get the dates as soon as they are added here.
    "fountain": [],
    "special": [
        {"date": (2026, 12, 31), "title": "New Year's Eve Dance Party", "start": "20:30", "end": "00:30",
         "end_date": (2027, 1, 1), "venue": "belmont", "url": BASE + "/programs/new-years-eve-dance.html",
         "note": "International folk dancing with the Pinewoods Band, midnight toast; also livestreamed",
         "price": "$25 members / $30 general / $20 young person; online via the FAC Music Shop"},
        {"date": (2027, 3, 20), "title": "Balkan Music Night (38th)", "start": "18:30", "end": "23:59",
         "venue": "somerville", "url": BASE + "/balkan-music-night/",
         "note": "Annual feast of Balkan music and dance at a new venue. Performers, schedule and tickets TBA."},
    ],
}

# Recurring things FACONE has announced without firm dates yet.
# Shown on the page, but not put in the calendar feeds. Give an entry a "series" key
# (a SERIES with no dates yet) to add a "subscribe" link to that series' feed.
# Remove the entry once its dates are in DATES.
TBA = [
    {"title": "Victorian Ball", "when": "Late winter 2027 (2026 ball was March 14)", "venue": "berlin",
     "url": BASE + "/programs/victorian-ball.html",
     "note": "Nineteenth-century formal ball with Spare Parts; afternoon lesson with Chris Ricciotti."},
    {"title": "Mostly Waltz Weekend", "when": "Spring 2027 (2026 was May 16–17)", "venue": "concord",
     "url": BASE + "/programs/mostly-waltz-weekend.html",
     "note": "Weekend of waltz workshops; 2026 featured Susan de Guardiola."},
    {"title": "Folk Dancing by the Fountain", "when": "Tuesdays in July & August 2027, 7–9pm", "venue": "copley",
     "url": BASE + "/programs/outdoor-summer-dances.html", "series": "fountain",
     "note": "Free outdoor summer dance series, now in its 57th year."},
]
