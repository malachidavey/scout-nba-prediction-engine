import pandas as pd

parse_dates = ['GAME_DATE']
df = pd.read_csv("data/processed/games_processed.csv", parse_dates=parse_dates)
df = df.sort_values(by=['TEAM_ID', 'GAME_DATE'])

df['WIN'] = (df['WL'] == 'W').astype(int)
df['PTS_ALLOWED'] = df['PTS'] - df['PLUS_MINUS']  # Assuming PLUS_MINUS is the point differential for the team


def add_rolling(df, col, window):
    """Add a leakage-safe rolling mean of `col` over the previous `window` games, per team."""
    new_col = f"{col}_L{window}"
    df[new_col] = df.groupby('TEAM_ID')[col].transform(
        lambda s: s.shift(1).rolling(window).mean()
    )
    return df

def add_season_avg(df, col):
    """Add a leakage-safe season-to-date mean of `col`, per team per season."""
    new_col = f"{col}_SEASON"
    df[new_col] = df.groupby(['TEAM_ID', 'SEASON_ID'])[col].transform(
        lambda s: s.shift(1).expanding().mean()
    )
    return df

for col in ['WIN', 'PTS', 'PTS_ALLOWED', 'PLUS_MINUS']:
    for window in [5, 10]:
        df = add_rolling(df, col, window)
    df = add_season_avg(df, col)

bos = df[df['TEAM_ABBREVIATION'] == 'BOS']
print(bos[bos['SEASON_ID'] == 22019][['GAME_DATE', 'WIN', 'WIN_L5', 'WIN_SEASON']].head(3))

df.to_csv("data/processed/team_features.csv", index=False)
print("Saved", df.shape, "to data/processed/team_features.csv")