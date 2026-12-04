# A
colori = ["rosso", "verde", "blu"]
#print(colori[3])
print(colori[2])

#non stampa nulla perche prende 3 nel range lista 0,2
#si corregge cambiando la coordinata in fila 3 con un valore incluso nel range

#--------------------------------------------------------------------

# B
numeri = [10, 20, 30]
#numeri[3] = 40
caso=input("Caso: ")

if caso=="aggiungi":
    numeri.append(40)
elif caso=="sostituisci":
    numeri[2]= 40
else:
    print("Errore")
print(numeri)

#non cambia nulla perchè cerca di agire fuori la lista
#se vuole aggiungere ci vuole il comando .append
#se vuole modificare un valore deve cambiare la cordinata come nell'ex A

#--------------------------------------------------------------------

# C
numeri = [1, 2, 3]
for n in numeri:
    n = n * 2
print(numeri)   # doveva stampare [2, 4, 6]

#sta modificando solo la variabile n che è in lettura senza modificare la lista

numeri = [1, 2, 3]
i=0

for n in numeri:
    numeri[i] = n * 2
    i+=1

print(numeri)