val = float(input("Immettere punteggio: "))

if 00<val<1.0:
	print(f"Punteggio: {val}")
	if val>=0.9:
		print("Giudizio: A")
	elif val>=0.8:
		print("Giudizio: B")
	elif val>=0.7:
		print("Giudizio: C")
	elif val>=0.6:
		print("Giudizio: D")
	else:
		print("Giudizio: F")
else:
	print("Errore valore fuori range")