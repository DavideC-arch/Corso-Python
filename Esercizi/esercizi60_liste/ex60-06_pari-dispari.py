numeri = [12, 7, 3, 20, 15, 8, 1]
pari = []
dispari = []

for i in numeri:
    if i%2==0:
        pari.append(i)
    else:
        dispari.append(i)

print(f"Pari: {pari} → {len(pari)} numeri")
print(f"Pari: {dispari} → {len(dispari)} numeri")
