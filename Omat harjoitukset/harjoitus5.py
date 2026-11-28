import math

leiviskat = float(input("Anna leivisköjen määrä: "))
naulat = float(input("Anna naulojen määrä: "))
luodit = float(input("Anna luotien määrä: "))

luotien_maara = (leiviskat * 20 * 32) + (naulat * 32) + luodit
massa = luotien_maara * 13.3

kilogramma = int(massa // 1000)
grammat = massa % 1000


print(f"Nykyajan mittojen mukaan: {kilogramma} kiloa, ja {grammat:.2f} grammaa.")
