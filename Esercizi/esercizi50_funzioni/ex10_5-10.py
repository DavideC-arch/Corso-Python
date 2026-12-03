def in_fahrenheit(celsius):
    return ((celsius * 9) / 5) + 32

def tabella(da,a, passo=20):
    for celsius in range(da,a+passo, passo):
        print (f"{celsius}°C = {in_fahrenheit(celsius)}°F")

tabella(0,100)
print("-"*20)
tabella(-10,10,passo=10)