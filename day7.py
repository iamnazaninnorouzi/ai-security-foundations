import pandas as pd

df= pd.read_csv("coded_narratives.csv")
print(df.shape)
print(df.columns.tolist())
print(df.head())
print(df["tactic_count"].describe())

multi= df[df["tactic_count"] >=2]
print("rows with 2+ tactics:", len(multi))
print(multi[["id", "tactics", "tactic_count"]])

empty= df[df["tactic_count"]==0]
print("rows with no tactic:", len(empty))

import matplotlib.pyplot as plt

split = df.dropna(subset=["tactics"]).copy()
split["tactic_list"]= split["tactics"].str.split(";")
long= split.explode("tactic_list")
long= long[long["tactic_list"]!=""]
frequency= long["tactic_list"].value_counts()

print(frequency)

frequency.plot(kind="bar")
plt.xlabel("Tactic")
plt.ylabel("Narrative")
plt.title("Tactic frequency in 6 practice narratives")
plt.tight_layout()
plt.savefig("tactic_frequency.png", dpi=200)
print("save tactic_frequency.png")