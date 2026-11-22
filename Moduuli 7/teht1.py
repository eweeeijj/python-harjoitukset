talvi = ("joulukuu", "tammikuu", "helmikuu")
kevat = ("maaliskuu", "huhtikuu", "toukokuu")
kesa = ("kesäkuu", "heinäkuu", "elokuu")
syksy = ("syyskuu", "lokakuu", "marraskuu")

vuodenaika = ("talvi", "kevät", "kesä", "syksy")
kuukaudet = (talvi, kevat, kesa, syksy)

kuukausi = str(input("Anna kuukauden nimi: ")).lower()

if kuukausi in talvi:
    print("Vuodenaika on talvi!")
elif kuukausi in kevat:
    print("Vuodenaika on kevät!")
elif kuukausi in kesa:
    print("Vuodenaika on kesä!")
elif kuukausi in syksy:
    print("Vuodenaika on syksy!")

