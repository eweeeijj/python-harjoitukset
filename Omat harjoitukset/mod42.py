tuuma = float(input("Anna tuumat: "))

while tuuma >= 0:
    cm = (tuuma * 2.54)
    print(f"{tuuma} tuumaa on {cm:.2f} senttiä.")
    tuuma = float(input("Anna tuumat: "))

print("Ohjelma loppui.")
