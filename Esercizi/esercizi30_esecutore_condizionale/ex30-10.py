lat1 = float(input("Inserire primo lato: "))
lat2 = float(input("Inserire secondo lato: "))
lat3 = float(input("Inserire terzo lato: "))

if lat1<lat2+lat3 and lat2<lat1+lat3 and lat3<lat1+lat2:
	if lat1 == lat2 and lat1 == lat3:
		print("Equilatero")
	elif lat1 == lat2 and lat1 != lat3 or lat2 == lat3 and lat1 != lat2 or lat1 == lat3 and lat2 != lat3 :
		print("Isoscele")
	else:
		print("Scaleno")
else:
	print("Non valido")