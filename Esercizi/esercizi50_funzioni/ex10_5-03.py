def e_pari(n):
    return n%2==0

n = int(input())
for i in range (1,n+1):
    if e_pari(i):
        print(f"{i} pari")
    else:
        print(f"{i} dispari") 
