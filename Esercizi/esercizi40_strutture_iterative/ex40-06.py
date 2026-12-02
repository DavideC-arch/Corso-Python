frase=input("Inserire frase: ")
vocali=0

for i, lettera in enumerate(frase):
    if lettera=="a" or lettera=="e" or lettera=="i" or lettera=="o" or lettera=="u":
        vocali=vocali+1
print(f"Vocali trovate: {vocali}")