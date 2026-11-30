import random

luku = random.randint(1,10)

arvaus = int(input("Arvaa oikea luku: "))

while arvaus != luku:
    if arvaus > luku:
        print("Luku on liian suuri.")
    else: 
        print("Luku on liian pieni.")
    arvaus = int(input("Arvaa uudelleen: "))

print("Oikein!")

    