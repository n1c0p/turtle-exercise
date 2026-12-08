"""Spirografo: un'ipotrocoide.

Ipotrocoide = curva tracciata da una penna fissata su un cerchio piccolo
(raggio r) che rotola DENTRO un cerchio grande (raggio R), come il
giocattolo Spirograph.

- numero di petali = R / mcd(R, r)   (8 / 1 = 8 con i valori di default)
- se d == R - r la curva passa per il centro: i petali si toccano li'
- d piu' piccolo: i petali si staccano dal centro

Parametri:
  R         raggio del cerchio fisso (intero)
  r         raggio del cerchio che rotola (intero, diverso da 0)
  d         distanza della penna dal centro del cerchio piccolo
  scala     pixel per unita'
  punti     numero di segmenti, piu' alto = curva piu' liscia
  hue_da    tonalita' iniziale (0-1: 0 rosso, 0.33 verde, 0.66 blu)
  hue_a     tonalita' finale
  velocita  ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from math import cos, sin, pi, gcd  # trigonometria; mcd per chiudere la curva
from colorsys import hsv_to_rgb  # tonalita' -> colore RGB, per la sfumatura


def disegna(t, R=8, r=3, d=5.0, scala=36.0, punti=900, hue_da=0.4, hue_a=0.13,
            velocita=1):
    t.screen.tracer(velocita)

    # rapporto di rotazione: per ogni giro del centro del cerchio piccolo,
    # il cerchio gira su se stesso k volte (5/3 con i default)
    k = (R - r) / r

    # la curva si chiude dopo r / mcd(R, r) giri (3 con i default)
    giri = abs(r) // gcd(R, r)

    # penup: niente riga dall'origine al primo punto della curva
    t.penup()
    for i in range(punti + 1):
        a = i / punti * 2 * pi * giri  # angolo da 0 a giri * 360 gradi

        # formula dell'ipotrocoide:
        # (R-r)*cos(a)   -> posizione del centro del cerchio piccolo
        # d*cos(k*a)     -> penna che gira attorno a quel centro
        # il segno meno su y = rotazione inversa (rotola all'interno)
        x = scala * ((R - r) * cos(a) + d * cos(k * a))
        y = scala * ((R - r) * sin(a) - d * sin(k * a))

        # tonalita' che scorre da hue_da a hue_a: effetto neon
        h = (hue_da + (hue_a - hue_da) * i / punti) % 1
        t.pencolor(hsv_to_rgb(h, 1, 1))

        # sposta sul punto; la penna si abbassa dopo il primo spostamento,
        # da li' traccia segmenti tra punti consecutivi
        t.goto(x, y); t.pendown()
