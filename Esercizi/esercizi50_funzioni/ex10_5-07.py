def conta_vocali(testo):
    vocali="aeiou"
    contatore_vocali=0
        
    for lettera in testo:
        if lettera.lower() in vocali:
            contatore_vocali+=1
    return contatore_vocali

testo1="ciao mondo"
testo2="python"

print(conta_vocali(testo1))
print(conta_vocali(testo2))