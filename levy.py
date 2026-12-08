"""Curva C di Levy.

Regola: un segmento diventa due segmenti lunghi lung/sqrt(2) ad angolo
retto, come i cateti di un triangolo rettangolo costruito sul segmento.
E' la stessa regola del drago, ma qui la piega e' SEMPRE dalla stessa
parte: invece di un drago viene una "C" frastagliata e simmetrica.
I segmenti sono 2^livello (livello 14 = 16384).

Parametri:
  livello    profondita' della ricorsione
  lunghezza  distanza tra inizio e fine della curva, in pixel
  colore     colore della linea
  velocita   ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from math import sqrt


def curva(t, lung, livello):
    """Curva di Levy, ricorsiva."""
    if livello <= 0:
        t.forward(lung)  # caso base: segmento dritto
        return
    t.left(45)
    curva(t, lung / sqrt(2), livello - 1)  # primo cateto
    t.right(90)
    curva(t, lung / sqrt(2), livello - 1)  # secondo cateto, piega dalla stessa parte
    t.left(45)  # ripristina la direzione iniziale


def disegna(t, livello=14, lunghezza=340, colore="#00bfff", velocita=8):
    t.screen.tracer(velocita)
    t.pencolor(colore)
    # la "C" cresce sopra il segmento iniziale: si parte in basso per centrarla
    t.penup(); t.goto(-lunghezza / 2, -lunghezza * 0.35); t.setheading(0); t.pendown()
    curva(t, lunghezza, livello)
