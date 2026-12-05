import math
import random

from data import TEAMS

# ------------- SETTINGS YOU CAN TWEAK -------------
NUMBER_OF_SIMULATIONS = 10000

# Rating for a typical newly promoted team, by the league they just joined (PPG)
PROMOTED_BASE_PPG = {
    "Premier League": 1.05,
    "Championship": 1.20,
    "League One": 1.30,
    "League Two": 1.25,
}
RELEGATED_BASE_PPG = 1.80   # rating for a typical newly relegated team
QUALITY_NUDGE = 0.3         # how much last season's quality moves a promoted team
RELEGATED_NUDGE = 0.5       # ...and a relegated team

LAST_SEASON_WEIGHT_IN_GAMES = 12   # bigger = last season matters for longer
LUCK_PER_GAME = 1.2                # randomness of a single game, in points
RATING_UNCERTAINTY = 0.30          # how unsure we are of each team's true strength

# Playoff games are close to coin flips. Bigger number = the better team is
# favoured more strongly. (A rating gap of 0.5 PPG gives roughly 62% with 1.0.)
PLAYOFF_SKILL = 1.0
TWO_LEG_BOOST = 1.3   # over two legs luck evens out a bit, so the better team gains an edge

GAMES_IN_SEASON = {
    "Premier League": 38,
    "Championship": 46,
    "League One": 46,
    "League Two": 46,
}

LEAGUE_RULES = {
    "Premier League": {"auto_up": 0, "playoff_start": None, "playoff_teams": 0, "down": 3},
    "Championship":   {"auto_up": 2, "playoff_start": 3,    "playoff_teams": 6, "down": 3},  # 3rd-8th
    "League One":     {"auto_up": 2, "playoff_start": 3,    "playoff_teams": 4, "down": 4},  # 3rd-6th
    "League Two":     {"auto_up": 3, "playoff_start": 4,    "playoff_teams": 4, "down": 2},  # 4th-7th
}

NICKNAMES = {
     "man u": "Manchester United",
     "man city": "Manchester City",
     "spurs": "Tottenham Hotspur",
     "wolves": "Wolverhampton Wanderers",
     "west ham": "West Ham United",
}


STATS = ["title", "top4", "top6", "auto", "playoffs", "playoff_win", "relegated"]

def starting_rating(team):
    """Rating (points per game) before any of this season's games are played."""
    name, league, last_points, last_games, status, now_points, now_games = team

    if status == "stayed":
        return last_points / last_games

    if last_points is None:                      # came up from non-league
        return PROMOTED_BASE_PPG[league]

    last_ppg = last_points / last_games
    if status == "promoted":
        return PROMOTED_BASE_PPG[league] + QUALITY_NUDGE * (last_ppg - 1.8)
    if status == "relegated":
        return RELEGATED_BASE_PPG + RELEGATED_NUDGE * (last_ppg - 1.0)

def current_rating(team):
    """Starting rating blended with this season's form so far."""
    name, league, last_points, last_games, status, now_points, now_games = team
    start = starting_rating(team)
    if now_games == 0:
        return start
    form_ppg = now_points / now_games
    form_weight = now_games / (now_games + LAST_SEASON_WEIGHT_IN_GAMES)
    return (1 - form_weight) * start + form_weight * form_ppg

def play_tie(team_a, team_b, ratings, two_legs):
    """One playoff game. The stronger team is favoured, but it's far from certain."""
    skill = PLAYOFF_SKILL * (TWO_LEG_BOOST if two_legs else 1.0)
    chance_a = 1 / (1 + math.exp(-skill * (ratings[team_a] - ratings[team_b])))
    if random.random() < chance_a:
        return team_a
    return team_b

def run_playoffs(qualified, ratings):
    """
    Play the playoffs. `qualified` lists the playoff teams in league order (best first).

    6 teams (Championship): 5th v 8th and 6th v 7th are one-match eliminators.
        3rd then plays the LOWEST-ranked survivor and 4th plays the other one
        (two-legged semi-finals). Then a one-match final.
    4 teams (League One / Two): 1st v 4th and 2nd v 3rd of the four, two-legged
        semi-finals, then a one-match final.
    Returns the winner.
    """
    if len(qualified) == 6:
        third, fourth, fifth, sixth, seventh, eighth = qualified
        survivor_a = play_tie(fifth, eighth, ratings, two_legs=False)
        survivor_b = play_tie(sixth, seventh, ratings, two_legs=False)

        # whoever finished lower in the league table is the "lowest-ranked" survivor
        if qualified.index(survivor_a) > qualified.index(survivor_b):
            lowest, highest = survivor_a, survivor_b
        else:
            lowest, highest = survivor_b, survivor_a

        finalist_1 = play_tie(third, lowest, ratings, two_legs=True)
        finalist_2 = play_tie(fourth, highest, ratings, two_legs=True)
    else:
        first, second, third, fourth = qualified
        finalist_1 = play_tie(first, fourth, ratings, two_legs=True)
        finalist_2 = play_tie(second, third, ratings, two_legs=True)

    return play_tie(finalist_1, finalist_2, ratings, two_legs=False)

def simulate_league(league):
    """Simulate the rest of the season many times. Returns {team: {stat: probability}}."""
    teams = [t for t in TEAMS if t[1] == league]
    rules = LEAGUE_RULES[league]
    number_of_teams = len(teams)
    counts = {t[0]: dict.fromkeys(STATS, 0) for t in teams}

    # work out each team's points so far, games left and rating once, up front
    info = []
    for t in teams:
        games_left = GAMES_IN_SEASON[league] - t[6]
        info.append((t[0], t[5], games_left, current_rating(t)))

    for _ in range(NUMBER_OF_SIMULATIONS):
        final_points = {}
        true_ratings = {}
        for name, points_now, games_left, rating in info:
            true_ratings[name] = rating + random.gauss(0, RATING_UNCERTAINTY)
            luck = random.gauss(0, LUCK_PER_GAME * math.sqrt(games_left))
            final_points[name] = points_now + games_left * true_ratings[name] + luck

        # the final table for this simulation, best team first
        table = sorted(final_points, key=final_points.get, reverse=True)

        for position, name in enumerate(table, start=1):
            c = counts[name]
            if position == 1:
                c["title"] += 1
            if position <= 4:
                c["top4"] += 1
            if position <= 6:
                c["top6"] += 1
            if position <= rules["auto_up"]:
                c["auto"] += 1
            if position > number_of_teams - rules["down"]:
                c["relegated"] += 1

        if rules["playoff_start"] is not None:
            first = rules["playoff_start"] - 1
            qualified = table[first: first + rules["playoff_teams"]]
            for name in qualified:
                counts[name]["playoffs"] += 1
            winner = run_playoffs(qualified, true_ratings)
            counts[winner]["playoff_win"] += 1

    return {name: {stat: n / NUMBER_OF_SIMULATIONS for stat, n in c.items()}
            for name, c in counts.items()}

def find_team(text):
    """Find a team from what the user typed. Returns a list of matching teams."""
    text = text.strip().lower()
    if text in NICKNAMES:
        text = NICKNAMES[text].lower()
    for t in TEAMS:                              # exact match first
        if t[0].lower() == text:
            return [t]
    return [t for t in TEAMS if text in t[0].lower()]   # then "contains"

def show_summary(team, probs):
    name, league = team[0], team[1]
    rules = LEAGUE_RULES[league]
    p = probs[name]

    print(f"\n{name} ({league})")
    print(f"  Rating: started at {starting_rating(team):.2f} points/game, "
          f"now {current_rating(team):.2f} after blending in this season's form")
    print(f"  Win the league:                {p['title'] * 100:5.1f}%")
    print(f"  Finish top 4:                  {p['top4'] * 100:5.1f}%")
    print(f"  Finish top 6:                  {p['top6'] * 100:5.1f}%")

    if rules["auto_up"] > 0:
        print(f"  Automatic promotion (top {rules['auto_up']}):   {p['auto'] * 100:5.1f}%")

    if rules["playoff_start"] is not None:
        first = rules["playoff_start"]
        last = first + rules["playoff_teams"] - 1
        print(f"  Make the playoffs ({first}-{last}):     {p['playoffs'] * 100:5.1f}%")
        print(f"  Win the playoffs (overall):    {p['playoff_win'] * 100:5.1f}%")
        if p["playoffs"] > 0:
            print(f"  Win playoffs IF they get in:   {p['playoff_win'] / p['playoffs'] * 100:5.1f}%")
        print(f"  Promoted (auto or playoffs):   {(p['auto'] + p['playoff_win']) * 100:5.1f}%")

    print(f"  Relegated (bottom {rules['down']}):         {p['relegated'] * 100:5.1f}%")


def main():
    print("English football: league outcome probabilities (2026-27)")
    print("Type a team name, or 'quit' to exit.\n")

    cache = {}   # so each league is only simulated once

    while True:
        user_input = input("Team: ")
        if user_input.strip().lower() == "quit":
            break
        if user_input.strip() == "":
            continue

        matches = find_team(user_input)
        if len(matches) == 0:
            print("I don't have that team - check the spelling.\n")
            continue
        if len(matches) > 1:
            print("Did you mean one of these?")
            for m in matches:
                print("  -", m[0])
            print()
            continue

        team = matches[0]
        if team[1] not in cache:
            cache[team[1]] = simulate_league(team[1])

        show_summary(team, cache[team[1]])
        print()


if __name__ == "__main__":
    main()
