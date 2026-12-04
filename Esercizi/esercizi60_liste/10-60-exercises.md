# Lab 10.60 — Liste

Ogni esercizio è un pezzo di programma a sé: scrivili tutti nello stesso file, uno sotto l'altro, oppure in file separati (`ex60_01_giorni.py`, `ex60_02_spesa.py`, …). Dove c'è un input, l'output atteso mostra un esempio con i valori scritti dall'utente.

## Livello 1 — Base

### Esercizio 1 — I giorni della settimana

Crea una lista con i sette giorni della settimana. Stampa il primo giorno, l'ultimo (con un indice negativo), quanti sono e il giorno a metà settimana, calcolando l'indice con `len`.

Output atteso:
```
Primo: lunedì
Ultimo: domenica
Giorni: 7
Metà settimana: giovedì
```

---

### Esercizio 2 — La lista della spesa

Parti da una lista vuota. Chiedi all'utente quattro prodotti con un ciclo e aggiungili alla lista con `append`. Alla fine stampa la lista e quanti prodotti contiene.

Output atteso:
```
Prodotto: pane
Prodotto: latte
Prodotto: uova
Prodotto: mele
['pane', 'latte', 'uova', 'mele']
Prodotti da comprare: 4
```

---

### Esercizio 3 — C'è già?

La dispensa contiene `["pasta", "riso", "olio", "sale"]`. Chiedi all'utente che cosa cerca: se è nella lista stampa che c'è già, altrimenti aggiungilo e stampalo. Alla fine stampa la lista.

Output atteso, in due prove:
```
Che cosa cerchi? olio
olio c'è già
['pasta', 'riso', 'olio', 'sale']
```
```
Che cosa cerchi? caffè
caffè aggiunto alla lista
['pasta', 'riso', 'olio', 'sale', 'caffè']
```

---

### Esercizio 4 — Temperature della settimana

Le temperature di una settimana sono `[18, 21, 19, 23, 25, 22, 20]`. Stampa ogni temperatura con il numero del giorno, partendo da 1.

Output atteso:
```
Giorno 1: 18 gradi
Giorno 2: 21 gradi
...
Giorno 7: 20 gradi
```

---

## Livello 2 — Intermedio

### Esercizio 5 — Media, massimo e minimo

Data la lista `voti = [6, 8, 5, 9, 7, 4, 8]`, calcola con un solo ciclo la media (arrotondata a due decimali), il voto più alto e il più basso. Non usare `max`, `min` e `sum`.

Output atteso:
```
Media: 6.71
Massimo: 9
Minimo: 4
```

---

### Esercizio 6 — Pari e dispari

Data la lista `numeri = [12, 7, 3, 20, 15, 8, 1]`, costruisci due liste nuove, una con i numeri pari e una con i dispari. Stampale con la loro lunghezza.

Output atteso:
```
Pari: [12, 20, 8] → 3 numeri
Dispari: [7, 3, 15, 1] → 4 numeri
```

---

### Esercizio 7 — Prezzi scontati

La lista `prezzi = [20, 45, 12, 80]` va scontata del 10%. Modifica gli elementi della lista stessa, senza crearne una nuova, e stampala prima e dopo. Poi prova a farlo con `for prezzo in prezzi:` e spiega in un commento perché la lista non cambia.

Output atteso:
```
Prima: [20, 45, 12, 80]
Dopo: [18.0, 40.5, 10.8, 72.0]
```

---

### Esercizio 8 — Trova l'errore

Ogni frammento ha un errore. Scrivi in un commento che cosa succede quando lo esegui, perché, e come si corregge. Poi provalo per controllare la risposta.

```python
# A
colori = ["rosso", "verde", "blu"]
print(colori[3])
```

```python
# B
numeri = [10, 20, 30]
numeri[3] = 40
```

```python
# C
numeri = [1, 2, 3]
for n in numeri:
    n = n * 2
print(numeri)   # doveva stampare [2, 4, 6]
```

---

## Livello 3 — Avanzato

### Esercizio 9 — Tabellina in una griglia

Costruisci con due cicli una griglia 5×5 in cui la casella in riga `r` e colonna `c` contiene `(r + 1) * (c + 1)`. Stampala una riga alla volta, poi stampa il prodotto 3 × 4 leggendolo dalla griglia.

Output atteso:
```
[1, 2, 3, 4, 5]
[2, 4, 6, 8, 10]
[3, 6, 9, 12, 15]
[4, 8, 12, 16, 20]
[5, 10, 15, 20, 25]
3 x 4 = 12
```

---

### Esercizio 10 — Contare nella griglia

Data la griglia:

```python
campo = [
    ["X", "-", "-", "X"],
    ["-", "X", "-", "-"],
    ["X", "X", "-", "X"],
]
```

conta quante `X` ci sono in ogni riga e in tutto. Il programma deve funzionare anche se la griglia cambia dimensione.

Output atteso:
```
Riga 0: 2
Riga 1: 1
Riga 2: 3
Totale: 6
```

---

### Esercizio 11 — Posti al cinema

Una sala ha 4 file da 6 posti. Crea la griglia con tutti i posti liberi (`"L"`), poi ripeti finché l'utente non scrive `-1` come fila:

- stampa la sala con i numeri dei posti in alto e il numero della fila a sinistra;
- chiedi fila e posto;
- se il posto non esiste stampa «Posto inesistente», se è già prenotato «Posto già occupato», altrimenti segnalo con `"P"` e stampa «Prenotato».

Alla fine stampa quanti posti sono rimasti liberi.

Output atteso (inizio):
```
  0 1 2 3 4 5
0 L L L L L L
1 L L L L L L
2 L L L L L L
3 L L L L L L
Fila (-1 per uscire): 1
Posto: 2
Prenotato
  0 1 2 3 4 5
0 L L L L L L
1 L L P L L L
...
```

---

### Esercizio 12 — Tris: c'è un vincitore?

Data una griglia del tris 3×3, con `"X"`, `"O"` e `" "` per le caselle vuote, stampa chi ha vinto oppure «Nessun vincitore». Controlla le tre righe, le tre colonne e le due diagonali.

```python
tris = [
    ["O", "X", "O"],
    ["X", "X", "X"],
    ["O", "O", " "],
]
```

Output atteso:
```
Vince X
```

Prova anche con una griglia vinta in colonna, una in diagonale e una senza vincitore.
