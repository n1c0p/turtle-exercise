"""Tappeto di Sierpinski: la versione "quadrata" del triangolo.

Regola: il quadrato si divide in 9 quadrati (griglia 3x3); si toglie quello
centrale e si ripete sugli altri 8.
Invece di disegnare gli 8^livello quadrati pieni (lento), si disegna un
quadrato pieno e poi si "bucano" i centri col colore di sfondo:
i buchi sono 1 + 8 + 64 + ... (livello 4 = 585, livello 5 = 4681).

Parametri:
  livello   profondita' della ricorsione
  lato      lato del tappeto, in pixel
  colore    colore del tappeto (i buchi prendono il colore di sfondo)
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""


def quadrato(t, x, y, lato, colore):
    """Quadrato pieno con l'angolo in basso a sinistra in (x, y)."""
    t.penup(); t.goto(x, y); t.setheading(0); t.pendown()
    t.pencolor(colore); t.fillcolor(colore)
    t.begin_fill()
    for _ in range(4):
        t.forward(lato)
        t.left(90)
    t.end_fill()


def buchi(t, x, y, lato, livello, sfondo):
    """Buca il centro del quadrato (x, y, lato) e ripete sugli 8 quadrati attorno."""
    if livello <= 0:
        return
    terzo = lato / 3
    quadrato(t, x + terzo, y + terzo, terzo, sfondo)
    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1):  # il centro e' gia' vuoto
                buchi(t, x + i * terzo, y + j * terzo, terzo, livello - 1, sfondo)


def disegna(t, livello=4, lato=600, colore="#ff8c00", velocita=3):
    t.screen.tracer(velocita)
    quadrato(t, -lato / 2, -lato / 2, lato, colore)
    buchi(t, -lato / 2, -lato / 2, lato, livello, t.screen.bgcolor())
