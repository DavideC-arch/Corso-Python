def prezzo_finale(prezzo, sconto=10):
    return round(prezzo-prezzo*sconto/100,2)
print (prezzo_finale(100))
print(prezzo_finale(250,20))
print(prezzo_finale(sconto=5, prezzo=50))