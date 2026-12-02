work_h = float(input("Inserire ore lavorate: "))
pay_h = float(input("Inserire paga oraria: "))

if work_h > 40:
	print(f"Retribuzione: {40*pay_h + (work_h - 40) * pay_h * 1.5}")
else:
	print(f"Retribuzione: {work_h*pay_h}")
