messages= [
    {"category": "urgency", "text": "Your account will be closed today!"},
    {"category": "authority", "text": "I am calling from your bank!"},
    {"category": "urgency", "text": "send the money in the next ten minutes"},
    {"category": "secrecy", "text": "Do not tell anyone about this transfer"},
    {"category": "authority", "text": "The is the police department"},
    {"category": "safe", "text": "Your appointment is confirmed"}
]

counts= {}
for message in messages:
   category = message["category"]
   counts[category] = counts.get(category, 0) + 1
print(counts)

total=len(messages)
suspicious= total - counts.get("safe", 0)
rate = suspicious/ total

print("total:", total)
print("suspicious:", suspicious)
print("rate:", rate)