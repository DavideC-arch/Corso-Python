# Lab 10.40 — Strutture iterative

## Livello 1 — Base

### Esercizio 1 — Countdown

Scrivi un programma che faccia un countdown da 10 a 1, poi stampi "VIA!".
Usa `range()` con passo negativo.

Output atteso:
```
10
9
8
...
1
VIA!
```

---

### Esercizio 2 — Tabellina

Scrivi un programma che chieda all'utente un numero e stampi la sua tabellina da 1 a 10.

Esempio (input: 7):
```
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70
```

---

### Esercizio 3 — Somma con while

Scrivi un programma che chieda un numero N e calcoli la somma di tutti i numeri da 1 a N usando un `while`.

Esempio (input: 5):
```
Somma: 15
```

---

### Esercizio 4 — Pari e dispari

Scrivi un programma che stampi i numeri da 1 a 20. Per ogni numero, indica se è pari o dispari.

Output atteso:
```
1 - dispari
2 - pari
3 - dispari
...
```

---

## Livello 2 — Intermedio

### Esercizio 5 — Validazione input

Scrivi un programma che chieda all'utente un voto (da 0 a 10). Se il valore non è nel range, stampa "Voto non valido!" e chiedi di nuovo.
Quando il voto è valido, stampa "Voto registrato: [voto]".

Usa il pattern `while True` + `break`.

---

### Esercizio 6 — Conta vocali

Scrivi un programma che chieda una frase all'utente e conti quante vocali minuscole contiene (a, e, i, o, u).

Suggerimento: per controllare se una lettera è una vocale, confrontala con ognuna usando `or`.

Esempio (input: "Ciao Mondo"):
```
Vocali trovate: 5
```

---

### Esercizio 7 — Cerca e interrompi

Scrivi un programma che chieda all'utente di inserire numeri uno alla volta. Quando inserisce un multiplo di 7, il programma stampa "Multiplo di 7 trovato!" e si ferma. Se inserisce 0, il programma stampa "Nessun multiplo di 7 trovato" e si ferma.

Suggerimento: usa `while True` con `break`.

---

### Esercizio 8 — Triangolo rovesciato

Scrivi un programma che chieda un'altezza e stampi un triangolo rovesciato di asterischi.

Esempio (input: 5):
```
* * * * *
* * * *
* * *
* *
*
```

---

## Livello 3 — Avanzato

### Esercizio 9 — Media e statistiche

Scrivi un programma che legga numeri interi dall'utente fino a quando digita 0.
Alla fine visualizza:
- La somma
- Quanti numeri sono stati inseriti
- La media

Esempio:
```
Inserisci un numero (0 per terminare): 10
Inserisci un numero (0 per terminare): 5
Inserisci un numero (0 per terminare): 8
Inserisci un numero (0 per terminare): 0

Totale: 23
Conteggio: 3
Media: 7.67
```

---

### Esercizio 10 — Numero primo

Scrivi un programma che chieda un numero all'utente e determini se e primo.
Un numero è primo se è divisibile solo per 1 e per sé stesso.

Suggerimento: usa un ciclo `for` per testare i divisori da 2 a N-1. Se trovi un divisore, il numero non è primo (usa `break` e `else`).

---

### Esercizio 11 — Fibonacci

Scrivi un programma che stampi i primi N numeri della sequenza di Fibonacci.
La sequenza inizia con 0, 1 e ogni numero successivo e la somma dei due precedenti.

Esempio (input: 10):
```
0, 1, 1, 2, 3, 5, 8, 13, 21, 34
```

---

### Esercizio 12 — Piramide centrata

Scrivi un programma che chieda un'altezza e stampi una piramide centrata di asterischi.

Esempio (input: 5):
```
    *
   ***
  *****
 *******
*********
```

Suggerimento: per ogni riga, calcola quanti spazi mettere prima degli asterischi.