N=int(input("Inserire quanti numeri richiesti: "))
primo=0
secondo=1
somma=primo+secondo

if N==0:
    print(primo)
elif N==1:
    print(secondo)

else:
    print(secondo)
    for i in range (0,N-1):
        print(somma)
        primo=secondo
        secondo=somma
        somma=primo+secondo
    