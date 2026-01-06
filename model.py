import pandas as pd

class PoissonModel:
    def __init__(self, matches: pd.DataFrame):
        self.matches = matches
        self.teams = pd.concat([matches["home"], matches["away"]]).unique()
        self.attack = {}
        self.defense = {}
        self._train()

    def _train(self):
        league_avg = self.matches[["home_goals", "away_goals"]].values.mean()

        for team in self.teams:
            team_matches = self.matches[
                (self.matches.home == team) | (self.matches.away == team)
            ]

            goals_for = team_matches.apply(
                lambda x: x.home_goals if x.home == team else x.away_goals,
                axis=1
            ).mean()

            goals_against = team_matches.apply(
                lambda x: x.away_goals if x.home == team else x.home_goals,
                axis=1
            ).mean()

            self.attack[team] = goals_for / league_avg
            self.defense[team] = goals_against / league_avg

    def expected_goals(self, home, away):
        home_xg = self.attack.get(home, 1) * self.defense.get(away, 1)
        away_xg = self.attack.get(away, 1) * self.defense.get(home, 1)
        return home_xg, away_xg
