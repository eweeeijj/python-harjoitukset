lentokentat = {}

while True:
  print("Syötä uusi lentoasema, valitse 1")
  print("Hae lentoaseman tiedot, valise 2")
  print("Lopeta ohjelma, valitse 3")

  valinta = input("Anna valitsemasi toiminto : ")

  if valinta == "1":
    icao = input("Anna uuden aseman ICAO-koodi: ").upper()
    nimi = input("Anna uuden aseman nimi: ")
    lentokentat[icao] = nimi
    print("Lentoasema on tallennettu.")

  elif valinta == "2":
    icao = input("Anna haettavan lentoaseman ICAO-koodi: ").upper()
    if icao in lentokentat:
      print(f"Lentoaseman nimi on {lentokentat[icao]}.")
    else:
      print("Lentoasemaa ei löydy listalta.")

  elif valinta == "3":
    print("Lopetetaan ohjelma.")
    break

  else:
    print("Virheellinen valinta, yritä uudelleen.")

