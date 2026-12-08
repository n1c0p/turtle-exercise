"""Felce di Barnsley: una felce fatta di punti messi a caso.

Si parte da un punto e si ripete migliaia di volte: scegli a caso una di
4 trasformazioni (ognuna con la sua probabilita'), applicala al punto e
disegnalo. Il caso, guidato da queste 4 regole, disegna sempre la stessa
felce (si chiama "sistema di funzioni iterate", IFS):
  1%   gambo          (schiaccia tutto sulla linea centrale)
  85%  foglia intera  (rimpicciolisce un po' e ruota: la punta)
  7%   foglia sinistra
  7%   foglia destra

Parametri:
  punti       numero di punti (piu' alto = felce piu' piena)
  altezza     altezza della felce, in pixel
  colore      colore dei punti
  diametro    diametro di ogni punto, in pixel
  velocita    ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

import random

# x' = a*x + b*y + e,  y' = c*x + d*y + f,  probabilita' p
TRASFORMAZIONI = [
    # a      b      c      d     e    f     p
    (0.00, 0.00, 0.00, 0.16, 0.0, 0.00, 0.01),   # gambo
    (0.85, 0.04, -0.04, 0.85, 0.0, 1.60, 0.85),  # foglia intera
    (0.20, -0.26, 0.23, 0.22, 0.0, 1.60, 0.07),  # foglia sinistra
    (-0.15, 0.28, 0.26, 0.24, 0.0, 0.44, 0.07),  # foglia destra
]


def disegna(t, punti=20000, altezza=700, colore="#4cff4c", diametro=2, velocita=100):
    t.screen.tracer(velocita)
    scala = altezza / 10  # la felce e' alta circa 10 unita'
    pesi = [tr[6] for tr in TRASFORMAZIONI]
    x = y = 0.0
    t.penup()
    for _ in range(punti):
        a, b, c, d, e, f, _p = random.choices(TRASFORMAZIONI, pesi)[0]
        x, y = a * x + b * y + e, c * x + d * y + f
        # x va da -2.2 a 2.7 circa: -0.24 la centra; y va da 0 a 10
        t.goto((x - 0.24) * scala, y * scala - altezza / 2)
        t.dot(diametro, colore)
