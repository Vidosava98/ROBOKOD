import random as r

ZeljeniBroj  = int(input("Unesi svoj zeljeni broj od 1 do 200 : "))

PronadjenBroj = False
pokusaj = 0

while not PronadjenBroj:
    pokusaj =  pokusaj + 1
    racunarNagadja = int(r.randint(1, 200))
    print("Racunarov prvi pokusaj je ", racunarNagadja)
    if racunarNagadja == ZeljeniBroj:
        PronadjenBroj = True
        print("Racunar je pogodio iz ", pokusaj, " pokusaja")
        
    
