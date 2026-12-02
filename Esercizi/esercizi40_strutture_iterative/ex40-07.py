while True:
    num=int(input("Inserire numero: "))
    if num==0:
        print("Nessun multiplo di 7 trovato")
        break
    elif num%7==0:
        print("Multiplo di 7 trovato!")
        break
