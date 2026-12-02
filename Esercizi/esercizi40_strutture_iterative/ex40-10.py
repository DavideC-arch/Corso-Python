
n=int(input("Inserire numero: "))

if n<2:
    print("Il numero deve essere superiore a 1")
else:
    for i in range(2,n):
        if n%i==0:
            print(f"{n} non è primo")
            break
    else:
        print(f"{n} è primo")
            
