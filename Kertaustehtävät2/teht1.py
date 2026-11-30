def laske_kustannus(kustannus, maara):
    return kustannus * maara

kustannus = float(input("Anna tuotteen valmistuskustannus: "))
maara = float(input("Kuinka monta tuotetta valmistetaan: "))

tulos = laske_kustannus(kustannus, maara)

print(f"Valmistuksen kokonaiskustannus on: {tulos} €")