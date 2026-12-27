name=input("Your name:")
goal=input("Your goal:")
print(name, "is going to", goal)

p=23
g=5
a=7
b=15

def make_public(g, private_key, p):
    return pow(g, private_key, p)
def make_shared(other_public, private_key, p):
    return pow(other_public, private_key, p)

A=make_public(g,a,p)
B=make_public(g,b,p)

shared_server=make_shared(B,a,p)
shared_client=make_shared(A,b,p)

print(A, B, shared_server, shared_client)

name=input("Your Name:")
goal=input("Your Goal:")
print(name, "is going to", goal)

age=int(input("Your Age:"))
print("Next Year You Will Be", age + 1)

x=int(input("First Number:"))
y=int(input("Second Number:"))
print("Sum:", x + y)
print("Difference:", x - y)

message=input("Message:"). lower()
if "urgent" in message or "bank" in message:
    print("possible scam")
else:
    print("Looks normal")

attempts=int(input("Login attempts:"))
if attempts >=5:
    print("Account Locked")
elif attempts >=3:
    print("WARNING!")
else:
    print("Try Again")


def risk_lable(score):
    if score >=80:
        return "High"
    elif score >=50:
        return "Medium"
    else:
        return "Low"
print(risk_lable(85))
print(risk_lable(50))
print(risk_lable(20))

def is_suspicious(message):
    message=message.lower()
    if "prize" in message or "password" in message:
        return True
    else:
        return False
print(is_suspicious("You won a prize:"))
print(is_suspicious("send me your password:"))
print(is_suspicious("see you at launch:"))
