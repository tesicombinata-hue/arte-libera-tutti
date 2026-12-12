import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p11") + "/"
I, Q = D + "intero.jpg", D + "quadro.jpg"   # intero = con cornice (coordinate dei dettagli), quadro = senza cornice
S = [
 (3.8, I, "fill", (0.665, 0.31, 0.15), (0.665, 0.305, 0.135), "^Questa ragazza sta sentendo delle voci. Guarda dietro di lei."),
 (4.0, Q, "fit", 1.0, 1.04, "Lorena, 1424. Il giardino dei genitori di Giovanna d'Arco."),
 (3.6, I, "fill", (0.27, 0.27, 0.36), (0.27, 0.26, 0.32), "Tra gli alberi ci sono tre figure trasparenti."),
 (3.4, I, "fill", (0.33, 0.205, 0.17), (0.33, 0.20, 0.15), "L'arcangelo Michele, in armatura."),
 (3.6, I, "fill", (0.24, 0.245, 0.19), (0.24, 0.24, 0.17), "Santa Caterina e santa Margherita, con l'aureola."),
 (3.6, I, "fill", (0.24, 0.60, 0.26), (0.24, 0.60, 0.23), "Stava filando la lana. Adesso si è fermata."),
 (3.4, I, "fill", (0.84, 0.42, 0.20), (0.845, 0.42, 0.18), "Allunga la mano, come per reggersi."),
 (3.6, I, "fill", (0.665, 0.52, 0.62), (0.665, 0.50, 0.56), "Non guarda i santi. Li sente."),
 (4.0, I, "fill", (0.40, 0.36, 0.30), (0.40, 0.36, 0.27), "Le chiedono di combattere contro gli inglesi. Ha dodici anni."),
 (3.8, I, "fill", (0.665, 0.39, 0.32), (0.665, 0.38, 0.28), "^Sette anni dopo, a diciannove anni, morirà sul rogo."),
 (4.0, I, "fill", (0.27, 0.28, 0.40), (0.27, 0.28, 0.35), "Al Salon del 1880 i critici lodarono il suo volto. Ma quei fantasmi no."),
 (4.0, Q, "fit", 1.04, 1.0, "Per loro non c'entravano con un quadro così realistico. Tu che ne pensi?"),
 (5.0, Q, "card", None, None, dict(titolo="Giovanna d'Arco", autore="Jules Bastien-Lepage · 1879",
                                   valore="Stima: 8–15 milioni €", luogo="Metropolitan Museum, New York")),
]
if __name__ == "__main__":
    E.main(S, "p11", "P11_giovanna.mp4")
