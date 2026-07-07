import random,string
l=int(input("Length:"))
chars=string.ascii_letters+string.digits+"!@#$%"
print("".join(random.choice(chars) for _ in range(l)))