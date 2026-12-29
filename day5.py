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