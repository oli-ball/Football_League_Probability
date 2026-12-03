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