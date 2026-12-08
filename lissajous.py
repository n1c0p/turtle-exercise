"""Curva di Lissajous: due oscillazioni combinate.

x oscilla con frequenza a, y con frequenza b:
  x = sin(a*t + fase),  y = sin(b*t)
E' la figura che compare sull'oscilloscopio con due segnali sinusoidali.
- a/b decide la forma: 1/1 ellisse, 1/2 "otto", 3/2 nodo, 3/4 rete...
- la fase la "ruota": con 90 gradi la figura e' simmetrica

Parametri:
  a, b      frequenze orizzontale e verticale (interi: la curva si chiude)
  fase      sfasamento di x, in gradi
  raggio    ampiezza delle oscillazioni, in pixel
  punti     numero di segmenti, piu' alto = curva piu' liscia
  hue_da    tonalita' iniziale (0-1)
  hue_a     tonalita' finale
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from colorsys import hsv_to_rgb
from math import pi, radians, sin


def disegna(t, a=3, b=4, fase=90.0, raggio=350, punti=1500, hue_da=0.0, hue_a=0.15,
            velocita=2):
    t.screen.tracer(velocita)
    f = radians(fase)
    t.penup()
    for i in range(punti + 1):
        s = i / punti * 2 * pi  # con a e b interi la curva si chiude dopo 2*pi
        t.pencolor(hsv_to_rgb((hue_da + (hue_a - hue_da) * i / punti) % 1, 1, 1))
        t.goto(raggio * sin(a * s + f), raggio * sin(b * s))
        t.pendown()
