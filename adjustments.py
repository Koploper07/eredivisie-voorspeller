def player_adjustment(team, injuries, players):
    missing = injuries[injuries.team == team]
    impact = 0.0

    for _, row in missing.iterrows():
        value = players.loc[
            players.player == row.player, "impact"
        ]
        if not value.empty:
            impact += float(value.values[0])

    return impact


def news_adjustment(team, news):
    impact = 0.0
    for item in news:
        if item["team"] == team:
            impact += float(item["impact"])
    return impact
