import pandas as pd
df = pd.read_csv("coded_narratives.csv")

binary = df["tactics"].fillna("").str.get_dummies(sep=";")
binary = binary.drop(columns=[""], errors="ignore")

print(binary)
print("column sums:", binary.sum().to_dict())

rates=(binary.sum()/ len(df)* 100).round(1)
rates.to_csv("tactic_rates.csv", header=["rate_percent"])

cooc = binary.T @ binary
cooc.to_csv("cooccurrence_matrix.csv")
print(cooc)