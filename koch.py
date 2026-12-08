"""Fiocco di Koch: 3 lati di Koch su un triangolo equilatero.

Regola: un segmento diventa 4 segmenti lunghi 1/3, con una "punta"
a 60 gradi in mezzo:  _/\\_   Ripetuta su ogni segmento, all'infinito.
I segmenti crescono come 3 * 4^livello (livello 4 = 768, livello 6 = 12288).

Parametri:
  livello   profondita' della ricorsione (0 = triangolo semplice)
  lato      lunghezza del lato del triangolo iniziale, in pixel
  colore    colore della linea
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from math import sqrt


def lato_koch(t, lung, livello):
    """Un lato di Koch, ricorsivo."""
    if livello <= 0:
        t.forward(lung)  # caso base: segmento dritto
        return
    # dopo ogni sotto-segmento gira: +60 (sale), -120 (scende), +60 (torna dritto)
    for angolo in (60, -120, 60, 0):
        lato_koch(t, lung / 3, livello - 1)
        t.left(angolo)


def disegna(t, livello=4, lato=450, colore="#00ffcc", velocita=1):
    t.screen.tracer(velocita)
    t.pencolor(colore)
    # Si parte dal vertice in alto a sinistra e si gira a destra (senso orario):
    # cosi' le punte vengono verso l'esterno. lato*sqrt(3)/6 centra il triangolo.
    t.penup(); t.goto(-lato / 2, lato * sqrt(3) / 6); t.setheading(0); t.pendown()
    for _ in range(3):
        lato_koch(t, lato, livello)
        t.right(120)
