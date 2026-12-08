"""L-system: un generatore di frattali a regole di riscrittura.

Si parte da una stringa (assioma) e a ogni livello si sostituisce ogni
simbolo con la sua regola. Esempio Koch: assioma F, regola F=F+F--F+F
  livello 0: F
  livello 1: F+F--F+F
  livello 2: F+F--F+F+F+F--F+F--F+F--F+F+F+F--F+F
Poi la stringa finale diventa una serie di comandi per la tartaruga:
  F, G   avanti disegnando        f   avanti senza disegnare
  +      gira a sinistra          -   gira a destra
  [      salva posizione e direzione (inizio di un ramo)
  ]      torna all'ultima posizione salvata (fine del ramo)
  |      gira di 180 gradi        altri simboli (X, Y, A, B...) ignorati:
                                  servono solo a guidare le regole
La figura viene ridimensionata e centrata da sola, a qualsiasi livello.

preset (ignora assioma/regole/angolo/direzione, tranne "personalizzato"):
  pianta, cespuglio, koch, hilbert, drago, sierpinski, gosper, personalizzato

Parametri:
  preset     figura predefinita, oppure "personalizzato" per usare i campi sotto
  livelli    quante volte applicare le regole
  assioma    stringa di partenza
  regole     regole separate da ";"  (es. "X=F+[[X]-X]-F[-FX]+X;F=FF")
  angolo     gradi per + e -
  direzione  direzione iniziale in gradi (90 = verso l'alto)
  hue_da, hue_a  sfumatura di colore dall'inizio alla fine del disegno
  velocita   ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""

from colorsys import hsv_to_rgb
from math import cos, radians, sin

PRESET = {  # nome: (assioma, regole, angolo, direzione)
    "pianta": ("X", "X=F+[[X]-X]-F[-FX]+X;F=FF", 25, 65),
    "cespuglio": ("F", "F=FF+[+F-F-F]-[-F+F+F]", 22.5, 90),
    "koch": ("F--F--F", "F=F+F--F+F", 60, 0),
    "hilbert": ("A", "A=+BF-AFA-FB+;B=-AF+BFB+FA-", 90, 0),
    "drago": ("FX", "X=X+YF+;Y=-FX-Y", 90, 0),
    "sierpinski": ("F-G-G", "F=F-G+F+G-F;G=GG", 120, 0),
    "gosper": ("F", "F=F-G--G+F++FF+G-;G=+F-GG--G-F++F+G", 60, 0),
}

MAX_SIMBOLI = 2_000_000  # oltre: memoria e tempi esplodono, meglio fermarsi
LATO_FIGURA = 700  # la figura viene scalata per stare in questo quadrato


def espandi(assioma, regole, livelli):
    """Applica le regole `livelli` volte e restituisce la stringa finale."""
    tabella = {}
    for regola in regole.split(";"):
        if not regola.strip():
            continue
        simbolo, sep, sostituto = regola.partition("=")
        if not sep or len(simbolo.strip()) != 1:
            raise ValueError(f"regola non valida: '{regola}' (forma: X=...)")
        tabella[simbolo.strip()] = sostituto.strip()
    s = assioma
    for _ in range(livelli):
        s = "".join(tabella.get(c, c) for c in s)
        if len(s) > MAX_SIMBOLI:
            raise ValueError(f"oltre {MAX_SIMBOLI} simboli: abbassa i livelli")
    return s


def percorso(s, angolo, direzione):
    """Simula la tartaruga senza disegnare: lista di (x, y, disegna?).

    Serve per conoscere le dimensioni della figura prima di disegnarla.
    """
    x = y = 0.0
    d = direzione
    pila = []
    punti = [(x, y, False)]
    for c in s:
        if c in "FGf":
            x += cos(radians(d))
            y += sin(radians(d))
            punti.append((x, y, c != "f"))
        elif c == "+":
            d += angolo
        elif c == "-":
            d -= angolo
        elif c == "|":
            d += 180
        elif c == "[":
            pila.append((x, y, d))
        elif c == "]" and pila:
            x, y, d = pila.pop()
            punti.append((x, y, False))  # salto: non disegna
    return punti


def disegna(t, preset="pianta", livelli=5, assioma="F", regole="F=F+F--F+F",
            angolo=60.0, direzione=0.0, hue_da=0.25, hue_a=0.4, velocita=4):
    t.screen.tracer(velocita)
    if preset != "personalizzato":
        if preset not in PRESET:
            raise ValueError(f"preset sconosciuto: '{preset}'. "
                             f"Disponibili: {', '.join(PRESET)}, personalizzato")
        assioma, regole, angolo, direzione = PRESET[preset]

    punti = percorso(espandi(assioma, regole, livelli), angolo, direzione)

    # scala e centra: il rettangolo che contiene la figura diventa LATO_FIGURA
    xs = [p[0] for p in punti]
    ys = [p[1] for p in punti]
    scala = LATO_FIGURA / max(max(xs) - min(xs), max(ys) - min(ys), 1e-9)
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2

    t.penup()
    for i, (x, y, giu) in enumerate(punti):
        if giu:
            h = hue_da + (hue_a - hue_da) * i / len(punti)
            t.pencolor(hsv_to_rgb(h % 1, 1, 1))
            t.pendown()
        else:
            t.penup()
        t.goto((x - cx) * scala, (y - cy) * scala)
