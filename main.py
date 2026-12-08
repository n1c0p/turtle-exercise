"""Punto di ingresso: sceglie cosa disegnare e con quali parametri.

Uso:
  uv run main.py                          menu interattivo
  uv run main.py --help                   elenco delle figure
  uv run main.py koch --help              parametri di una figura, con i default
  uv run main.py koch --livello 5 --velocita 3
  uv run main.py mandelbrot --zoom 50 --centro-x -0.745 --centro-y 0.11
  uv run main.py albero --angolo 40 --tartaruga arrow --sfondo navy

Ogni figura e' un modulo con una funzione  disegna(t, parametro=default, ...).
Le opzioni da riga di comando sono generate LEGGENDO la firma di disegna():
per aggiungere un parametro basta aggiungerlo li', con un default.
Per aggiungere una figura: nuovo file con disegna() e una riga in FIGURE.
"""

import argparse
import inspect
import shlex
import turtle

import albero
import armonografo
import drago
import epitrocoide
import felce
import fillotassi
import hilbert
import julia
import koch
import levy
import lissajous
import lsystem
import mandelbrot
import pianta
import pitagora
import rosa
import sierpinski
import spirograph
import tappeto

FIGURE = {
    # curve matematiche
    "spirografo": spirograph,
    "epitrocoide": epitrocoide,
    "rosa": rosa,
    "lissajous": lissajous,
    "armonografo": armonografo,
    # frattali ricorsivi
    "koch": koch,
    "albero": albero,
    "pitagora": pitagora,
    "sierpinski": sierpinski,
    "tappeto": tappeto,
    "drago": drago,
    "levy": levy,
    "hilbert": hilbert,
    "lsystem": lsystem,
    # frattali a punti / insiemi
    "felce": felce,
    "mandelbrot": mandelbrot,
    "julia": julia,
    # pattern generativi
    "fillotassi": fillotassi,
    "pianta": pianta,
}

FORME_TARTARUGA = ["turtle", "arrow", "classic", "circle", "square", "triangle"]


def parametri(modulo):
    """Parametri di disegna() che hanno un default (tutti tranne t)."""
    return [p for p in inspect.signature(modulo.disegna).parameters.values()
            if p.default is not p.empty]


def crea_parser():
    parser = argparse.ArgumentParser(
        description="Disegni con turtle.", epilog=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)

    # opzioni valide per tutte le figure
    comuni = argparse.ArgumentParser(add_help=False)
    comuni.add_argument("--tartaruga", default="turtle", choices=FORME_TARTARUGA,
                        help="forma della tartaruga (default: turtle)")
    comuni.add_argument("--sfondo", default="black",
                        help="colore di sfondo, nome o #rrggbb (default: black)")
    comuni.add_argument("--dimensione", type=int, default=800,
                        help="lato della finestra in pixel (default: 800)")

    sotto = parser.add_subparsers(dest="figura", required=True, metavar="FIGURA",
                                  help=", ".join(FIGURE))
    for nome, modulo in FIGURE.items():
        p = sotto.add_parser(nome, parents=[comuni], description=modulo.__doc__,
                             formatter_class=argparse.RawDescriptionHelpFormatter)
        # un'opzione --nome per ogni parametro: il tipo e' quello del default
        # (int, float, str), cosi' argparse converte e controlla da solo
        for par in parametri(modulo):
            p.add_argument("--" + par.name.replace("_", "-"), dest=par.name,
                           type=type(par.default), default=par.default,
                           help=f"default: {par.default}")
    return parser


def menu(parser):
    """Chiede figura e parametri da tastiera; restituisce gli argomenti letti."""
    nomi = list(FIGURE)
    print("Cosa vuoi disegnare?")
    for i, nome in enumerate(nomi, 1):
        print(f"  {i}. {nome}")
    while True:
        scelta = input("Numero: ").strip()
        if scelta.isdigit() and 1 <= int(scelta) <= len(nomi):
            nome = nomi[int(scelta) - 1]
            break
        print("Scelta non valida.")

    print(f"\nParametri di {nome} (invio = tutti i default):")
    for par in parametri(FIGURE[nome]):
        print(f"  --{par.name.replace('_', '-')} {par.default}")
    extra = input("Esempio '--livello 5 --velocita 3': ")
    # shlex divide la stringa come farebbe la shell; argparse la valida
    return parser.parse_args([nome] + shlex.split(extra))


def main():
    import sys
    parser = crea_parser()
    args = parser.parse_args() if len(sys.argv) > 1 else menu(parser)
    modulo = FIGURE[args.figura]

    turtle.setup(args.dimensione, args.dimensione)
    turtle.bgcolor(args.sfondo)
    turtle.title(args.figura)

    t = turtle.Turtle()
    t.speed(0)  # niente animazione del singolo segmento: la velocita' la decide tracer
    t.shape(args.tartaruga); t.color("white")  # tartaruga visibile mentre disegna

    # passa a disegna() solo i suoi parametri, presi dagli argomenti letti
    modulo.disegna(t, **{p.name: getattr(args, p.name) for p in parametri(modulo)})

    t.hideturtle()
    turtle.update()  # mostra il disegno completo
    turtle.done()    # tiene aperta la finestra


if __name__ == "__main__":
    main()
