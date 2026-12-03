
# Each line is one team:
#   (team, league this season (2026-27), last season's points, last season's games,
#    status, points so far this season, games played so far this season)
#
# status:
#   "stayed"    - was in the same league last season
#   "promoted"  - came up from the league below (last season's points are from THAT league)
#   "relegated" - dropped down from the league above (points are from THAT league)
# Last-season numbers are the final 2025-26 tables.
# A few teams had points deducted for financial breaches. I added those points back
# (Sheffield Wednesday 18, Leicester 52, West Brom 53) because the deduction says
# nothing about how good the team is.
# York City and Rochdale came up from the National League, so they have no
# last-season points (None).
#
# "This season so far" is a SNAPSHOT of the tables on 1-3 December 2026 (before the
# Spurs v Fulham game). Teams have played
# different numbers of games, which is fine - the games-played number is used.


TEAMS = [
    # ---------------- PREMIER LEAGUE ----------------
    ("Arsenal",                "Premier League", 85, 38, "stayed",   30, 13),
    ("Manchester City",        "Premier League", 78, 38, "stayed",   26, 13),
    ("Manchester United",      "Premier League", 71, 38, "stayed",     8, 13),
    ("Aston Villa",            "Premier League", 65, 38, "stayed",   18, 13),
    ("Liverpool",              "Premier League", 60, 38, "stayed",   25, 13),
    ("AFC Bournemouth",        "Premier League", 57, 38, "stayed",   22, 13),
    ("Sunderland",             "Premier League", 54, 38, "stayed",     9, 13),
    ("Brighton & Hove Albion", "Premier League", 53, 38, "stayed",   23, 13),
    ("Brentford",              "Premier League", 53, 38, "stayed",   21, 13),
    ("Chelsea",                "Premier League", 52, 38, "stayed",   19, 13),
    ("Fulham",                 "Premier League", 52, 38, "stayed",   11, 12),
    ("Newcastle United",       "Premier League", 49, 38, "stayed",   19, 13),
    ("Everton",                "Premier League", 49, 38, "stayed",   17, 13),
    ("Leeds United",           "Premier League", 47, 38, "stayed",   20, 13),
    ("Crystal Palace",         "Premier League", 45, 38, "stayed",     7, 13),
    ("Nottingham Forest",      "Premier League", 44, 38, "stayed",   13, 13),
    ("Tottenham Hotspur",      "Premier League", 41, 38, "stayed",   18, 12),
    ("Coventry City",          "Premier League", 95, 46, "promoted", 15, 13),
    ("Ipswich Town",           "Premier League", 84, 46, "promoted", 12, 13),
    ("Hull City",              "Premier League", 73, 46, "promoted", 18, 13),

    # ---------------- CHAMPIONSHIP ----------------
    ("Millwall",               "Championship",   83, 46, "stayed",   18, 18),
    ("Southampton",            "Championship",   80, 46, "stayed",   31, 18),   # includes their 4-point deduction
    ("Middlesbrough",          "Championship",   80, 46, "stayed",   35, 18),
    ("Wrexham",                "Championship",   71, 46, "stayed",   25, 18),
    ("Derby County",           "Championship",   69, 46, "stayed",   11, 18),
    ("Norwich City",           "Championship",   65, 46, "stayed",   26, 18),
    ("Birmingham City",        "Championship",   64, 46, "stayed",   32, 18),
    ("Swansea City",           "Championship",   64, 46, "stayed",   30, 18),
    ("Bristol City",           "Championship",   62, 46, "stayed",   19, 18),
    ("Sheffield United",       "Championship",   60, 46, "stayed",   27, 18),
    ("Preston North End",      "Championship",   60, 46, "stayed",   13, 18),
    ("Queens Park Rangers",    "Championship",   58, 46, "stayed",   29, 18),
    ("Watford",                "Championship",   57, 46, "stayed",   16, 18),
    ("Stoke City",             "Championship",   55, 46, "stayed",   35, 18),
    ("Portsmouth",             "Championship",   55, 46, "stayed",   26, 18),
    ("Charlton Athletic",      "Championship",   53, 46, "stayed",   20, 18),
    ("Blackburn Rovers",       "Championship",   52, 46, "stayed",   28, 18),
    ("West Bromwich Albion",   "Championship",   53, 46, "stayed",   35, 18),
    ("West Ham United",        "Championship",   39, 38, "relegated", 27, 18),
    ("Burnley",                "Championship",   22, 38, "relegated", 14, 18),
    ("Wolverhampton Wanderers","Championship",   20, 38, "relegated", 35, 18),
    ("Lincoln City",           "Championship",  103, 46, "promoted", 16, 18),
    ("Cardiff City",           "Championship",   91, 46, "promoted", 18, 18),
    ("Bolton Wanderers",       "Championship",   75, 46, "promoted", 21, 18),

    # ---------------- LEAGUE ONE ----------------
    ("Stockport County",       "League One",     77, 46, "stayed",   35, 18),
    ("Bradford City",          "League One",     77, 46, "stayed",   28, 17),
    ("Stevenage",              "League One",     75, 46, "stayed",   21, 16),
    ("Luton Town",             "League One",     74, 46, "stayed",   31, 17),
    ("Plymouth Argyle",        "League One",     73, 46, "stayed",   25, 18),
    ("Huddersfield Town",      "League One",     67, 46, "stayed",   35, 17),
    ("Mansfield Town",         "League One",     65, 46, "stayed",   20, 16),
    ("Wycombe Wanderers",      "League One",     63, 46, "stayed",   21, 17),
    ("Reading",                "League One",     63, 46, "stayed",   25, 18),
    ("Blackpool",              "League One",     60, 46, "stayed",   14, 17),
    ("Doncaster Rovers",       "League One",     60, 46, "stayed",   16, 16),
    ("Barnsley",               "League One",     59, 46, "stayed",    10, 17),
    ("Wigan Athletic",         "League One",     56, 46, "stayed",   19, 18),
    ("Burton Albion",          "League One",     54, 46, "stayed",   21, 18),
    ("Peterborough United",    "League One",     53, 46, "stayed",   13, 16),
    ("AFC Wimbledon",          "League One",     53, 46, "stayed",   20, 17),
    ("Leyton Orient",          "League One",     52, 46, "stayed",   26, 16),
    ("Oxford United",          "League One",     47, 46, "relegated", 33, 16),
    ("Leicester City",         "League One",     52, 46, "relegated", 26, 17),
    ("Sheffield Wednesday",    "League One",     18, 46, "relegated", 27, 18),
    ("Bromley",                "League One",     87, 46, "promoted",  14, 17),
    ("Milton Keynes Dons",     "League One",     86, 46, "promoted", 24, 17),
    ("Cambridge United",       "League One",     82, 46, "promoted", 27, 17),
    ("Notts County",           "League One",     80, 46, "promoted", 16, 15),

    # ---------------- LEAGUE TWO ----------------
    ("Salford City",           "League Two",     81, 46, "stayed",   33, 17),
    ("Chesterfield",           "League Two",     79, 46, "stayed",   28, 17),
    ("Grimsby Town",           "League Two",     78, 46, "stayed",   27, 17),
    ("Barnet",                 "League Two",     76, 46, "stayed",   30, 16),
    ("Swindon Town",           "League Two",     75, 46, "stayed",   19, 17),
    ("Oldham Athletic",        "League Two",     68, 46, "stayed",   16, 17),
    ("Crewe Alexandra",        "League Two",     67, 46, "stayed",   24, 17),
    ("Colchester United",      "League Two",     66, 46, "stayed",   18, 16),
    ("Walsall",                "League Two",     65, 46, "stayed",   26, 15),
    ("Bristol Rovers",         "League Two",     62, 46, "stayed",   19, 17),
    ("Fleetwood Town",         "League Two",     61, 46, "stayed",   21, 17),
    ("Accrington Stanley",     "League Two",     53, 46, "stayed",   21, 17),
    ("Gillingham",             "League Two",     53, 46, "stayed",   24, 17),
    ("Cheltenham Town",        "League Two",     52, 46, "stayed",   24, 17),
    ("Shrewsbury Town",        "League Two",     49, 46, "stayed",   21, 17),
    ("Newport County",         "League Two",     43, 46, "stayed",   22, 17),
    ("Tranmere Rovers",        "League Two",     41, 46, "stayed",   25, 17),
    ("Crawley Town",           "League Two",     40, 46, "stayed",    14, 15),
    ("Exeter City",            "League Two",     49, 46, "relegated", 24, 17),
    ("Port Vale",              "League Two",     42, 46, "relegated", 22, 16),
    ("Rotherham United",       "League Two",     41, 46, "relegated", 16, 16),
    ("Northampton Town",       "League Two",     35, 46, "relegated", 19, 17),
    ("York City",              "League Two",   None, None, "promoted", 24, 17),
    ("Rochdale",               "League Two",   None, None, "promoted", 18, 17),
]