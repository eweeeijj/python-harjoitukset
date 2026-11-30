def laske_voitto(kustannus, hinta, myydyt):
    return ((hinta - kustannus) * myydyt)

kustannus = int(input("Anna tuotteen valmistuskustannus: "))
hinta = int(input("Anna tuotteen myyntihinta: "))
myydyt = int(input("Kuinka monta tuotetta myytiin: "))

tulos = laske_voitto(kustannus, hinta, myydyt)
print(f"Kokonaisvoitto on {tulos}")

if tulos < 0:
      print("Tuotanto on tappiollista.")
else: 
        print("Tuotanto on kannattavaa!")