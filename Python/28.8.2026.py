import random
print("================================")
print("       BEKSTVO IZ ZAMKA")
print("================================")
ime = input("Kako se zoves? ")
print()
print("Zdravo,", ime + "!")
print("Zarobljen/a si u starom zamku.")
print("Pronadji kljuc i pobegni!")
print("Imas 3 zivota.")
print()
zivoti = 3
soba = 1
kljuc = False
novcici = 0
igra = True
while igra:
    print("--------------------------------")
    print("Trenutno si u sobi", soba)
    print("Zivoti:", zivoti)
    print("Novcici:", novcici)
    print("--------------------------------")
    if soba == 1:
        print("Ispred tebe su dvoja vrata.")
        print("1 - Leva vrata")
        print("2 - Desna vrata")
        izbor = input("Sta biras? ")
        if izbor == "1":
            soba = 2
        elif izbor == "2":
            soba = 3
        else:
            print("Nisi izabrao/la prava vrata.")
    elif soba == 2:
        print("U ovoj sobi vidis stari sanduk.")
        print("1 - Otvori sanduk")
        print("2 - Vrati se")
        izbor = input("Sta biras? ")
        if izbor == "1":
            print("Pronaso/la si kljuc!")
            kljuc = True
        elif izbor == "2":
            soba = 1
    elif soba == 3:
        print("Ovo je mracna soba...")
        print("1 - Istrazi sobu")
        print("2 - Vrati se")
        izbor = input("Sta biras? ")
        if izbor == "1":
            dogadjaj = random.randint(1, 2)
            if dogadjaj == 1:
                print("Ups! Aktivirao/la si zamku!")
                zivoti = zivoti - 1
            else:
                print("Pronaso/la si 20 novcica!")
                novcici = novcici + 20
        elif izbor == "2":
            soba = 1
    if zivoti <= 0:
        print()
        print("Izgubio/la si sva tri zivota!")
        print("Zamak te je pobedio.")
        igra = False
    if soba == 2 and kljuc == True:
        print()
        print("Imas kljuc!")
        print("Na kraju sobe nalaze se velika vrata.")
        izbor = input("Da li zelis da ih otkljucas? (da/ne): ")
        if izbor.lower() == "da":
            print()
            print("Cestitamo,", ime + "!")
            print("Uspeo/la si da pobegnes iz zamka!")
            print("Osvojio/la si", novcici, "novcica.")
            igra = False
print()
print("================================")
print("           KRAJ IGRE")
print("================================")
print("Hvala ti na igranju,", ime + "!")
