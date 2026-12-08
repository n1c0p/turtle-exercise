"""Fillotassi: la disposizione dei semi nel girasole.

Il seme numero n sta a distanza c*sqrt(n) dal centro e ruotato di
n * 137.508 gradi: l'angolo aureo (360 / phi^2, con phi = 1.618...).
E' l'angolo "piu' irrazionale" possibile: i semi non si allineano mai
e riempiono lo spazio senza buchi. Compaiono spirali in numero di
Fibonacci (21, 34, 55...).
Prova a cambiare l'angolo: 137.0 o 138.0 e i semi si allineano in raggi.

Parametri:
  punti       numero di semi
  angolo      rotazione tra un seme e il successivo, in gradi
  spaziatura  distanza tra i semi, in pixel
  diametro    diametro massimo dei semi (crescono dal centro verso l'esterno)
  hue         tonalita' dei semi al centro (0-1); verso l'esterno sale di 0.1
  velocita    ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from colorsys import hsv_to_rgb
from math import cos, radians, sin, sqrt


def disegna(t, punti=700, angolo=137.508, spaziatura=12.0, diametro=10, hue=0.05,
            velocita=4):
    t.screen.tracer(velocita)
    t.penup()
    for n in range(punti):
        r = spaziatura * sqrt(n)  # sqrt: ogni seme occupa la stessa area
        a = radians(n * angolo)
        t.goto(r * cos(a), r * sin(a))
        frazione = n / punti
        t.dot(2 + (diametro - 2) * frazione, hsv_to_rgb((hue + 0.1 * frazione) % 1, 1, 1))
