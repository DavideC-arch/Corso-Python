import random

machine_choice = random.randint(1,3)
print("Scegli: 1 = Sasso, 2 = Carta, 3 = Forbice")
human_choice = int(input(">"))

print(f"Il computer ha scelto: {machine_choice}")

match machine_choice:
	case 1:
		if human_choice == 2:
			print("Hai vinto! Carta batte Sasso")
		elif human_choice == 3:
			print("Hai perso! Sasso batte Forbice")
		else:
			print("Parità")
	case 2:
		if human_choice == 3:
			print("Hai vinto! Forbice batte Carta")
		elif human_choice == 1:
			print("Hai perso! Carta batte Sasso")
		else:
			print("Parità")
	case 3:
		if human_choice == 1:
			print("Hai vinto! Sasso batte Forbice")
		elif human_choice == 2:
			print("Hai perso! Forbice batte Carta")
		else:
			print("Parità")
		
			
		
