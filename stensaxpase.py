import random

VAL=["sten", "sax", "påse"]
def vinnare(dator, spelare): #Returnerar den som vinner matchen#
    if spelare==dator:
        return "oavgjort"
    elif (
    (spelare=="sax" and dator=="påse") or
    (spelare=="påse" and dator== "sten") or
    (spelare=="sten" and dator=="sax")):
        return "Dator"                           #definerar vem somm vinner
    elif (
    (spelare=="påse" and dator=="sax") or
    (spelare=="sten" and dator== "påse") or
    (spelare=="sax" and dator=="sten")):
        return "Spelare"

def spelrunda(namn):
    while True:
        val=input(f"{namn}, du ska välja sten sax eller påse").strip().lower()
        if val in VAL:
            break
        print("Ogiltit svar")                #Hur spelrundan går till, man ska ange vilket av de tre alternativen man väljer
    dator_val=random.choice(VAL)
    print(f"Datorn valde {dator_val}")

    resultat= vinnare(val, dator_val)
    if resultat=="oavgjort":
        print("Det blev  oavgjort")
    elif resultat=="Spelare":
        print(f"{namn} vann denna omgången")            #Här räknas vinnaren ut
    elif resultat=="Dator":
        print("Datorn vann denna omgången")
    return resultat
def main():
    print("The Sten Sax Påse Tournament")
    namn=input("Vad heter du?").lower().capitalize()
    print(f"Hej {namn}, du ska spela tre stycken omgångar sten sax påse mot datorn")   #man introducerar sig

    poäng_spelare=0
    poäng_dator=0

    for runda in range (1,4):
        print()
        print(f"Omgång nummer {runda}")
        resultat=spelrunda(namn)               #Poängen delas ut till den som vinner
        if resultat=="Spelare":
            poäng_spelare+=1
        elif resultat=="Dator":
            poäng_dator+=1

    print()
    if poäng_dator>poäng_spelare:
        print(f"Slutresultat: Datorn: {poäng_dator} - {namn}: {poäng_spelare}\nDatorn vann")      #Här räknar programmet ut den som vann för att skriva dess namn först i resultatet
    elif poäng_spelare>poäng_dator:
        print(f"Slutresultat:{namn}: {poäng_spelare} - Datorn: {poäng_dator}\n{namn} vann")
    elif poäng_spelare==poäng_dator:
        print(f"Slutresultat:{namn}: {poäng_spelare} - Datorn: {poäng_dator}\nDet blev oavgjort")

    igen=input("Vill du spela igen? j/n")         #Här frågas spelaren om den vill spela igen
    if igen=="j":
        main()
    else:
        print(f"Hejdå {namn} tack för att du spela")
if __name__=="__main__":  #Används för at bestämma vad som ska köras endast när filen öppnas direkt.
    main()


