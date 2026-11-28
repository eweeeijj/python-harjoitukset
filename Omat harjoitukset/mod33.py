sukupuoli = input("Anna sukupuoli: ").strip().lower()
hemo = int(input("Anna hemoglobiiniarvo: "))

if sukupuoli == "nainen":
    if hemo < 117:
        print("Hemoglobiini on alhainen.")
    elif 117 <= hemo <= 175:
        print("Hemoglobiini on normaali.")
    elif hemo > 175:
        print("Hemoglobiini on korkea.")

elif sukupuoli == "mies": 
    if hemo < 134:
        print("Hemoglobiini on alhainen.")
    elif 134 <= hemo <= 195:
        print("Hemoglobiini on normaali.")
    elif hemo > 195:
        print("Hemoglobiini on korkea.")

else:
    print("Virheellinen valinta.")
