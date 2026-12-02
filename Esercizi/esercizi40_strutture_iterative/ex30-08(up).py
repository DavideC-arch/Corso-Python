username = input("Immettere nome utente: ")

if username == "Admin":
	for i in range (3):
		password = input("Immettere password: ")
		if password == "Python":
			print("Benvenuto")
			break
		elif password == "":
			print("Annullato")
			break
		else:
			print("Password errata")
elif username == "":
	print("Annullato")
else:
	print("Utente sconosciuto")