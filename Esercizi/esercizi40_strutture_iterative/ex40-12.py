h=int(input("Inserire altezza: "))
lato=1

for i in range(1,h+1):
    print(f"{" "*(h-i)}{"*"*lato}{" "*(h-i)}")
    lato=lato+2