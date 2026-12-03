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
