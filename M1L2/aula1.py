import random

elements = "+-/*!&$#?=@abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

user = int(input("Quantos caracteres de senha?"))

password = ""

for i in range(user):
    password += random.choice(elements)

print(password)