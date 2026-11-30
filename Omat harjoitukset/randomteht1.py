import random

oikea = random.randint(1, 30)
luku = int(input("Arvaa luku: "))

while luku != oikea:
    if luku > oikea:
        print("Arvasit liian suuren luvun")
    if luku < oikea:
        print("Arvasit liian pienen luvun")
    luku = int(input("Arvaa luku uudelleen: "))

print("Arvasit oikein")