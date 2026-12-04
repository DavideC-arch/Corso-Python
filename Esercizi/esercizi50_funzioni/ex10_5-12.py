def chiedi_numero(messaggio):
    return int(input(messaggio))

def commento(tentativo,segreto):
    if tentativo<segreto:
        return"Troppo basso!"
    if tentativo>segreto:
        return"Troppo alto!"
    return "Hai indovinato!"

def gioca(segreto, tentativi_max=5):
    n_tentativi=0
    while n_tentativi<tentativi_max: #and tentativo!=segreto:
        tentativo=chiedi_numero("Indovina (1-10):")
        n_tentativi+=1
        print(commento(tentativo,segreto))
        if tentativo==segreto:
            return n_tentativi
    return 0

def main():
    risultato=gioca(7)
    if risultato>0:
        print(f"Indovinato in {risultato} tentativi")
    else:
        print("Hai perso")

main()