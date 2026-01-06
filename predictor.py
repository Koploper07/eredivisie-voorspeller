import pandas as pd
import json
from scipy.stats import poisson
from model import PoissonModel
from adjustments import player_adjustment, news_adjustment

matches = pd.read_csv("data/matches.csv")
players = pd.read_csv("data/players.csv")
injuries = pd.read_csv("data/injuries.csv")
news = json.load(open("data/news.json"))

model = PoissonModel(matches)

def predict_match(home, away):
    home_xg, away_xg = model.expected_goals(home, away)

    home_xg -= player_adjustment(home, injuries, players)
    away_xg -= player_adjustment(away, injuries, players)

    home_xg -= news_adjustment(home, news)
    away_xg -= news_adjustment(away, news)

    home_xg = max(home_xg, 0.1)
    away_xg = max(away_xg, 0.1)

    probs = {"home": 0, "draw": 0, "away": 0}

    for i in range(6):
        for j in range(6):
            p = poisson.pmf(i, home_xg) * poisson.pmf(j, away_xg)
            if i > j:
                probs["home"] += p
            elif i == j:
                probs["draw"] += p
            else:
                probs["away"] += p

    return probs
