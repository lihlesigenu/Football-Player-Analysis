from understatapi import UnderstatClient
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

understat = UnderstatClient()

league_player_data = understat.league(league="EPL").get_player_data(season="2025")
laliga_player_data = understat.league(league="La_Liga").get_player_data(season="2025")
bundesliga_player_data = understat.league(league="Bundesliga").get_player_data(season="2025")
# player_id, player_name = league_player_data[56]["id"], league_player_data[56]["player_name"]
# print(player_id, player_name)

attackers = []
for player in league_player_data:
    if player["position"] in ["F","M","S","M S","F S"] and int(player["games"]) > 1 and (int(player["goals"]) + int(player["assists"]) > 3):
        attackers.append(player)

# for player in laliga_player_data:
#     if player["position"] in ["F","M","S","M S","F S"] and int(player["games"]) > 1 and (int(player["goals"]) + int(player["assists"]) > 4):
#         attackers.append(player)

# for player in bundesliga_player_data:
#     if player["position"] in ["F","M","S","M S","F S"] and int(player["games"]) > 1 and (int(player["goals"]) + int(player["assists"]) > 4):
#         attackers.append(player)

# for i in attackers:
#     print(i["player_name"], i["assists"])


goals_vs_xg_vs_mins = []
for player in attackers:
    ind_stats = {"Name": player["player_name"]
                 ,"Minutes": player["time"]
                 ,"Goals": int(player["goals"]) + int(player["assists"])
                  ,"Shots": int(player["shots"])
                   , "xGA": float(player["xG"]) + float(player["xA"])  }
    goals_vs_xg_vs_mins.append(ind_stats)

# print(goals_vs_xg_vs_mins)

df = pd.DataFrame(goals_vs_xg_vs_mins)
df["Minutes"] = df["Minutes"].astype(int)
df["G/A"] = df["Goals"].astype(int)
df["Shots"] = df["Shots"].astype(int)
df["xGA"] = df["xGA"].astype(float)
#print(df)

plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x="Minutes", y="xGA", size="G/A", sizes=(50, 500), size_norm=(0, df["G/A"].max() ** 0.5))
for i in range(len(df)):
    plt.text(df["Minutes"][i]+0.02, df["xGA"][i], df["Name"][i], fontsize=8)
plt.title("Minutes vs G/A (colored by xGA)")

# max_val = max(df["Minutes"].max(), df["G/A"].max())
# plt.plot([0, max_val], [0, max_val], linestyle="--", color="gray")

plt.title("Minutes vs xGA (Coloured by xGA)")
plt.xlabel("Minutes")
plt.ylabel("xGA")
plt.show()

