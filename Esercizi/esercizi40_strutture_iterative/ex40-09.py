somma=0
conta=0

n=float(input("Inserisci un numero (0 per terminare): "))
if n==0:
    print(f"Totale: {somma}")
    print(f"Conteggio: {conta}")
    print(f"Media: 0")
else:
    while n!=0:
        somma=somma+n
        conta=conta+1
        n=float(input("Inserisci un numero (0 per terminare): "))
    media=somma/conta
    print(f"Totale: {somma}")
    print(f"Conteggio: {conta}")
    print(f"Media: {media:.2f}")
        