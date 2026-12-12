import sys, os
QUI = os.path.dirname(os.path.abspath(__file__))
MOTORE = os.path.dirname(QUI)
sys.path.insert(0, MOTORE)
import engine as E
IMG = os.path.join(MOTORE, "immagini") + "/"
OUT = os.path.join(os.path.dirname(MOTORE), "_render")
D = IMG + "p3/"
I = IMG + "p3/bosch.jpg"
S = [
 (3.6, D+"volto.jpg", "fill", (0.50, 0.45, 1.0), (0.52, 0.43, 0.90), "Quest'uomo ha pochi secondi per salvarsi l'anima."),
 (4.0, I, "fit", 1.0, 1.04, "^Bosch, verso il 1490. Un uomo è sul letto di morte."),
 (4.0, D+"morte.jpg", "fill", (0.50, 0.44, 1.0), (0.50, 0.40, 0.90), "Alla porta è arrivata la Morte. Ha già in mano la freccia."),
 (3.6, D+"angelo.jpg", "fill", (0.65, 0.36, 0.76), (0.66, 0.34, 0.68), "^Un angelo lo sostiene e gli indica la finestra."),
 (4.0, D+"croce.jpg", "fill", (0.50, 0.50, 1.0), (0.50, 0.46, 0.90), "Lassù c'è un crocifisso. Da lì scende un solo raggio di luce."),
 (4.0, D+"sacco.jpg", "fill", (0.50, 0.55, 1.0), (0.52, 0.52, 0.90), "^Ma da sotto le tende spunta un demone. Gli offre un sacco d'oro."),
 (4.0, D+"lanterna.jpg", "fill", (0.50, 0.50, 1.0), (0.52, 0.46, 0.90), "Sopra il letto ne aspetta un altro. Ha una lanterna con il fuoco dell'Inferno."),
 (3.8, D+"vecchio.jpg", "fill", (0.50, 0.46, 1.0), (0.48, 0.42, 0.90), "Più in basso c'è un vecchio. Forse è lui, qualche anno prima."),
 (4.0, D+"topo.jpg", "fill", (0.50, 0.55, 1.0), (0.48, 0.55, 0.90), "^Con una mano mette monete nel forziere. Le raccoglie un demone dal muso di topo."),
 (4.0, D+"rosario.jpg", "fill", (0.50, 0.55, 1.0), (0.50, 0.58, 0.90), "^Con l'altra sgrana il rosario. Vuole servire Dio e il denaro insieme."),
 (3.8, D+"carta.jpg", "fill", (0.50, 0.45, 0.88), (0.50, 0.45, 0.80), "Sotto il forziere, un altro demone sventola un documento sigillato."),
 (4.4, D+"volto.jpg", "fill", (0.45, 0.47, 0.75), (0.45, 0.45, 0.68), "Bosch non ci dice cosa sceglie. Lo lascia decidere a noi."),
 (5.0, I, "card", None, None, dict(titolo="La morte e l'avaro", autore="Hieronymus Bosch · 1485–1490 circa",
                                    valore="Stima: oltre 100 milioni €", luogo="National Gallery of Art, Washington")),
]
if __name__ == "__main__":
    out = os.path.join(OUT, "p3"); os.makedirs(out, exist_ok=True)
    sc = E.build(S)
    what = sys.argv[1] if len(sys.argv) > 1 else "contact"
    if what in ("contact", "all"): E.contact(sc, f"{out}/anteprime.jpg")
    if what in ("render", "all"): E.render(sc, f"{out}/P3 Bosch La morte e l'avaro v1.mp4")
