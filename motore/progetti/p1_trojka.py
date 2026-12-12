import sys, os
QUI = os.path.dirname(os.path.abspath(__file__))
MOTORE = os.path.dirname(QUI)
sys.path.insert(0, MOTORE)
import engine as E
IMG = os.path.join(MOTORE, "immagini") + "/"
OUT = os.path.join(os.path.dirname(MOTORE), "_render")
I = IMG + "p1/trojka.jpg"
S = [
 (3.6, I, "fill", (0.41, 0.43, 0.32), (0.41, 0.43, 0.285), "Questo ragazzo morì pochi anni dopo aver posato per questo quadro."),
 (4.0, I, "fit", 1.0, 1.04, "Mosca, 1866. Tre bambini trascinano una botte d'acqua ghiacciata."),
 (4.0, I, "fill", (0.52, 0.60, 0.36), (0.52, 0.60, 0.32), "Li chiamavano apprendisti. Erano bambini che lavoravano."),
 (3.8, I, "fill", (0.42, 0.62, 0.78), (0.42, 0.60, 0.70), "Perov cercò a lungo il volto per quello al centro."),
 (3.4, I, "fill", (0.41, 0.48, 0.50), (0.41, 0.47, 0.44), "Lo trovò per strada. Si chiamava Vasja."),
 (4.0, I, "fill", (0.535, 0.47, 0.30), (0.535, 0.47, 0.27), "Sua madre era vedova. Aveva già perso gli altri figli."),
 (3.8, I, "fill", (0.15, 0.68, 0.42), (0.16, 0.68, 0.38), "Anni dopo, una donna bussò alla porta di Perov."),
 (3.2, I, "fill", (0.405, 0.42, 0.22), (0.405, 0.42, 0.20), "Era lei. Vasja era morto."),
 (4.0, I, "fill", (0.69, 0.52, 0.55), (0.69, 0.52, 0.50), "Aveva messo da parte i soldi di un inverno. Per comprare il quadro."),
 (3.8, I, "fit", 1.04, 1.0, "Ma il quadro era già nella galleria di Tret'jakov."),
 (4.6, I, "fill", (0.41, 0.45, 0.46), (0.41, 0.44, 0.38), "Perov la accompagnò. Lei si inginocchiò davanti a suo figlio."),
 (5.0, I, "card", None, None, dict(titolo="Trojka", autore="Vasilij Perov · 1866",
                                    valore="Stima: 3–6 milioni €", luogo="Galleria Tret'jakov, Mosca")),
]
if __name__ == "__main__":
    out = os.path.join(OUT, "p1")
    os.makedirs(out, exist_ok=True)
    sc = E.build(S)
    what = sys.argv[1] if len(sys.argv) > 1 else "contact"
    if what in ("contact", "all"): E.contact(sc, f"{out}/anteprime.jpg")
    if what in ("slides", "all"): E.slides(sc, f"{out}/tiktok")
    if what in ("render", "all"): E.render(sc, f"{out}/P1 Perov Trojka v5.mp4")
