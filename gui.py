"""Interfaccia grafica: parametri a sinistra, disegno a destra, nella stessa finestra.

Uso:  uv run gui.py

Tutto con la libreria standard: tkinter per i controlli e turtle per disegnare.
turtle e' costruito sopra tkinter, quindi convivono: invece della finestra di
turtle.Turtle() si usa turtle.RawTurtle su una tk.Canvas messa dentro la finestra.

Il modulo dei parametri si genera dalla firma di disegna() di ogni figura,
come le opzioni di main.py: un parametro nuovo appare qui da solo.
"""

import time
import tkinter as tk
import turtle
from tkinter import colorchooser, filedialog, messagebox, ttk

from PIL import Image, ImageDraw

import mandelbrot
from main import FIGURE, FORME_TARTARUGA, parametri

LATO_TELA = 800  # le figure sono dimensionate per una finestra di 800 pixel


def salva_png(tela, percorso, scala=2):
    """Salva il contenuto di una tk.Canvas come PNG.

    Tk sa esportare la tela solo in PostScript (che per diventare PNG
    richiede Ghostscript). Qui invece si rileggono gli oggetti disegnati da
    turtle (linee e poligoni pieni) e si ridisegnano con Pillow.
    Si disegna a `scala` volte la dimensione e poi si rimpicciolisce:
    i bordi vengono sfumati (antialiasing), piu' puliti dello schermo.
    """
    larghezza, altezza = int(tela.cget("width")), int(tela.cget("height"))
    # turtle mette l'origine (0, 0) al centro: l'angolo in alto a sinistra
    # della tela ha coordinate (-larghezza/2, -altezza/2)
    x0, y0 = -larghezza // 2, -altezza // 2

    def rgb(colore):  # qualsiasi colore Tk ("white", "#ff6ec7"...) -> (r, g, b)
        return tuple(c >> 8 for c in tela.winfo_rgb(colore))

    img = Image.new("RGB", (larghezza * scala, altezza * scala), rgb(tela.cget("bg")))
    penna = ImageDraw.Draw(img)

    for oggetto in tela.find_all():  # in ordine di disegno: i piu' recenti sopra
        tipo = tela.type(oggetto)
        if tipo not in ("line", "polygon"):  # es. l'immagine di sfondo di turtle
            continue
        colore = tela.itemcget(oggetto, "fill")
        if not colore:  # oggetti vuoti di turtle (es. la tartaruga nascosta)
            continue
        c = tela.coords(oggetto)
        punti = [((x - x0) * scala, (y - y0) * scala) for x, y in zip(c[::2], c[1::2])]
        if tipo == "polygon" and len(punti) >= 3:
            penna.polygon(punti, fill=rgb(colore))  # riempimenti (Sierpinski)
        elif tipo == "line" and len(punti) >= 2:
            spessore = max(1, round(float(tela.itemcget(oggetto, "width")) * scala))
            penna.line(punti, fill=rgb(colore), width=spessore, joint="curve")
            if spessore > 2:
                # turtle disegna linee con estremi arrotondati: Pillow no,
                # quindi un cerchio su ogni punto (rami dell'albero, Mandelbrot)
                r = spessore / 2
                for x, y in punti:
                    penna.ellipse((x - r, y - r, x + r, y + r), fill=rgb(colore))

    img.resize((larghezza, altezza), Image.LANCZOS).save(percorso)


class Interrotto(Exception):
    """Sollevata dentro la ricorsione per fermare il disegno a meta'."""


class Tartaruga(turtle.RawTurtle):
    """RawTurtle che si puo' fermare durante il disegno.

    Durante il disegno turtle ridisegna lo schermo e intanto tkinter gestisce
    i click: premere Stop imposta `ferma`. Le figure si muovono solo con
    forward, backward e goto: controllare il flag li' basta a interrompere
    qualsiasi ricorsione, lanciando Interrotto fino a App.disegna().
    """

    ferma = False

    def _controlla(self):
        if self.ferma:
            raise Interrotto

    def forward(self, distanza):
        self._controlla()
        super().forward(distanza)

    def backward(self, distanza):
        self._controlla()
        super().backward(distanza)

    def goto(self, x, y=None):
        self._controlla()
        super().goto(x, y)


class App:
    def __init__(self, root):
        self.root = root
        root.title("Disegni con turtle")
        root.protocol("WM_DELETE_WINDOW", self.chiudi)
        self.disegnando = False
        self.chiusura_richiesta = False
        self.campi = {}  # nome parametro -> (StringVar, tipo del default)

        # --- tela di turtle a destra ---
        tela = tk.Canvas(root, width=LATO_TELA, height=LATO_TELA, highlightthickness=0)
        tela.grid(row=0, column=1)
        self.schermo = turtle.TurtleScreen(tela)
        self.schermo.bgcolor("black")
        self.t = Tartaruga(self.schermo)
        # zoom col mouse su Mandelbrot e Julia: sinistro ingrandisce, destro rimpicciolisce
        # (Button-3 = destro su Linux/Windows, Button-2 = destro su macOS)
        tela.bind("<Button-1>", lambda e: self.zoom_mouse(e, 2))
        tela.bind("<Button-2>", lambda e: self.zoom_mouse(e, 0.5))
        tela.bind("<Button-3>", lambda e: self.zoom_mouse(e, 0.5))

        # --- pannello dei controlli a sinistra ---
        pannello = ttk.Frame(root, padding=10)
        pannello.grid(row=0, column=0, sticky="ns")
        pannello.columnconfigure(1, weight=1)

        ttk.Label(pannello, text="Figura").grid(row=0, column=0, sticky="w")
        self.figura = tk.StringVar(value=next(iter(FIGURE)))
        scelta = ttk.Combobox(pannello, textvariable=self.figura, values=list(FIGURE),
                              state="readonly")
        scelta.grid(row=0, column=1, sticky="ew", pady=2)
        scelta.bind("<<ComboboxSelected>>", lambda e: self.crea_campi())

        # opzioni comuni a tutte le figure
        ttk.Label(pannello, text="Tartaruga").grid(row=1, column=0, sticky="w")
        self.forma = tk.StringVar(value="turtle")
        ttk.Combobox(pannello, textvariable=self.forma, values=FORME_TARTARUGA,
                     state="readonly").grid(row=1, column=1, sticky="ew", pady=2)
        ttk.Label(pannello, text="Sfondo").grid(row=2, column=0, sticky="w")
        self.sfondo = tk.StringVar(value="black")
        self.campo_colore(pannello, self.sfondo, riga=2)

        # parametri della figura scelta: riempito da crea_campi()
        self.riquadro = ttk.LabelFrame(pannello, text="Parametri", padding=8)
        self.riquadro.grid(row=3, column=0, columnspan=2, sticky="ew", pady=8)
        self.riquadro.columnconfigure(1, weight=1)

        pulsanti = ttk.Frame(pannello)
        pulsanti.grid(row=4, column=0, columnspan=2, sticky="ew")
        self.btn_disegna = ttk.Button(pulsanti, text="Disegna", command=self.disegna)
        self.btn_stop = ttk.Button(pulsanti, text="Stop", command=self.stop, state="disabled")
        self.btn_pulisci = ttk.Button(pulsanti, text="Pulisci", command=self.pulisci)
        btn_default = ttk.Button(pulsanti, text="Default", command=self.crea_campi)
        self.btn_salva = ttk.Button(pulsanti, text="Salva PNG", command=self.salva)
        for b in (self.btn_disegna, self.btn_stop, self.btn_pulisci, btn_default,
                  self.btn_salva):
            b.pack(side="left", expand=True, fill="x", padx=1)

        self.stato = ttk.Label(pannello, text="Pronto")
        self.stato.grid(row=5, column=0, columnspan=2, sticky="w", pady=6)

        # spiegazione della figura: la docstring del suo modulo
        self.guida = tk.Text(pannello, width=50, height=18, wrap="word",
                             relief="flat", font="TkFixedFont")
        self.guida.grid(row=6, column=0, columnspan=2, sticky="nsew")
        pannello.rowconfigure(6, weight=1)

        root.bind("<Return>", lambda e: self.disegna())  # Invio = Disegna
        self.crea_campi()

    def campo_colore(self, genitore, var, riga):
        """Casella di testo per un colore + pulsante che apre il selettore."""
        cornice = ttk.Frame(genitore)
        cornice.grid(row=riga, column=1, sticky="ew", pady=2)
        ttk.Entry(cornice, textvariable=var, width=12).pack(side="left", fill="x", expand=True)
        ttk.Button(cornice, text="…", width=3,
                   command=lambda: self.scegli_colore(var)).pack(side="left")

    def scegli_colore(self, var):
        try:
            _, esadecimale = colorchooser.askcolor(color=var.get(), parent=self.root)
        except tk.TclError:  # testo attuale non e' un colore valido: parti da zero
            _, esadecimale = colorchooser.askcolor(parent=self.root)
        if esadecimale:
            var.set(esadecimale)

    def crea_campi(self):
        """Ricrea i campi dei parametri per la figura scelta, con i default."""
        for widget in self.riquadro.winfo_children():
            widget.destroy()
        self.campi = {}
        modulo = FIGURE[self.figura.get()]
        for riga, par in enumerate(parametri(modulo)):
            ttk.Label(self.riquadro, text=par.name).grid(row=riga, column=0, sticky="w",
                                                         padx=(0, 8))
            var = tk.StringVar(value=str(par.default))
            if par.name.startswith("colore"):
                self.campo_colore(self.riquadro, var, riga)
            else:
                ttk.Entry(self.riquadro, textvariable=var, width=14).grid(
                    row=riga, column=1, sticky="ew", pady=2)
            self.campi[par.name] = (var, type(par.default))

        self.guida.config(state="normal")
        self.guida.delete("1.0", "end")
        self.guida.insert("1.0", modulo.__doc__ or "")
        self.guida.config(state="disabled")

    def leggi_parametri(self):
        """Converte il testo dei campi nel tipo del default; None se un valore e' sbagliato."""
        valori = {}
        for nome, (var, tipo) in self.campi.items():
            testo = var.get().strip()
            try:
                valori[nome] = tipo(testo)
            except ValueError:
                messagebox.showerror("Valore non valido",
                                     f"{nome}: '{testo}' non e' un {tipo.__name__}",
                                     parent=self.root)
                return None
        return valori

    def occupato(self, si):
        """Abilita/disabilita i pulsanti durante il disegno."""
        self.disegnando = si
        self.btn_disegna.config(state="disabled" if si else "normal")
        self.btn_pulisci.config(state="disabled" if si else "normal")
        self.btn_salva.config(state="disabled" if si else "normal")
        self.btn_stop.config(state="normal" if si else "disabled")
        if si:
            self.stato.config(text="Disegno in corso…")

    def disegna(self):
        # durante il disegno tkinter gestisce ancora tasti e click: evita di
        # far partire un secondo disegno dentro il primo
        if self.disegnando:
            return
        valori = self.leggi_parametri()
        if valori is None:
            return
        try:
            self.schermo.bgcolor(self.sfondo.get())
        except (tk.TclError, turtle.TurtleGraphicsError):
            messagebox.showerror("Colore non valido", f"Sfondo: '{self.sfondo.get()}'",
                                 parent=self.root)
            return

        t = self.t
        t.ferma = False
        t.reset()  # cancella il disegno precedente e riporta la tartaruga al centro
        t.speed(0)  # niente animazione del singolo segmento: la velocita' la decide tracer
        t.shape(self.forma.get())
        t.color("white")
        t.showturtle()

        self.occupato(True)
        inizio = time.perf_counter()
        try:
            FIGURE[self.figura.get()].disegna(t, **valori)
            esito = f"Fatto in {time.perf_counter() - inizio:.1f} s"
        except Interrotto:
            esito = "Interrotto"
        except Exception as errore:  # es. r = 0 nello spirografo, colore sbagliato
            esito = "Errore"
            messagebox.showerror("Errore nel disegno", f"{type(errore).__name__}: {errore}",
                                 parent=self.root)
        finally:
            self.occupato(False)

        if self.chiusura_richiesta:  # finestra chiusa durante il disegno
            self.root.destroy()
            return
        t.hideturtle()
        self.schermo.update()  # mostra il disegno completo
        self.stato.config(text=esito)

    def stop(self):
        self.t.ferma = True  # la prossima mossa della tartaruga lancia Interrotto

    def zoom_mouse(self, evento, fattore):
        """Mandelbrot/Julia: centra sul punto cliccato, moltiplica lo zoom e ridisegna.

        Vale per ogni figura che ha i parametri della vista sul piano complesso.
        """
        vista = {"larghezza", "centro_x", "centro_y", "zoom"}
        if not vista <= self.campi.keys() or self.disegnando:
            return
        valori = self.leggi_parametri()
        if valori is None:
            return
        tela = self.schermo.getcanvas()
        # coordinate del click -> coordinate turtle: canvasx/canvasy tengono conto
        # dell'origine al centro, il meno ribalta y (in turtle cresce verso l'alto)
        x, y = tela.canvasx(evento.x), -tela.canvasy(evento.y)
        c = mandelbrot.punto(x, y, valori["larghezza"], valori["centro_x"],
                             valori["centro_y"], valori["zoom"])
        # repr: tutte le cifre del float, servono per gli zoom profondi
        self.campi["centro_x"][0].set(repr(c.real))
        self.campi["centro_y"][0].set(repr(c.imag))
        self.campi["zoom"][0].set(repr(valori["zoom"] * fattore))
        self.disegna()

    def salva(self):
        percorso = filedialog.asksaveasfilename(
            parent=self.root, title="Salva disegno", defaultextension=".png",
            filetypes=[("Immagine PNG", "*.png")], initialfile=f"{self.figura.get()}.png")
        if not percorso:  # finestra annullata
            return
        try:
            salva_png(self.schermo.getcanvas(), percorso)
        except OSError as errore:  # cartella non scrivibile, disco pieno...
            messagebox.showerror("Salvataggio non riuscito", str(errore), parent=self.root)
            return
        self.stato.config(text=f"Salvato: {percorso}")

    def pulisci(self):
        self.t.reset()
        self.t.hideturtle()
        self.schermo.update()
        self.stato.config(text="Pronto")

    def chiudi(self):
        # chiudere la finestra mentre turtle disegna farebbe fallire il disegno:
        # prima lo si ferma, poi disegna() distrugge la finestra
        if self.disegnando:
            self.chiusura_richiesta = True
            self.stop()
        else:
            self.root.destroy()


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
