def e_primo(n):
    if n>1:
        for divisore in range(2,n):
             if n%divisore==0:
                 return False
        return True


def stampa_primi(fino_a):
    riga=""
    
    for numero in range(fino_a):
        if e_primo(numero):
            riga+= str(numero)+ " "
    return print(riga)

stampa_primi(30)