# Stories for news-image-20261205 — ALL verified 5 December 2026 (see NEWS_RESEARCH.md).
# 3 leads + 12 panels + 25 ALSO = 40 stories. No 4-Dec stories here; those go in DATE CHECK only.
# Text budgets (measured): lead body <=100 chars / 2 lines, panel body <=88 chars / 2 lines,
# panel head <=80 chars / 2 lines, ALSO line <=62 chars / 1 line at 11px.

LEADS = [
    {
        "n": 1, "badge": "OFFICIAL", "kicker": "CHINA · FUJIAN",
        "head": "TUNNEL FIRE KILLS 26 IN FUJIAN",
        "body": "A semi-trailer caught fire in Fujian\u2019s Jikeng tunnel on Friday night; 26 people were killed.",
        "src": "Xinhua \u00b7 Euronews", "scene": "tunnel", "stat": "26 KILLED",
    },
    {
        "n": 2, "badge": "OFFICIAL", "kicker": "USA · TEXAS",
        "head": "FORT HOOD EXECUTES NIDAL HASAN",
        "body": "Executed by firing squad, dead at 1:17 p.m. CST \u2014 the first U.S. military execution since 1961.",
        "src": "U.S. Army \u00b7 AP \u00b7 BBC", "scene": "execution", "stat": "1ST SINCE 1961",
    },
    {
        "n": 3, "badge": "CONFIRMED", "kicker": "PAKISTAN · BALOCHISTAN",
        "head": "REKO DIQ GUNMEN SEIZE 30 HOSTAGES",
        "body": "Baloch gunmen hit the Barrick mine: 5 killed, 14 wounded, ~30 hostages, incl. two Australians.",
        "src": "BBC \u00b7 Reuters \u00b7 Euronews", "scene": "mine", "stat": "30 HOSTAGES",
    },
]

PANELS = [
    {
        "n": 4, "badge": "REPORTED", "kicker": "UKRAINE · KYIV",
        "head": "RUSSIAN STRIKES HIT KYIV AND KANIV",
        "body": "Friday-night strikes killed 2 in Kyiv, wounded 11+; Kaniv dam also targeted.",
        "src": "Horizon", "scene": "kyiv", "stat": "2 KILLED",
    },
    {
        "n": 5, "badge": "REPORTED", "kicker": "TUNISIA · MEDITERRANEAN",
        "head": "MIGRANT BOAT SINKS, 23 DEAD",
        "body": "A migrant boat sank off Tunisia; 23 people drowned, among them four children.",
        "src": "Horizon \u00b7 Vocemundi", "scene": "boat", "stat": "23 DEAD",
    },
    {
        "n": 6, "badge": "CLAIM", "kicker": "IRAN · STRAIT OF HORMUZ",
        "head": "IRAN CLAIMS F-16 DOWNED BY U.S. FIRE",
        "body": "Iran says the crashed jet was hit by U.S. fire Friday; the pilot was rescued.",
        "src": "One Turn \u00b7 Reuters", "scene": "jet", "stat": "CLAIM ONLY",
    },
    {
        "n": 7, "badge": "CONFIRMED", "kicker": "USA · WASHINGTON",
        "head": "BOLTON GETS SIX MONTHS IN PRISON",
        "body": "Ex-adviser Bolton, 78, jailed six months for keeping defence information.",
        "src": "Reuters \u00b7 Euronews", "scene": "gavel", "stat": "6 MONTHS",
    },
    {
        "n": 8, "badge": "CONFIRMED", "kicker": "USA · WHITE HOUSE",
        "head": "WALTZ NAMED PRESS SECRETARY",
        "body": "Trump named U.N. ambassador Waltz press secretary, from 1 January 2027.",
        "src": "Euronews \u00b7 Vocemundi", "scene": "podium", "stat": "FROM 1 JAN",
    },
    {
        "n": 9, "badge": "CONFIRMED", "kicker": "CHINA · SPACE",
        "head": "TIANWEN-2 GRABS ASTEROID SAMPLES",
        "body": "Tianwen-2 sampled asteroid 2016 HO3 from 30 m \u2014 the smallest body ever sampled.",
        "src": "SCMP", "scene": "asteroid", "stat": "30 M AWAY",
    },
    {
        "n": 10, "badge": "CONFIRMED", "kicker": "MARKETS · CRYPTO",
        "head": "BITCOIN TUMBLES 13.8% TO $41,399",
        "body": "Bitcoin fell to $41,399.77; Dow \u22120.8%, S&P \u22121.5%, Nasdaq \u22122.4%, Nikkei \u22122.7%.",
        "src": "Reuters", "scene": "bitcoin", "stat": "\u221213.8%",
    },
    {
        "n": 11, "badge": "REPORTED", "kicker": "AFRICA · GAMBIA",
        "head": "GAMBIA VOTES; BARROW SEEKS 3RD TERM",
        "body": "Gambians voted for president; incumbent Barrow seeks a third term in office.",
        "src": "Reuters", "scene": "ballot", "stat": "3RD TERM?",
    },
    {
        "n": 12, "badge": "CONFIRMED", "kicker": "SOUTH CHINA SEA",
        "head": "CHINA WATER-CANNONS PHILIPPINE SHIP",
        "body": "China\u2019s coast guard water-cannoned a Philippine ship near the Tan Suo Er Hao.",
        "src": "Reuters", "scene": "cannon", "stat": "AT SEA",
    },
    {
        "n": 13, "badge": "OFFICIAL", "kicker": "EUROPE · SPACE",
        "head": "GAIA MAPS TWO BILLION STARS",
        "body": "ESA released a new Gaia dataset mapping about two billion Milky Way stars.",
        "src": "ESA via Phys.org", "scene": "gaia", "stat": "2 BILLION",
    },
    {
        "n": 14, "badge": "CONFIRMED", "kicker": "ZAMBIA · HEALTH",
        "head": "$40 HIV SHOT ARRIVES IN ZAMBIA",
        "body": "HIV shot lenacapavir, ~100% effective, reached Zambia at ~$40 a year.",
        "src": "News Observatory", "scene": "vial", "stat": "$40 / YEAR",
    },
    {
        "n": 15, "badge": "CONFIRMED", "kicker": "USA · CALIFORNIA",
        "head": "SPACEX LOFTS 32 SENTINEL SATELLITES",
        "body": "SpaceX launched 32 European Sentinel satellites from California on Friday.",
        "src": "Reuters", "scene": "rocket", "stat": "32 UP",
    },
]

# ALSO: one line each, (source). Numbers continue 16-40.
ALSO = [
    (16, "Nvidia: Huang \u201cI do not recall\u201d at Congress", "Reuters"),
    (17, "Cognition raises $3bn+ at $78bn", "N. Observatory"),
    (18, "Alibaba Qwen4-35B-A3B, 1m-token context", "Alibaba"),
    (19, "OpenAI, Anthropic rush quantum safeguards", "Reuters"),
    (20, "MedGemma 2 public; Cloudflare post-quantum", "Google"),
    (21, "U.S. admiral warns on China orbital test", "Reuters"),
    (22, "MI6 chief warns AI risk \u201ccatastrophic\u201d", "Vocemundi"),
    (23, "S. Korea cuts Yoon\u2019s term to 23 years", "Vocemundi"),
    (24, "France deports climate academic Malm", "Vocemundi"),
    (25, "21 more infant remains found at Tuam", "asaspress"),
    (26, "Trump pardons Billie Holiday posthumously", "BBC"),
    (27, "Botswana star diamond shown ahead of sale", "asaspress"),
    (28, "France, UK condemn Kremlin fake call transcript", "Horizon"),
    (29, "Plane drops leaflets over Havana, urges vote", "Horizon"),
    (30, "OECD cuts Argentina 2026 growth to 0.8%", "Horizon"),
    (31, "Hezbollah vows open-ended Lebanon protests", "Reuters"),
    (32, "Doha Forum: al-Sharaa on Syria recovery", "Euronews"),
    (33, "India IOC approves $1.8bn green ammonia plan", "Reuters"),
    (34, "England, Iceland reach Women\u2019s World Cup", "Reuters"),
    (35, "Man City held 1\u20131 by Brentford", "Reuters"),
    (36, "Sei whale upgraded: endangered to vulnerable", "One Turn"),
    (37, "Colosseum scan: lost text may honour emperor", "One Turn"),
    (38, "Seychelles wins UN Champion of the Earth", "One Turn"),
    (39, "Ehioghae breaks 58-year Australian U20 record", "One Turn"),
    (40, "Nobel Week Lights transform Stockholm", "Euronews"),
]

DATE_CHECK = [
    ("Sarov nuclear-centre blast, 5 killed", "4 Dec"),
    ("F-16 crash in the Strait of Hormuz", "4 Dec"),
    ("U.S. BLS jobs report (\u22126,000 jobs)", "4 Dec"),
    ("Warren Buffett dies, aged 96", "2 Dec"),
    ("Michael Caine dies, aged 93", "1 Dec"),
]

NUMBERS = [
    ("26", "KILLED IN FUJIAN TUNNEL FIRE"),
    ("30", "HOSTAGES AT REKO DIQ"),
    ("23", "DEAD OFF TUNISIA"),
    ("2", "KILLED IN KYIV STRIKES"),
    ("$41,399", "BITCOIN, DOWN 13.8%"),
    ("6 MONTHS", "BOLTON\u2019S SENTENCE"),
    ("2 BILLION", "STARS IN GAIA MAP"),
    ("$40", "HIV SHOT PER YEAR"),
]

# Map pins: (story number, lat, lon, dx, dy) — dx/dy are display offsets in map px
# for clusters (Washington DC / New York / South China Sea).
PINS = [
    (1, 26.0, 118.0, 0, 0), (2, 31.1, -97.8, 0, 0), (3, 29.0, 62.0, 0, 0),
    (4, 50.4, 30.5, 0, 0), (5, 34.0, 10.0, 0, 0), (6, 26.5, 56.0, 0, 0),
    (7, 38.9, -77.0, 0, 0), (8, 38.9, -77.0, 15, -11), (9, 19.6, 110.9, 0, 0),
    (10, 40.7, -74.0, 17, 3), (11, 13.4, -16.6, 0, 0), (12, 12.0, 115.0, 15, 7),
    (13, 49.9, 8.6, 0, 0), (14, -15.4, 28.3, 0, 0), (15, 34.7, -120.6, 0, 0),
]

SENTENCE = ("A tunnel fire, an execution and a hostage siege led the day \u2014 "
            "from Kyiv to the South China Sea, markets fell, a probe touched an asteroid, "
            "and two billion stars were mapped.")
