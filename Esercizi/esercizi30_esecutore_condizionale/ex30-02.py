num1 = int(input("Inserire primo numero: "))
num2 = int(input("Inserire secondo numero: "))

if num1 != num2:
	if num1<num2:
		print(f"{num2} è maggiore")
	else:
		print(f"{num1} è maggiore")
else:
	print("In numeri sono uguali")