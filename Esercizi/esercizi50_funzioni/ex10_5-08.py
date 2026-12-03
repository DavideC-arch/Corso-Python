def chiedi_numero(messaggio,minimo,massimo):
    num=int(input("Inserire numero: "))  

    while num<minimo or num>massimo:
        print("Fuori intervallo, riprova")
        num=int(input("Inserire numero: "))
        
    return print(f"{messaggio}: {num}")

print("Voto")
chiedi_numero("Voto:",1,10)
print("Età")
chiedi_numero("Età:" ,0,120)

