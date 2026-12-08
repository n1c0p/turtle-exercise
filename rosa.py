"""Rosa polare: petali da una sola formula,  r = cos(k * angolo).

In coordinate polari (distanza dal centro r, angolo theta) con k = n/d:
- k intero dispari: k petali        (n=5, d=1 -> 5 petali)
- k intero pari:    2k petali       (n=4, d=1 -> 8 petali)
- k frazione: petali che si sovrappongono e si intrecciano (n=5, d=4)
La curva si chiude dopo pi*d (se n*d e' dispari) o 2*pi*d radianti.

Parametri:
  n, d      numeratore e denominatore di k (interi, d diverso da 0)
  raggio    lunghezza dei petali, in pixel
  punti     numero di segmenti, piu' alto = curva piu' liscia
  hue_da    tonalita' iniziale (0-1)
  hue_a     tonalita' finale
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from colorsys import hsv_to_rgb
from math import cos, gcd, pi, sin


def disegna(t, n=5, d=4, raggio=350, punti=2000, hue_da=0.85, hue_a=0.6, velocita=3):
    t.screen.tracer(velocita)
    g = gcd(n, d)
    n, d = n // g, d // g  # frazione ridotta: 10/8 diventa 5/4
    periodo = pi * d if (n * d) % 2 else 2 * pi * d

    t.penup()
    for i in range(punti + 1):
        theta = i / punti * periodo
        r = raggio * cos(n / d * theta)
        t.pencolor(hsv_to_rgb((hue_da + (hue_a - hue_da) * i / punti) % 1, 1, 1))
        t.goto(r * cos(theta), r * sin(theta))  # da polari a cartesiane
        t.pendown()
