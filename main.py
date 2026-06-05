import random
elements = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

length = float(input("Quantos caracteres terá a senha?"))

password = ""

for i in range(length):
    password += random.choice(elements)


print("A sua senha é: ", password)