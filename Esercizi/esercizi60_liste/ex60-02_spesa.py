spesa = []
prodotti_da_comprare = 4

for _ in range (prodotti_da_comprare):
    spesa.append(input("Prodotto: "))
    
print(spesa)
print(f"Prodotti da comprare: {len(spesa)}")
