"""Triangolo di Sierpinski.

Regola: unendo i punti medi dei lati si ottengono 4 triangoli;
si scarta quello centrale e si ripete sugli altri 3.
I triangoli pieni sono 3^livello (livello 5 = 243, livello 7 = 2187).

Parametri:
  livello   profondita' della ricorsione (0 = un triangolo pieno)
  lato      lunghezza del lato del triangolo esterno, in pixel
  colore    colore di riempimento
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
            il riempimento e' lento: qui conviene un valore piu' alto
"""

from math import sqrt


def triangolo(t, a, b, c, livello):
    """Sierpinski dentro il triangolo di vertici a, b, c, ricorsivo."""
    if livello <= 0:
        # caso base: triangolo pieno
        t.penup(); t.goto(a); t.pendown()
        t.begin_fill()
        t.goto(b); t.goto(c); t.goto(a)
        t.end_fill()
        return

    def medio(p, q):
        return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

    ab, bc, ca = medio(a, b), medio(b, c), medio(c, a)
    triangolo(t, a, ab, ca, livello - 1)  # triangolo in basso a sinistra
    triangolo(t, ab, b, bc, livello - 1)  # triangolo in basso a destra
    triangolo(t, ca, bc, c, livello - 1)  # triangolo in alto


def disegna(t, livello=5, lato=600, colore="#ffd700", velocita=5):
    t.screen.tracer(velocita)
    t.pencolor(colore); t.fillcolor(colore)
    alt = lato * sqrt(3) / 2  # altezza del triangolo equilatero
    # vertici scelti in modo che il baricentro sia nell'origine (0, 0)
    triangolo(t, (-lato / 2, -alt / 3), (lato / 2, -alt / 3), (0, 2 * alt / 3), livello)
