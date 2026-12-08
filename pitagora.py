"""Albero di Pitagora: un albero fatto di quadrati.

Regola: sopra un quadrato si costruisce un triangolo rettangolo, e sui suoi
due cateti due quadrati piu' piccoli (come nella figura del teorema di
Pitagora). Ogni nuovo quadrato fa lo stesso.
Con angolo 45 i due rami sono uguali; con angoli diversi l'albero si piega.
I quadrati sono 2^livello - 1 (livello 10 = 1023).

Parametri:
  livello   profondita' della ricorsione
  lato      lato del quadrato alla base (il "tronco"), in pixel
  angolo    angolo del ramo sinistro, in gradi (tra 0 e 90)
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from colorsys import hsv_to_rgb
from math import cos, radians, sin


def disegna(t, livello=10, lato=110, angolo=45.0, velocita=2):
    t.screen.tracer(velocita)
    a = radians(angolo)

    def ramo(lato, n):
        """Quadrato + due sotto-alberi. La tartaruga parte dall'angolo in basso
        a sinistra, rivolta lungo il lato di base, e alla fine torna li'."""
        if n <= 0:
            return
        # colore: dal marrone del tronco (hue 0.08) al verde delle foglie (0.33)
        colore = hsv_to_rgb(0.08 + 0.25 * (1 - n / livello), 0.9, 0.9)
        t.pencolor(colore); t.fillcolor(colore)
        t.pendown()
        t.begin_fill()
        for _ in range(4):
            t.forward(lato)
            t.left(90)
        t.end_fill()
        t.penup()

        # sale all'angolo in alto a sinistra: base del triangolo
        t.left(90); t.forward(lato); t.right(90)
        # ramo sinistro: ruotato di `angolo`, lato = cateto adiacente
        t.left(angolo)
        ramo(lato * cos(a), n - 1)
        # ramo destro: parte dal vertice del triangolo (angolo retto),
        # ruotato di 90 gradi in senso orario, lato = cateto opposto
        t.forward(lato * cos(a))
        t.right(90)
        ramo(lato * sin(a), n - 1)
        # torna all'angolo in basso a sinistra, rivolta come all'inizio
        t.left(90)
        t.backward(lato * cos(a))
        t.right(angolo)
        t.right(90); t.forward(lato); t.left(90)

    t.penup(); t.goto(-lato / 2, -270); t.setheading(0)
    ramo(lato, livello)
