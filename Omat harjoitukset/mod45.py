kayttajatunnus = "appelsiini"
salasana = "omena"
yritykset = 0

while yritykset < 5:
    tunnus = input("Anna käyttäjätunnus: ")
    sala = input("Anna salasana: ")

    if tunnus == kayttajatunnus and sala == salasana: 
            print("Tervetuloa!")
            break    
    else:
        print("Pääsy evätty, yritä uudelleen.")
        yritykset += 1

if yritykset == 5:
       print("Pääsy evätty.")
