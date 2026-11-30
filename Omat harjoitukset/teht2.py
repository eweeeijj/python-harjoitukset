
luku = int(input("Arvaa luku: "))

while luku != 23:
    if luku > 23:
        print("Arvasit liian suuren luvun.")
    elif luku < 23:
        print("Arvasit liian pienen luvun.")
    luku = int(input("Arvaa uudelleen: "))

print("Arvasit oikein!")
