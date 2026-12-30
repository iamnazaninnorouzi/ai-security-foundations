narratives= [
    "He said I must act NOW and not tell my bank.", 
    "She promised guaranteed returns if I send crypto today.",
    "The officer said my account will be frozen unless I pay.",
    "We talked for weeks. He said keep this between us.",
    "I bought groceries and paid my normal bill.",
    "URGENT: verify your password or lose access."
]
TACTICS= {
    "urgency": ["now", "urgent", "today", "unless"],
    "secrecy": ["not tell", "between us", "keep this"],
    "authority": ["officer", "bank", "account will be frozen"],
    "guaranteed_return": ["guaranteed", "returns", "double"],
    "trust_building": ["talked for weeks", "we talked"],
    "credential_theft": ["password", "verify your"]
}
def detect(text):
    clean=text.strip().lower()
    found=[]
    for tactic, keywords in TACTICS.items():
        for word in keywords:
            if word in clean and tactic not in found:
                found.append(tactic)
    return found
for i, narrative in enumerate(narratives, start=1):
    print(i, detect(narrative))   

import csv

rows= []
for i, narrative in enumerate(narratives, start=1):
    tactics = detect(narrative)
    rows.append({
        "id": i,
        "narrative": narrative.strip(),
        "tactics": ";".join(tactics),
        "tactic_count": len(tactics),
    })

with open("coded_narratives.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["id", "narrative", "tactics", "tactic_count"]
    )
    writer.writeheader()
    writer.writerows(rows)

with open("coded_narratives.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["id"], row["tactic_count"], row["tactics"])

counts= {}
for row in rows: 
    if row["tactics"] =="":
        continue
    for tactic in row["tactics"].split(";"):
        counts[tactic]= counts.get(tactic, 0) + 1
print(counts)

total= len(rows)

for tactic, count in counts.items():
    percent= count/ total * 100
    print(tactic, count, round(percent, 1))

from itertools import combinations

pairs={}

for row in rows:
    if row["tactics"]=="":
        continue
    tactics= sorted(row["tactics"].split(";"))
    for pair in combinations(tactics,2):
        pairs[pair]= pairs.get(pair, 0) + 1 
print(pairs)