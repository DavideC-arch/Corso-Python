# Lab 10.50 — Funzioni

In ogni esercizio scrivi prima la funzione, poi le chiamate di prova. Dove il testo dice «restituisca», la funzione usa `return` e la stampa la fa chi la chiama.

## Livello 1 — Base

### Esercizio 1 — Saluto

Scrivi una funzione `saluta(nome)` che restituisca la stringa `"Ciao, <nome>!"`.
Chiamala con tre nomi diversi e stampa ogni risultato.

Output atteso:
```
Ciao, Anna!
Ciao, Luca!
Ciao, Sara!
```

---

### Esercizio 2 — Area del triangolo

Scrivi una funzione `area_triangolo(base, altezza)` che restituisca l'area del triangolo.
Stampa l'area per le coppie (10, 5), (7, 3) e (12.5, 4).

Output atteso:
```
25.0
10.5
25.0
```

---

### Esercizio 3 — Pari o dispari

Scrivi una funzione `e_pari(n)` che restituisca `True` se `n` è pari e `False` altrimenti.
Usala in un ciclo `for` sui numeri da 1 a 6.

Output atteso:
```
1 dispari
2 pari
3 dispari
4 pari
5 dispari
6 pari
```

---

### Esercizio 4 — Valore assoluto

Scrivi una funzione `valore_assoluto(n)` che restituisca il valore assoluto di `n` senza usare `abs()`.
Provala con 5, -3, 0 e -7.5.

Output atteso:
```
5
3
0
7.5
```

---

## Livello 2 — Intermedio

### Esercizio 5 — Il maggiore di tre

Scrivi una funzione `massimo_di_due(a, b)` che restituisca il maggiore dei due numeri, senza usare `max()`.
Poi scrivi `massimo_di_tre(a, b, c)` che usi `massimo_di_due`, senza confronti suoi.
Provala con (3, 9, 4), (-1, -5, -2) e (7, 7, 2).

Output atteso:
```
9
-1
7
```

---

### Esercizio 6 — Prezzo scontato

Scrivi una funzione `prezzo_finale(prezzo, sconto=10)` che restituisca il prezzo dopo lo sconto in percentuale, arrotondato a 2 decimali.
Calcola:
- 100 euro, senza passare lo sconto
- 250 euro con sconto 20
- 50 euro con sconto 5, passando gli argomenti per nome e in ordine inverso: `prezzo_finale(sconto=5, prezzo=50)`

Output atteso:
```
90.0
200.0
47.5
```

---

### Esercizio 7 — Conta vocali

Scrivi una funzione `conta_vocali(testo)` che restituisca quante vocali minuscole (a, e, i, o, u) ci sono nel testo.
Provala con `"ciao mondo"` e con `"python"`.

Output atteso:
```
5
1
```

---

### Esercizio 8 — Un numero valido

Scrivi una funzione `chiedi_numero(messaggio, minimo, massimo)` che chieda un numero intero con il messaggio indicato e continui a chiederlo finché non è compreso tra `minimo` e `massimo`. Quando è valido, lo restituisce.
Usala due volte: per un voto da 1 a 10 e per un'età da 0 a 120.

Esempio:
```
Voto: 12
Fuori intervallo, riprova
Voto: 8
Età: 19
Voto 8, età 19
```

---

## Livello 3 — Avanzato

### Esercizio 9 — Numeri primi

Scrivi una funzione `e_primo(n)` che restituisca `True` se `n` è primo. Un numero è primo se è maggiore di 1 e si divide solo per 1 e per sé stesso.
Poi scrivi `stampa_primi(fino_a)` che usi `e_primo` per stampare sulla stessa riga i primi da 2 a `fino_a`. Suggerimento: costruisci la riga come stringa, con `str()` e `+`, e stampala alla fine.
Chiama `stampa_primi(30)`.

Output atteso:
```
2 3 5 7 11 13 17 19 23 29
```

---

### Esercizio 10 — Tabella delle temperature

Scrivi una funzione `in_fahrenheit(celsius)` che restituisca la temperatura in gradi Fahrenheit (`celsius * 9 / 5 + 32`).
Poi scrivi `tabella(da, a, passo=20)` che stampi una riga per ogni temperatura da `da` ad `a` compresi.
Chiama `tabella(0, 100)` e poi `tabella(-10, 10, passo=10)`.

Output atteso:
```
0 °C = 32.0 °F
20 °C = 68.0 °F
40 °C = 104.0 °F
60 °C = 140.0 °F
80 °C = 176.0 °F
100 °C = 212.0 °F
-10 °C = 14.0 °F
0 °C = 32.0 °F
10 °C = 50.0 °F
```

---

### Esercizio 11 — Bancomat

Scrivi un bancomat con un menu, senza usare `global`: il saldo si passa alle funzioni e torna indietro con `return`.
- `versa(saldo, importo)` restituisce il saldo aggiornato
- `preleva(saldo, importo)` restituisce il saldo aggiornato; se l'importo supera il saldo stampa `Saldo insufficiente` e restituisce il saldo di prima
- `main()` parte con un saldo di 100 e ripete il menu finché l'utente non sceglie 0

```
1 - Saldo
2 - Versa
3 - Preleva
0 - Esci
```

Esempio:
```
Scelta: 2
Importo: 50
Scelta: 3
Importo: 500
Saldo insufficiente
Scelta: 1
Saldo: 150 euro
Scelta: 0
Arrivederci
```

---

### Esercizio 12 — Indovina il numero, con i tentativi

Riprendi il gioco delle slide e aggiungi un limite ai tentativi.
- `chiedi_numero(messaggio)` e `commento(tentativo, segreto)` come nelle slide
- `gioca(segreto, tentativi_max=5)` fa giocare l'utente e restituisce il numero di tentativi usati, oppure `0` se non ha indovinato entro `tentativi_max`
- `main()` chiama `gioca(7)` e, in base al risultato, stampa `Indovinato in N tentativi` oppure `Tentativi finiti`

Esempio:
```
Indovina (1-10): 3
Troppo basso!
Indovina (1-10): 9
Troppo alto!
Indovina (1-10): 7
Hai indovinato!
Indovinato in 3 tentativi
```
