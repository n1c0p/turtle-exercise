"""Insieme di Mandelbrot.

Per ogni punto c del piano complesso si ripete  z = z*z + c  partendo da z = 0.
- se |z| resta piccolo per sempre, c appartiene all'insieme: pixel nero
- se |z| supera 2, prima o poi scappa all'infinito: il colore dipende da
  quante iterazioni sono servite (bordo dell'insieme = colori piu' vivaci)

Turtle non ha "pixel": si disegna riga per riga, con una penna spessa
`passo` pixel, unendo in un solo segmento i punti vicini dello stesso colore.

Parametri:
  iterazioni  tentativi massimi per punto (piu' alto = bordi piu' dettagliati, piu' lento)
  passo       dimensione di un "pixel" in pixel veri (piu' basso = piu' definito, piu' lento)
  larghezza   lato dell'immagine, in pixel
  centro_x    parte reale del centro dell'immagine
  centro_y    parte immaginaria del centro dell'immagine
  zoom        ingrandimento (1 = insieme intero; prova centro -0.745 0.11 zoom 50)
  hue         tonalita' di partenza dei colori (0-1)
  velocita    righe disegnate prima di aggiornare lo schermo (0 = istantaneo)

Nell'interfaccia grafica (gui.py) si esplora col mouse:
  click sinistro  centra sul punto cliccato e ingrandisce x2
  click destro    centra sul punto cliccato e rimpicciolisce x2
Piu' si ingrandisce, piu' servono iterazioni per vedere i dettagli del bordo
(zoom 100 -> ~200, zoom 10000 -> ~500). Oltre zoom ~1e13 l'immagine si
sgrana: e' il limite di precisione dei numeri float.
"""

from colorsys import hsv_to_rgb


def punto(px, py, larghezza, centro_x, centro_y, zoom):
    """Pixel (px, py) in coordinate turtle -> numero complesso c.

    L'immagine copre 3 unita' del piano complesso diviso zoom, centrate
    su (centro_x, centro_y). Usata sia per disegnare sia dallo zoom col mouse,
    cosi' il punto cliccato corrisponde esattamente al punto disegnato.
    """
    unita = 3.0 / (larghezza * zoom)  # quanto vale 1 pixel sul piano complesso
    return complex(centro_x + px * unita, centro_y + py * unita)


def fuga(z, c, iterazioni):
    """Ripete z = z*z + c: iterazioni prima che |z| superi 2, `iterazioni` se non scappa.

    Mandelbrot: z parte da 0 e c e' il punto del piano.
    Julia (julia.py): z parte dal punto del piano e c e' fisso.
    """
    for n in range(iterazioni):
        z = z * z + c
        if abs(z) > 2:
            return n
    return iterazioni


def disegna(t, iterazioni=60, passo=4, larghezza=640, centro_x=-0.6, centro_y=0.0,
            zoom=1.0, hue=0.6, velocita=2):
    disegna_insieme(t, lambda p: fuga(0j, p, iterazioni), iterazioni, passo, larghezza,
                    centro_x, centro_y, zoom, hue, velocita)


def disegna_insieme(t, valuta, iterazioni, passo, larghezza, centro_x, centro_y, zoom,
                    hue, velocita):
    """Disegna riga per riga; valuta(punto) restituisce le iterazioni di fuga.

    Condivisa con julia.py: cambia solo la funzione `valuta`.
    """
    # disegno manuale: lo schermo si aggiorna solo con t.screen.update()
    t.screen.tracer(0)
    t.pensize(passo)
    meta = larghezza // 2
    colonne = range(-meta, meta, passo)

    for riga, py in enumerate(range(meta, -meta, -passo)):  # dall'alto in basso
        # colore di ogni punto della riga (None = dentro l'insieme, resta nero)
        colori = []
        for px in colonne:
            n = valuta(punto(px, py, larghezza, centro_x, centro_y, zoom))
            colori.append(None if n == iterazioni
                          else hsv_to_rgb((hue + n / iterazioni) % 1, 1, 1))

        # unisce i punti consecutivi dello stesso colore in un solo segmento
        inizio = 0
        for i in range(1, len(colori) + 1):
            if i == len(colori) or colori[i] != colori[inizio]:
                if colori[inizio] is not None:
                    t.penup(); t.goto(colonne[inizio], py)
                    t.pencolor(colori[inizio]); t.pendown()
                    t.goto(colonne[i - 1] + passo, py)
                inizio = i

        if velocita and riga % velocita == 0:
            t.screen.update()  # mostra le righe fatte finora
    t.pensize(1)
