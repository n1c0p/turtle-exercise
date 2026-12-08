"""Armonografo: la curva di due pendoli che rallentano.

Un armonografo vero ha due pendoli: uno muove la penna in orizzontale,
l'altro il foglio in verticale. Ogni direzione somma due oscillazioni,
e l'attrito le smorza piano piano:
  x = e^(-s*t) * (sin(f1*t + fase1) + sin(f2*t + fase2))
  y = e^(-s*t) * (sin(f3*t + fase3) + sin(f4*t + fase4))
Frequenze quasi in rapporto intero (2.01 invece di 2) fanno "ruotare" la
figura lentamente: e' quello che crea l'intreccio a spirale.

Parametri:
  f1, f2       frequenze delle due oscillazioni orizzontali
  f3, f4       frequenze delle due oscillazioni verticali
  fase1..fase4 fasi iniziali, in gradi
  smorzamento  velocita' con cui i pendoli si fermano (0 = mai)
  durata       tempo simulato (piu' lungo = spirale che arriva piu' al centro)
  raggio       ampiezza massima, in pixel
  punti        numero di segmenti, piu' alto = curva piu' liscia
  hue_da       tonalita' iniziale (0-1)
  hue_a        tonalita' finale
  velocita     ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from colorsys import hsv_to_rgb
from math import exp, radians, sin


def disegna(t, f1=2.01, f2=3.0, f3=3.0, f4=2.0, fase1=0.0, fase2=90.0, fase3=0.0,
            fase4=90.0, smorzamento=0.004, durata=400.0, raggio=350, punti=12000,
            hue_da=0.5, hue_a=0.85, velocita=20):
    t.screen.tracer(velocita)
    p1, p2, p3, p4 = map(radians, (fase1, fase2, fase3, fase4))
    t.penup()
    for i in range(punti + 1):
        s = i / punti * durata
        smorza = exp(-smorzamento * s) * raggio / 2  # /2: la somma di due sin arriva a 2
        x = smorza * (sin(f1 * s + p1) + sin(f2 * s + p2))
        y = smorza * (sin(f3 * s + p3) + sin(f4 * s + p4))
        t.pencolor(hsv_to_rgb((hue_da + (hue_a - hue_da) * i / punti) % 1, 1, 1))
        t.goto(x, y)
        t.pendown()
