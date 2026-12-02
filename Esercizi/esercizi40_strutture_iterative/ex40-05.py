while True:
    voto=int(input("Inserire voto: "))
    if 0<=voto<=10:
            print(f"Voto registrato: [{voto}]")
            break
    print("Voto non valido")