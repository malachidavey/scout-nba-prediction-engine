import pandas as pd


df = pd.read_csv("data/processed/games_processed.csv")

df['IS_HOME'] = df['MATCHUP'].str.contains('vs.', regex=False)

print(df[['GAME_ID', 'TEAM_ABBREVIATION', 'MATCHUP', 'IS_HOME']].head(10))

home_df = df[df['IS_HOME'] == True]
away_df = df[df['IS_HOME'] == False]

merged_df = pd.merge(home_df, away_df, on='GAME_ID', suffixes=('_HOME', '_AWAY'))

print(merged_df.shape)
print(merged_df.head(10))

merged_df.to_csv("data/processed/games_reshaped.csv", index=False)