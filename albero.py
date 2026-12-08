"""Albero binario: ogni ramo si divide in due rami piu' corti.

Regola: disegna un ramo, gira a sinistra di `angolo` e disegna un albero
piu' piccolo, poi gira a destra e disegna l'altro, infine torna alla base.
I rami sono 2^livello - 1 (livello 10 = 1023).

Parametri:
  livello    profondita' della ricorsione (numero di biforcazioni)
  lunghezza  lunghezza del tronco, in pixel
  angolo     apertura di ogni ramo rispetto al padre, in gradi
  riduzione  quanto si accorcia ogni ramo (0.7 = 70% del padre)
  colore     colore dei rami
  velocita   ridisegna lo schermo ogni N movimenti (1 = ogni passo, 0 = istantaneo)
"""


def ramo(t, lung, livello, angolo, riduzione):
    """Un ramo con i suoi sotto-rami, ricorsivo.

    La tartaruga parte dalla base del ramo e, finito il disegno,
    TORNA nello stesso punto e direzione: cosi' il chiamante puo'
    disegnare il ramo successivo partendo da li'.
    """
    if livello <= 0:
        return  # caso base: niente ramo
    t.pensize(livello)  # rami spessi alla base, sottili in punta
    t.forward(lung)
    t.left(angolo)
    ramo(t, lung * riduzione, livello - 1, angolo, riduzione)  # ramo sinistro
    t.right(2 * angolo)
    ramo(t, lung * riduzione, livello - 1, angolo, riduzione)  # ramo destro
    t.left(angolo)  # ripristina la direzione...
    t.penup(); t.backward(lung); t.pendown()  # ...e torna alla base


def disegna(t, livello=10, lunghezza=150, angolo=25.0, riduzione=0.7,
            colore="#7CFC00", velocita=1):
    t.screen.tracer(velocita)
    t.pencolor(colore)
    # parte in basso al centro, puntando in alto (90 gradi)
    t.penup(); t.goto(0, -300); t.setheading(90); t.pendown()
    ramo(t, lunghezza, livello, angolo, riduzione)
    t.pensize(1)
