import math

korkeus = float(input("Anna kulmion korkeus: "))
kanta = float(input("Anna kulmion kanta : "))
ala = kanta * korkeus 
piiri = kanta + kanta + korkeus + korkeus

print(f"Kulmion pinta-ala on: {ala:.2f}")
print(f"Kulmion piiri on : {piiri:.2f}")
