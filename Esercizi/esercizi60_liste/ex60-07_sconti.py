prezzi = [20, 45, 12, 80]

print(f"Prima: {prezzi}")

for i in range(len(prezzi)):
    prezzi[i] = prezzi[i] - ((prezzi[i]* 10)/100)

print(f"Dopo: {prezzi}")

print("-"*20)
#presumo che l'esercizio sottolinei che cambiando la variabile "prezzo" non stai davvero cambiando la lista ma solo il valore momentaneo
for prezzo in prezzi:
    prezzo = prezzo * 10- ((prezzi[i]* 10)/100)
print(prezzi)