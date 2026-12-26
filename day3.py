for i in range(5,0, -1):
    print(i)
print("California, I'm coming!")

attempts=0
while attempts<3:
    print("Try again")
    attempts=attempts+1
print("Locked")

messages=[
    "URGENT your bank account is locked",
    "Hellos, how are you?",
    "You won a prize, click now!",
    "Meeting at 3 pm"
]
for message in messages:
    print(message)

suspicious=0
for message in messages:
    if"URGENT" in message or "prize" in message:
        suspicious=suspicious+1
print(suspicious)