# turtle-exercise

Disegni animati con il modulo `turtle` di Python: 19 figure tra curve matematiche
(spirografo, rosa, Lissajous, armonografo...), frattali (Koch, Hilbert, Mandelbrot,
Julia, felce di Barnsley, generatore L-system...) e pattern generativi. Unica
dipendenza: Pillow, per salvare in PNG dall'interfaccia grafica (uv la installa
da solo).

## Requisiti

- [uv](https://docs.astral.sh/uv/)
- Python ≥ 3.12 con `tkinter` (incluso nei Python installati da uv; con il Python
  di sistema su Debian/Ubuntu può servire `sudo apt install python3-tk`)

## Avvio

### Interfaccia grafica

```bash
uv run gui.py
```

Finestra unica: parametri a sinistra, disegno a destra.

- **Figura**: scegli cosa disegnare; i campi dei parametri si aggiornano da soli
- **Tartaruga** / **Sfondo**: forma della tartaruga e colore di sfondo
- **Parametri**: un campo per ogni parametro della figura; per i colori il pulsante
  `…` apre il selettore
- **Disegna** (o `Invio`), **Stop** per interrompere, **Pulisci**, **Default** per
  ripristinare i valori iniziali
- **Salva PNG**: salva il disegno come immagine 800×800 (bordi sfumati, più puliti
  che a schermo)
- **Zoom su Mandelbrot e Julia**: click sinistro centra sul punto e ingrandisce ×2, click
  destro rimpicciolisce ×2. I campi `centro-x`, `centro-y` e `zoom` si aggiornano,
  così puoi copiarli o salvare il PNG. Zoomando in profondità alza `iterazioni`
- sotto i pulsanti: spiegazione della figura e tempo impiegato

Con `velocita` a `0` il disegno è istantaneo ma la finestra non risponde (Stop
compreso) finché non ha finito.

### Riga di comando

Menu interattivo: scegli la figura dal numero, poi scrivi i parametri o premi invio
per i default.

```bash
uv run main.py
```

Da riga di comando:

```bash
uv run main.py FIGURA [opzioni]
```

Elenco figure e parametri (con i default):

```bash
uv run main.py --help
uv run main.py koch --help
```

## Esempi

```bash
uv run main.py spirografo
uv run main.py spirografo --R 7 --r 3 --d 3 --hue-da 0.9 --hue-a 0.5
uv run main.py koch --livello 5 --velocita 3
uv run main.py albero --angolo 40 --riduzione 0.75 --tartaruga arrow --sfondo navy
uv run main.py sierpinski --livello 7 --velocita 0
uv run main.py drago --livello 14 --velocita 20 --colore orange
uv run main.py mandelbrot --zoom 50 --centro-x -0.745 --centro-y 0.11 --iterazioni 200
uv run main.py julia --c-x -0.4 --c-y 0.6
uv run main.py lsystem --preset cespuglio --livelli 4
uv run main.py lsystem --preset personalizzato --assioma F --regole "F=F+F-F-F+F" --angolo 90 --livelli 4
uv run main.py rosa --n 7 --d 3
uv run main.py fillotassi --angolo 137.0
uv run main.py pianta --seme 42
```

## Opzioni comuni

Valide per ogni figura.

| Opzione | Default | Significato |
|---|---|---|
| `--tartaruga` | `turtle` | forma della tartaruga: `turtle`, `arrow`, `classic`, `circle`, `square`, `triangle` |
| `--sfondo` | `black` | colore di sfondo (nome o `#rrggbb`) |
| `--dimensione` | `800` | lato della finestra in pixel |

### Velocità

Ogni figura ha `--velocita N`: lo schermo si aggiorna ogni N movimenti.

- `1` = si vede ogni singolo passo (più lento)
- numero più alto = animazione più veloce
- `0` = disegno istantaneo, si vede solo il risultato

In `mandelbrot` e `julia` N indica ogni quante **righe** aggiornare lo schermo.

## Figure e parametri

### `spirografo`

Ipotrocoide: penna su un cerchio di raggio `r` che rotola dentro uno di raggio `R`.
Petali = R / mcd(R, r).

| Opzione | Default | Significato |
|---|---|---|
| `--R` | `8` | raggio cerchio fisso (intero) |
| `--r` | `3` | raggio cerchio che rotola (intero, ≠ 0) |
| `--d` | `5.0` | distanza penna dal centro del cerchio piccolo |
| `--scala` | `36.0` | pixel per unità |
| `--punti` | `900` | segmenti della curva |
| `--hue-da` / `--hue-a` | `0.4` / `0.13` | tonalità iniziale / finale (0–1) |
| `--velocita` | `1` | |

### `koch`

Fiocco di Koch.

| Opzione | Default | Significato |
|---|---|---|
| `--livello` | `4` | profondità ricorsione (segmenti = 3·4ⁿ) |
| `--lato` | `450` | lato del triangolo iniziale |
| `--colore` | `#00ffcc` | colore linea |
| `--velocita` | `1` | |

### `albero`

Albero binario.

| Opzione | Default | Significato |
|---|---|---|
| `--livello` | `10` | numero di biforcazioni (rami = 2ⁿ − 1) |
| `--lunghezza` | `150` | lunghezza del tronco |
| `--angolo` | `25.0` | apertura dei rami in gradi |
| `--riduzione` | `0.7` | rapporto lunghezza figlio / padre |
| `--colore` | `#7CFC00` | colore rami |
| `--velocita` | `1` | |

### `sierpinski`

Triangolo di Sierpinski.

| Opzione | Default | Significato |
|---|---|---|
| `--livello` | `5` | profondità ricorsione (triangoli = 3ⁿ) |
| `--lato` | `600` | lato del triangolo esterno |
| `--colore` | `#ffd700` | colore riempimento |
| `--velocita` | `5` | il riempimento è lento: meglio valori alti |

### `drago`

Curva del drago di Heighway.

| Opzione | Default | Significato |
|---|---|---|
| `--livello` | `12` | profondità ricorsione (segmenti = 2ⁿ) |
| `--lunghezza` | `350` | distanza tra inizio e fine curva |
| `--colore` | `#ff6ec7` | colore linea |
| `--velocita` | `2` | |

### `mandelbrot`

Insieme di Mandelbrot, disegnato riga per riga.

| Opzione | Default | Significato |
|---|---|---|
| `--iterazioni` | `60` | tentativi per punto (più alto = bordi più dettagliati) |
| `--passo` | `4` | dimensione di un "pixel" (più basso = più definito, più lento) |
| `--larghezza` | `640` | lato dell'immagine in pixel |
| `--centro-x` / `--centro-y` | `-0.6` / `0.0` | centro sul piano complesso |
| `--zoom` | `1.0` | ingrandimento |
| `--hue` | `0.6` | tonalità di partenza (0–1) |
| `--velocita` | `2` | righe per aggiornamento |

Nell'interfaccia grafica si esplora col mouse (click sinistro / destro).
Zoom interessanti: `--centro-x -0.745 --centro-y 0.11 --zoom 50`,
`--centro-x -1.25 --centro-y 0.02 --zoom 20`.

### Altre figure

Parametri completi e default: `uv run main.py FIGURA --help`, oppure nella GUI.

**Curve matematiche**

- `epitrocoide`: lo spirografo "al contrario", il cerchio rotola *fuori*.
  Parametri come `spirografo` (`--R`, `--r`, `--d`), scala automatica con `--raggio`.
- `rosa`: r = cos(k·θ) con k = n/d. `--n`, `--d` (k intero dispari = k petali, pari = 2k).
- `lissajous`: due oscillazioni, `--a`, `--b` (frequenze) e `--fase` in gradi.
- `armonografo`: due pendoli che si smorzano. Frequenze `--f1`…`--f4`, fasi
  `--fase1`…`--fase4`, `--smorzamento`, `--durata`.

**Frattali ricorsivi**

- `pitagora`: albero di quadrati. `--livello`, `--lato`, `--angolo` (45 = simmetrico).
- `tappeto`: tappeto di Sierpinski. `--livello`, `--lato`, `--colore`.
- `levy`: curva C di Lévy. `--livello`, `--lunghezza`, `--colore`.
- `hilbert`: curva che riempie il quadrato, sfumata lungo il percorso. `--livello`, `--lato`.
- `lsystem`: generatore a regole di riscrittura, scala e centra da solo.
  `--preset` tra `pianta`, `cespuglio`, `koch`, `hilbert`, `drago`, `sierpinski`,
  `gosper`, oppure `personalizzato` per usare `--assioma`, `--regole` (separate da `;`),
  `--angolo`, `--direzione`. Simboli: `F`/`G` avanti, `f` salto, `+`/`-` gira,
  `[`/`]` ramo, `|` inversione.

**Frattali a punti e insiemi**

- `felce`: felce di Barnsley, punti casuali con 4 trasformazioni. `--punti`, `--altezza`,
  `--colore`, `--diametro`.
- `julia`: come Mandelbrot ma con c fisso (`--c-x`, `--c-y`); stessi parametri di vista
  e zoom col mouse. Da provare: `-0.4 0.6`, `0.285 0.01`, `-0.70176 -0.3842`.

**Pattern generativi**

- `fillotassi`: semi del girasole con l'angolo aureo. `--punti`, `--angolo` (prova
  137.0 o 138.0), `--spaziatura`, `--diametro`.
- `pianta`: albero con rami casuali. `--variazione` (quanto è storto), `--seme`
  (0 = nuova a ogni disegno, altro numero = sempre la stessa pianta).

## Struttura

```
gui.py          interfaccia grafica (tkinter + turtle)
main.py         menu + riga di comando, sceglie la figura
spirograph.py   spirografo
koch.py         fiocco di Koch
albero.py       albero binario
sierpinski.py   triangolo di Sierpinski
drago.py        curva del drago
mandelbrot.py   insieme di Mandelbrot (+ disegno condiviso con julia.py)
julia.py        insiemi di Julia
epitrocoide.py  rosa.py  lissajous.py  armonografo.py       curve matematiche
pitagora.py  tappeto.py  levy.py  hilbert.py  lsystem.py    frattali ricorsivi
felce.py  fillotassi.py  pianta.py                          punti e pattern
```

Ogni file di figura espone `disegna(t, parametro=default, ...)`. Le opzioni da riga
di comando sono generate leggendo la firma di `disegna()`: il tipo (int, float,
testo) è quello del default, e gli `_` diventano `-` (`centro_x` → `--centro-x`).
Allo stesso modo `gui.py` genera un campo per ogni parametro.

Le figure usano `t.screen.tracer()` / `t.screen.update()` (lo schermo della propria
tartaruga) e non `turtle.tracer()`: così funzionano sia nella finestra di `main.py`
sia nella tela dell'interfaccia grafica.

## Aggiungere una figura

1. Crea `nuova.py` con una funzione `disegna(t, ...)`: ogni parametro con un default
   diventa automaticamente un'opzione `--parametro` e un campo nell'interfaccia.
   Per la velocità usa `t.screen.tracer(...)`, non `turtle.tracer(...)`.
   Non usare nomi già presi dalle opzioni comuni (`tartaruga`, `sfondo`, `dimensione`).
2. In `main.py` aggiungi `import nuova` e la riga `"nuova": nuova,` nel dizionario `FIGURE`.

La docstring del file viene mostrata da `uv run main.py nuova --help` e nell'interfaccia.
