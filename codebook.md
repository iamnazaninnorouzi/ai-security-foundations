## urgency
Definition: the pressure of taking an act with time limitation and due.
Include when: the speaker pressures the person to act immediately or before a short dedaline.
Exclude when: there is a normal deadline with no pressure, threat, or rushed decision.
Example phrase: " You need to pay today before you lose your account"
Keyword cues:"now", "soon", "today", "need to", "lose"، "immediately"

## secrecy
Definition: keeping something private and confidential, not to share with others.
Include when: the speaker insists on keeping something as a secret and confidential.
Exclude when: there is a normal message asks for not revealing the password, personal information and sensitive data.
Example phrase: " Do not talk about this transfer with your bank"
Keyword cues: "Do no talk", "personal", " Do not tell"

## authority
Definition: validation of someone by their role
Include when: the speaker mentions specific people or roles like police, bank, official agents.
Exclude when: there is a normal message with verified people.
Example phrase: " Police investigation befins if you do not verify your SSN"
Keywoard cues: "police", "bank"

## guaranteed_return
Definition: reasussring of benefits and profits of taking that action in a while.
Include when: there is insists from the speaker of guarantee return in case of investing, or paying for something.
Exclude when: there is a normal message with no guaranteed-return.
Example phrase: " You can withraw $600 after 3 days with making a deposite of $50"
Keywoard cues: "refund", "guarantee", "return", "benefit"

## trust_building
Definition: making sense of trust and closeness between individuals during periods to ask for furthur in the future.
Include when: intimacy is fast, and by sharing some stories for the reason of receiving information from other side in the future.
Exclude when: there is a normal pace of intimacy and sharing insensitive information between individuals.
Example phrase: " We talk for a long time, can you venmo $1000?"
Keywoard cues: "trust", "long time"

## credential_theft
Definition: Stealing the information used to enter an account.
Include when: the speaker asks for sensitive information like password, pin, ssn.
Exclude when: there is no ask for passwords, pin or ssn.
Example phrase: "You will lose your account if you do not verify your password"
Keywoard cues: "password", "PIN", "SNN", "CVV", "DOB"





    "He said I must act NOW and not tell my bank.", 
    "She promised guaranteed returns if I send crypto today.",
    "The officer said my account will be frozen unless I pay.",
    "We talked for weeks. He said keep this between us.",
    "I bought groceries and paid my normal bill.",
    "URGENT: verify your password or lose access."


Narrative | Hand Codes | Code Output | Agree

1 | urgency, secrecy, authority | ['urgency', 'secrecy', 'authority'] |  Agree
2 | urgency, guaranteed_return | ['urgency', 'guaranteed_return'] | Agree
3 | authority, urgency | ['urgency', 'authority'] | Agree
4 | trust_building, secrecy | ['secrecy', 'trust_building'] | Agree
5 | ___ | [] | Agree
6 | urgency, credential_theft | ['urgency', 'credential_theft'] | Agree