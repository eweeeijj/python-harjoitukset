# Tee ohjelma, joka kertoo, onko syötetty numero positiivinen, negatiivinen vai nolla

luku = int(input("Syötä luku: "))

if luku > 0:
    print("Luku on positiivinen.")
elif luku < 0:
    print("Luku on negatiivinen.")
else:
    print("Luku on nolla.")