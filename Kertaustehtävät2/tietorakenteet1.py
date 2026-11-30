hedelmat = {
    "omena" : 0.99,
    "päärynä" : 2.99,
    "appelsiini" : 1.99,
    "kiivi" : 3.99
}

yhteishinta = 0.0

while True:

    haluttu = input("Anna hedelmän nimi, jonka hinnan haluat tarkistaa: ").lower()

    if haluttu == "": 
         break

    if haluttu in hedelmat:
        yhteishinta += hedelmat[haluttu]
        print(f"{haluttu} hinta on {hedelmat[haluttu]} €. Yhteishinta on {yhteishinta}€")

    else: 
        print(f"Haluamaasi hedelmää, {haluttu}, ei löydy listalta.") 
        lisays = input("Haluatko lisätä sen listaan? KYLLÄ / EI: ").lower()

        if lisays == "kyllä":
                uusi = float(input(f"Anna {haluttu} hinta: "))
                hedelmat[haluttu] = uusi
                yhteishinta += uusi
                print(f"{haluttu} lisätty listaan!")

print("Päivitetty lista:")
for hedelma, hinta in hedelmat.items():
     print(f"{hedelma} : {hinta}")
