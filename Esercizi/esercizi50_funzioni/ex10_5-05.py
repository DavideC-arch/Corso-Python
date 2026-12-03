def massimo_di_due(a,b):
    if a>b:
        return a
    else:
        return b

def massimo_di_tre(a, b, c):
     return massimo_di_due(massimo_di_due(a,b),c)

a=int(input())
b=int(input())
c=int(input())
print(massimo_di_tre(a,b,c))    
