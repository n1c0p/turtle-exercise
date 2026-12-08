"""Insieme di Julia: il "cugino" di Mandelbrot.

Stessa formula  z = z*z + c, ma i ruoli si scambiano:
- Mandelbrot: z parte da 0, c e' il punto del piano (un'immagine sola)
- Julia: z parte dal punto del piano, c e' FISSO (un'immagine per ogni c)
Ogni punto c di Mandelbrot ha il suo insieme di Julia: c dentro Mandelbrot
da' un Julia "pieno", c fuori da' polvere di punti, c sul bordo le forme
piu' ricche.

Valori di c da provare:
  -0.8   0.156    spirali (default)
  -0.4   0.6      "coniglio" frastagliato
   0.285 0.01     ramificazioni
  -0.70176 -0.3842  dendriti
   0     1        "dendrite" sottile

Parametri:
  c_x, c_y    parte reale e immaginaria della costante c
  iterazioni  tentativi massimi per punto
  passo       dimensione di un "pixel" in pixel veri
  larghezza   lato dell'immagine, in pixel
  centro_x, centro_y, zoom   vista sul piano (nella GUI: zoom col mouse)
  hue         tonalita' di partenza dei colori (0-1)
  velocita    righe disegnate prima di aggiornare lo schermo (0 = istantaneo)
"""

from mandelbrot import disegna_insieme, fuga


def disegna(t, c_x=-0.8, c_y=0.156, iterazioni=120, passo=4, larghezza=640,
            centro_x=0.0, centro_y=0.0, zoom=1.0, hue=0.55, velocita=2):
    c = complex(c_x, c_y)
    # stesso disegno di Mandelbrot: cambia solo da dove parte z e chi e' c
    disegna_insieme(t, lambda p: fuga(p, c, iterazioni), iterazioni, passo, larghezza,
                    centro_x, centro_y, zoom, hue, velocita)
