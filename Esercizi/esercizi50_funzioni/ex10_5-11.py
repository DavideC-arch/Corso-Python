def versa(saldo, importo):
    saldo=saldo+importo
    return saldo

def preleva(saldo,importo):
    if importo>saldo:
        print("Saldo insufficiente")
        return saldo
    saldo=saldo-importo
    return saldo

def menu():
    print("1 - Saldo")
    print("2 - Versa")
    print("3 - Preleva")
    print("0 - Esci")
    user_choice=int(input("Scelta: "))
    return user_choice
    

def main():
    saldo=100
    user_choice=menu()
    
    while user_choice!=0:
        match user_choice:
            case 1:
                print(f"Saldo: {saldo} euro")
            case 2:
                importo=int(input("Importo: "))
                saldo=versa(saldo,importo)
                #print(f"Saldo: {saldo}")
            case 3:
                importo=int(input("Importo: "))
                saldo=preleva(saldo,importo)
                #print(f"Saldo: {saldo}")
        user_choice=menu()
    print("Arrivederci")

main()