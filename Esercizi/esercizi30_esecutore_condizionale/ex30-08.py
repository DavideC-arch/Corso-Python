username = input("Immettere nome utente: ")
password = ""

if username == "Admin":
	password = input("Immettere password: ")
	if password == "Python":
		print("Benvenuto")
	elif password == "":
		print("Annullato")
	else:
		print("Password errata")
elif username == "":
	print("Annullato")
else:
	print("Utente sconosciuto")