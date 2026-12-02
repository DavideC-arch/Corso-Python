sec = int(input("Inserisci i secondi "))

ore = sec//60**2
resto = sec % 60**2
min = resto//60
sec = resto%60


print(f"{ore} ore, {min} minuti, {sec} secondi ")



