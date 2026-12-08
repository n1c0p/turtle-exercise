"""Curva di Hilbert: una linea che riempie un quadrato senza mai incrociarsi.

Regola: il quadrato si divide in 4 quadranti; la curva li visita tutti con
una "U", e dentro ogni quadrante c'e' una curva di Hilbert piu' piccola,
ruotata in modo che le uscite combacino con le entrate.
Con livello -> infinito passa per ogni punto del quadrato.
I segmenti sono 4^livello - 1 (livello 5 = 1023, livello 7 = 16383).

Parametri:
  livello   profondita' della ricorsione
  lato      lato del quadrato riempito, in pixel
  hue_da    tonalita' all'inizio della curva (0-1)
  hue_a     tonalita' alla fine: la sfumatura mostra il percorso
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from colorsys import hsv_to_rgb


def disegna(t, livello=5, lato=600, hue_da=0.45, hue_a=0.85, velocita=2):
    t.screen.tracer(velocita)
    livello = max(livello, 1)
    passo = lato / (2 ** livello - 1)  # 2^n punti per lato, 2^n - 1 segmenti
    totale = 4 ** livello - 1
    fatti = [0]  # contatore dei segmenti, per la sfumatura (lista: modificabile dentro avanza)

    def avanza():
        h = hue_da + (hue_a - hue_da) * fatti[0] / totale
        t.pencolor(hsv_to_rgb(h % 1, 1, 1))
        t.forward(passo)
        fatti[0] += 1

    def curva(n, angolo):
        """Hilbert ricorsiva; il segno di `angolo` sceglie il verso della U."""
        if n <= 0:
            return
        t.right(angolo)
        curva(n - 1, -angolo)  # quadrante 1, specchiato
        avanza()
        t.left(angolo)
        curva(n - 1, angolo)   # quadrante 2
        avanza()
        curva(n - 1, angolo)   # quadrante 3
        t.left(angolo)
        avanza()
        curva(n - 1, -angolo)  # quadrante 4, specchiato
        t.right(angolo)

    # parte dall'angolo in alto a sinistra verso destra: la curva scende nel quadrato
    t.penup(); t.goto(-lato / 2, lato / 2); t.setheading(0); t.pendown()
    curva(livello, 90)
