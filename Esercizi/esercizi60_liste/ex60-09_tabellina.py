DIM = 5
griglia=[]

for r in range (DIM):
    riga = []
    for c in range (DIM):
        riga.append((r + 1) * (c + 1))
    griglia.append(riga)

for riga in griglia:
    print(riga)
print(f"{griglia[0][2]} x {griglia[3][0]} = {griglia[4][3]}")