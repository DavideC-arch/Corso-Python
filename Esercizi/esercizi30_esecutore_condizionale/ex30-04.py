num1=int(input("Inserire primo numero : "))
op=input("Inserire operazione : ")
num2=float(input("Inserire secondo numero : "))

if op == "+" or op=="-" or op == "*" or op == "/":
	if op == "+":
		print(num1+num2)
	elif op == "-":
		print(num1-num2)
	elif op == "*":
		print(num1*num2)
	elif op == "/":
		if num1 == 0 or num2 == 0:
			print("Avviso divisione per 0")
		else:	
			print(num1/num2)
else:
	print("Errore operatore non valido")
