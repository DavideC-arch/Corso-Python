num1=int(input("Inserire primo numero : "))
op=input("Inserire operazione : ")
num2=float(input("Inserire secondo numero : "))

match op:
	case"+":
		print(num1+num2)
	case "-":
		print(num1-num2)
	case "*":
		print(num1*num2)
	case "/":
		if num1 == 0 or num2 == 0:
			print("Avviso divisione per 0")
		else:	
			print(num1/num2)
	case _:	
		print("Errore operatore non valido")