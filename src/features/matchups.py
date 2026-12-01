import pandas as pd

df = pd.read_csv("data/processed/team_features.csv", parse_dates=['GAME_DATE'])
df['IS_HOME'] = df['MATCHUP'].str.contains('vs.', regex=False)

# Only keep the pre-game features, never the current game's box score
feature_cols = [c for c in df.columns if c.endswith(('_L5', '_L10', '_SEASON'))]
keep = ['GAME_ID', 'GAME_DATE', 'TEAM_ID', 'TEAM_ABBREVIATION'] + feature_cols

home = df[df['IS_HOME']][keep + ['WIN']].rename(columns={'WIN': 'HOME_WIN'})
away = df[~df['IS_HOME']][keep]

merged = pd.merge(home, away, on=['GAME_ID', 'GAME_DATE'], suffixes=('_HOME', '_AWAY'))

# Matchup differences: home minus away
for col in feature_cols:
    merged[f"{col}_DIFF"] = merged[f"{col}_HOME"] - merged[f"{col}_AWAY"]

print(merged.shape)
merged.to_csv("data/processed/matchup_features.csv", index=False)

row = merged.iloc[300]
print(row[['WIN_L5_HOME', 'WIN_L5_AWAY', 'WIN_L5_DIFF', 'HOME_WIN']])
print(merged.isnull().sum().max())