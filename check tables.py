import sqlite3
import pandas as pd

conn = sqlite3.connect('database.sqlite')
print("Opened database successfully")

player_match = pd.read_sql("SELECT * FROM player_match", conn)
print(player_match.head())

null_player_match = pd.read_sql("""
SELECT * FROM player_match
WHERE Team_ID IS NULL
""", conn)

print(null_player_match.head())

toss_desc = pd.read_sql("SELECT * FROM Match", conn)
print(toss_desc.head())

null_match = pd.read_sql("""
SELECT * FROM Match
WHERE Match_winner IS NULL
""", conn)

print(null_match.head())

conn.close()