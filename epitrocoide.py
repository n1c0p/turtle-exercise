"""Epitrocoide: lo spirografo "al contrario".

Il cerchio piccolo (raggio r) rotola FUORI dal cerchio fisso (raggio R),
la penna e' a distanza d dal suo centro.
- spirografo (ipotrocoide): il cerchio rotola dentro, petali verso il centro
- epitrocoide: rotola fuori, anelli attorno al cerchio
- numero di anelli = R / mcd(R, r)
- d = r: cicloidi a punta (epicicloide); d > r: anelli intrecciati

Parametri:
  R         raggio del cerchio fisso (intero)
  r         raggio del cerchio che rotola (intero, diverso da 0)
  d         distanza della penna dal centro del cerchio piccolo
  raggio    raggio massimo della figura, in pixel (scala automatica)
  punti     numero di segmenti, piu' alto = curva piu' liscia
  hue_da    tonalita' iniziale (0-1)
  hue_a     tonalita' finale
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from colorsys import hsv_to_rgb
from math import cos, gcd, pi, sin


def disegna(t, R=5, r=3, d=5.0, raggio=350, punti=1500, hue_da=0.55, hue_a=0.95,
            velocita=2):
    t.screen.tracer(velocita)
    k = (R + r) / r  # giri del cerchio piccolo su se stesso per ogni giro attorno
    giri = abs(r) // gcd(R, r)  # la curva si chiude dopo r / mcd(R, r) giri
    scala = raggio / (abs(R + r) + abs(d))  # punto piu' lontano = R + r + d

    t.penup()
    for i in range(punti + 1):
        a = i / punti * 2 * pi * giri
        # (R+r)*cos(a): centro del cerchio piccolo; d*cos(k*a): penna attorno al centro
        x = scala * ((R + r) * cos(a) - d * cos(k * a))
        y = scala * ((R + r) * sin(a) - d * sin(k * a))
        t.pencolor(hsv_to_rgb((hue_da + (hue_a - hue_da) * i / punti) % 1, 1, 1))
        t.goto(x, y)
        t.pendown()
