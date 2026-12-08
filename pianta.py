"""Pianta casuale: un albero diverso a ogni disegno.

Come albero.py, ma ogni ramo ha lunghezza e angolo un po' casuali:
il risultato sembra una pianta vera invece di una figura geometrica.
Tronco e rami grossi marroni, rami sottili verdi.

Parametri:
  livello     profondita' della ricorsione (numero di biforcazioni)
  lunghezza   lunghezza del tronco, in pixel
  angolo      apertura media dei rami, in gradi
  variazione  quanto e' casuale l'angolo (0 = albero regolare, 1 = molto storto)
  seme        0 = pianta nuova a ogni disegno; altro numero = sempre la stessa
              pianta (utile per ritrovarne una che piace)
  velocita    ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

import random


def disegna(t, livello=9, lunghezza=130, angolo=25.0, variazione=0.4, seme=0,
            velocita=2):
    t.screen.tracer(velocita)
    caso = random.Random(seme or None)  # None = seme diverso a ogni avvio

    def ramo(lung, n):
        """Come albero.ramo: alla fine torna alla base, rivolta come all'inizio."""
        if n <= 0:
            return
        t.pensize(max(1, n * 1.2))
        t.pencolor("#8b5a2b" if n > 3 else ("#2e8b57" if n > 1 else "#7CFC00"))
        t.forward(lung)
        sinistra = angolo * (1 + variazione * caso.uniform(-1, 1))
        destra = angolo * (1 + variazione * caso.uniform(-1, 1))
        t.left(sinistra)
        ramo(lung * caso.uniform(0.65, 0.8), n - 1)
        t.right(sinistra + destra)
        ramo(lung * caso.uniform(0.65, 0.8), n - 1)
        t.left(destra)
        t.penup(); t.backward(lung); t.pendown()

    t.penup(); t.goto(0, -330); t.setheading(90); t.pendown()
    ramo(lunghezza, livello)
    t.pensize(1)
