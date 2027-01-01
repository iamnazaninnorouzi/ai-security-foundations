import pandas as pd

def stratified_sample(frame, per_year, seed):
    parts=[]
    for year, n in per_year.items():
        group= frame[frame["year"] == year]
        parts.append(group.sample(n=n, random_state=seed))
    return pd.concat(parts).sort_values(["year", "id"])

def replacement_queue(frame, chosen_ids, seed):
    rest = frame[~frame["id"].isin(chosen_ids)]
    return rest.sample(frac=1, random_state=seed)

practice = pd.DataFrame({
    "id": range(1 ,31),
    "year": [2023] * 10 + [2024] * 10 + [2025] * 10, 
})

first= stratified_sample(practice, {2023: 3, 2024: 3, 2025: 3}, seed = 42)
second= stratified_sample(practice, {2023: 3, 2024: 3, 2025: 3}, seed = 42)

print(first)
print("identical runs:", first.equals(second))

queue = replacement_queue(practice, first["id"], seed=7)
print("first replacment in line:")
print(queue.head(3))