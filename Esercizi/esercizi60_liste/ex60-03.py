dispensa = ["pasta", "riso", "olio", "sale"]

#scelta_utente = "aceto"
scelta_utente = input("Che cosa cerchi? ")

def prodotto_in_dispensa(prodotto):
    return prodotto in dispensa
    # for i in range(len(dispensa)):
    #     if prodotto == dispensa[i]:
    #         return True

if prodotto_in_dispensa(scelta_utente):
    print(f"{scelta_utente} c'è già.")
else:
    dispensa.append(scelta_utente)

print(dispensa)