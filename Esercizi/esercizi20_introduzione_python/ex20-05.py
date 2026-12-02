nome = input("Nome: ")
cognome = input("Cognome: ")
anno_nascita = int(input("Anno di nascita: "))
anno_attuale = 2026
citta = input("Città: ")

print(f"{"="*3} {"CARTA D'IDENTITÀ"} {"="*3}")
print(f"{"Nome:":<12}{nome} {cognome}")
print(f"{"Età:":<12}{int(anno_attuale - anno_nascita)}")
print(f"{"Città:":<12}{citta}")
