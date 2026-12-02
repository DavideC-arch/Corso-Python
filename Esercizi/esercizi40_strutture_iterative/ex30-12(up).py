#TODO 1- aggiungere iterazione finchè utente non digita 0 , 2- gestire punteggi user e cpu progressivi 
#3- prevedere menu di scelta: A) gioca B) Statistiche C) Modalità cheating D)Modalità solo CPU E)nella modalità simulazione(CPU vs CPU) leggere discord

import random

mach_win=0
hum_win=0
battle=0

cpu1_choice = 0
cpu2_choice = 0
battle_cvc = 0
cpu_patta = 0
cpu1_win = 0
cpu2_win = 0
stat_sasso1 = 0
stat_carta2 = 0
stat_forbice3 = 0

print("A) Gioca B) Statistiche partita Utente vs CPU C) Modalità cheating D) Modalità CPU vs CPU 0) Esci")
mod=input(">")

while mod!="A" and mod!="B" and mod!="C" and mod!="D" and mod!="0":
	print("Scelta non valida")
	print("A) Gioca B) Statistiche partita C) Modalità cheating D) Modalità CPU vs CPU 0) Esci")
	mod=input(">")

while mod!="0":
	
	if mod=="A" or mod=="C":
		machine_choice = random.randint(1,3)
		if mod=="C":
			print(f"La macchina sceglie: {machine_choice}")

		print("Scegli: 1 = Sasso, 2 = Carta, 3 = Forbice")
		human_choice = int(input(">"))

		if machine_choice==human_choice:
			print("Parità")
		else:
			match machine_choice:
				
				case 1:
					if human_choice == 2:
						print("Hai vinto! Carta batte Sasso")
						hum_win=hum_win+1
					else:
						print("Hai perso! Sasso batte Forbice")
						mach_win=mach_win+1
			
				case 2:
					if human_choice == 3:
						print("Hai vinto! Forbice batte Carta")
						hum_win=hum_win+1
					else:
						print("Hai perso! Carta batte Sasso")
						mach_win=mach_win+1
				
				case 3:
					if human_choice == 1:
						print("Hai vinto! Sasso batte Forbice")
						hum_win=hum_win+1
					else:
						print("Hai perso! Forbice batte Carta")
						mach_win=mach_win+1
		battle=battle+1	
		print("Vuoi azzerare le statistiche? Y / N")
		answ=input("->")
		if answ == "Y":
				mach_win=0
				hum_win=0
				battle=0
				

	elif mod=="B":
		print("Risultati")
		print(f"Utente {hum_win} - CPU {mach_win}")	
		print(f"Numero partite {battle}")

	elif mod=="D":
		
		print("Quante partite vuoi eseguire?")
		games =int(input("-> "))
		for _ in range(games):
			cpu1_choice = random.randint(1,3)
			cpu2_choice = random.randint(1,3)

			match cpu1_choice:		
				case 1:
					if cpu2_choice == 1:
						cpu_patta = cpu_patta+1
						stat_sasso1 = stat_sasso1+1
					elif cpu2_choice == 2:
						cpu2_win=cpu2_win+1
					else:
						cpu1_win=cpu1_win+1
					stat_sasso1= stat_sasso1+1
				case 2:
					if cpu2_choice == 2:
						cpu_patta = cpu_patta+1
						stat_carta2= stat_carta2+1
					elif cpu2_choice == 3:
						cpu2_win=cpu2_win+1
					else:
						cpu1_win=cpu1_win+1
					stat_carta2= stat_carta2+1
				case 3:
					if cpu2_choice == 3:
						cpu_patta = cpu_patta+1
						stat_forbice3= stat_forbice3+1
					elif cpu2_choice == 1:
						cpu2_win=cpu2_win+1
					else:
						cpu1_win=cpu1_win+1
					stat_forbice3= stat_forbice3+1
			battle_cvc = battle_cvc+1

		print("Statistiche simulazione")
		print(f"Partite giocate: {battle_cvc}")
		print(f"Vittorie Cpu 1: {cpu1_win}")
		print(f"Vittorie Cpu 2: {cpu2_win}")
		print(f"Pareggi {cpu_patta}")
		print(f"Sasso : {stat_sasso1/games*100}%")
		print(f"Carta : {stat_carta2/games*100}%")
		print(f"Forbice : {stat_forbice3/games*100}%")
		print("-"*30)
		print("Vuoi azzerare le statistiche? Y / N")
		answ=input("->")
		if answ == "Y":
			cpu1_choice = 0
			cpu2_choice = 0
			battle_cvc = 0
			cpu_patta = 0
			cpu1_win = 0
			cpu2_win = 0
			stat_sasso1 = 0
			stat_carta2 = 0
			stat_forbice3 = 0

	print("A) Gioca B) Statistiche C) Modalità cheating D) Modalità CPU vs CPU 0) Esci")
	mod=input(">")	
			
		
