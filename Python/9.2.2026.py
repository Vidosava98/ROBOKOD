import random

randomBroj = random.randint(1, 250)

tvojBroj = int(input("Pokusaj da pogodis koji broj je racunar zamislio!"))
pogodak = False

while pogodak != True:
    if tvojBroj == randomBroj:
        pogodak = True
    else:
       if tvojBroj > randomBroj:
           print("Racunar je zamislio manji broj od ovog!")
       else:
           print("Racunar je zamislio veci broj od ovog!")
       tvojBroj = int(input("Pokusaj da pogodis koji broj je racunar zamislio!")) 
print("Bravo pogodio si da je racunar zamislio: ", randomBroj)
