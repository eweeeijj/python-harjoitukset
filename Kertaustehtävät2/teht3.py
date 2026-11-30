tuotanto = [120, 150, 90, 180, 160]


def analysoi_tuotanto(lista):
    kokonaismaara = 0
    for maara in lista:
        kokonaismaara += maara
    return kokonaismaara

yhteensa = analysoi_tuotanto(tuotanto)
keskiarvo = yhteensa /len(tuotanto)

print(f"Tuotannon kokonaismäärä : {yhteensa} kpl.")
print(f"Keskimääräinen päivätuotanto: {keskiarvo} kpl")

