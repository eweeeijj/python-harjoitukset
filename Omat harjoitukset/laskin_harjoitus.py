def laske(luku1, luku2, operaatio):

    if operaatio == "summa":
        return luku1 + luku2
    elif operaatio == "miinus":
        return luku1 - luku2
    elif operaatio == "kerto":
        return luku1 * luku2
    elif operaatio == "jako":
        if luku2 == 0:
            return "Nollalla ei voi jakaa."
        return luku1 / luku2
    elif operaatio == "potenssi":
        return luku1 ** luku2
    else:
        print("Tuntematon toiminto.")



luku1 = float(input("Anna ensimmäinen luku: "))
luku2 = float(input("Anna toinen luku: "))
operaatio = input("Anna haluamasi toimito: summa, miinus, kerto, jako, potenssi").lower()

tulos = laske(luku1, luku2, operaatio)
print(tulos)
