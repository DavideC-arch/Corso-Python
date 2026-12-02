year = int(input("Inserire anno: "))

print(f"Anno: {year}")
if year%4 == 0 and year%100 != 0 or year%400 == 0:
	print(f"{year} è bisestile")
else:
	print(f"{year} non è bisestile")