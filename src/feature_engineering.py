# src/feature_engineering.py

import pandas as pd

def compute_team_stats(df, team_col='homeTeam.name', last_n=10):

    teams = pd.unique(df[['homeTeam.name', 'awayTeam.name']].values.ravel())
    stats_list = []

    for team in teams:
        team_df = df[(df['homeTeam.name'] == team) | (df['awayTeam.name'] == team)].copy()

        team_df = team_df.sort_values('utcDate')

        team_df['is_home'] = team_df['homeTeam.name'] == team

        team_df['goals_for'] = team_df.apply(
            lambda x: x['score.fullTime.home'] if x['is_home']
            else x['score.fullTime.away'], axis=1
        )

        team_df['goals_against'] = team_df.apply(
            lambda x: x['score.fullTime.away'] if x['is_home']
            else x['score.fullTime.home'], axis=1
        )

        # numeric win indicator
        team_df['is_win'] = (team_df['goals_for'] > team_df['goals_against']).astype(int)

        # rolling stats
        team_df['avg_goals_for'] = team_df['goals_for'].rolling(last_n, min_periods=1).mean()
        team_df['avg_goals_against'] = team_df['goals_against'].rolling(last_n, min_periods=1).mean()
        team_df['win_rate'] = team_df['is_win'].rolling(last_n, min_periods=1).mean()

        stats_list.append(team_df)

    return pd.concat(stats_list, ignore_index=True)

if __name__ == "__main__":
    df = pd.read_csv("data/live_matches.csv")
    features = compute_team_stats(df)
    features.to_csv("data/features.csv", index=False)
    print("Features saved to data/features.csv")