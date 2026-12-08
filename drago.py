"""Curva del drago (Heighway).

Regola: un segmento diventa due segmenti lunghi lung/sqrt(2) ad angolo
retto, come i due cateti di un triangolo rettangolo costruito sul segmento.
Il lato su cui si piega si alterna: e' questo che produce la forma a drago
invece di una spirale. I segmenti sono 2^livello (livello 12 = 4096).

Parametri:
  livello    profondita' della ricorsione
  lunghezza  distanza tra inizio e fine della curva, in pixel
  colore     colore della linea
  velocita   ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from math import sqrt


def curva(t, lung, livello, verso=1):
    """Curva del drago, ricorsiva. `verso` (+1 / -1) = lato della piega."""
    if livello <= 0:
        t.forward(lung)  # caso base: segmento dritto
        return
    t.left(45 * verso)
    curva(t, lung / sqrt(2), livello - 1, 1)  # primo cateto, piega a sinistra
    t.right(90 * verso)
    curva(t, lung / sqrt(2), livello - 1, -1)  # secondo cateto, piega a destra
    t.left(45 * verso)  # ripristina la direzione iniziale


def disegna(t, livello=12, lunghezza=350, colore="#ff6ec7", velocita=2):
    t.screen.tracer(velocita)
    t.pencolor(colore)
    # la curva non e' simmetrica rispetto al segmento iniziale: questo
    # punto di partenza la centra (circa) nella finestra
    t.penup(); t.goto(-lunghezza * 0.41, -lunghezza * 0.16); t.setheading(0); t.pendown()
    curva(t, lunghezza, livello)
