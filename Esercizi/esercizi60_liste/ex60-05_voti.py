voti = [6, 8, 5, 9, 7, 4, 8]
max=voti[0]
min=voti[0]
somma=0

for i in voti:
    if i>max:
        max=i
    elif i<min:
        min=i
    somma+=i
    
print(f"Media: {(somma/len(voti)):.2f}")
print(f"Massimo: {max}")
print(f"Minimo: {min}")