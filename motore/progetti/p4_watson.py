import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p4") + "/"
S = [
 (3.8, D+"watson.jpg", "fill", (0.50, 0.48, 1.0), (0.48, 0.46, 0.90), "Questo ragazzo ha 14 anni. E lo squalo sta tornando per la seconda volta."),
 (4.0, D+"intero.jpg", "fit", 1.0, 1.04, "L'Avana, 1749. Brook Watson sta nuotando nel porto."),
 (4.0, D+"squalo.jpg", "fill", (0.50, 0.50, 1.0), (0.50, 0.52, 0.90), "Il primo morso gli porta via la carne della gamba. Il secondo, il piede."),
 (3.8, D+"mani.jpg", "fill", (0.50, 0.50, 1.0), (0.52, 0.52, 0.90), "I marinai si sporgono per afferrarlo. Ma lo squalo è già lì."),
 (3.4, D+"arpione.jpg", "fill", (0.50, 0.45, 1.0), (0.50, 0.42, 0.90), "Uno prova a colpirlo con un arpione."),
 (3.8, D+"corda.jpg", "fill", (0.50, 0.42, 1.0), (0.50, 0.38, 0.90), "Un altro gli ha già lanciato la corda. È l'unico calmo."),
 (3.8, D+"mano.jpg", "fill", (0.45, 0.40, 1.0), (0.42, 0.38, 0.90), "Watson si salvò. Ma perse la gamba sotto il ginocchio."),
 (4.0, D+"porto.jpg", "fill", (0.50, 0.50, 1.0), (0.50, 0.48, 0.90), "Poi diventò mercante, deputato e sindaco di Londra."),
 (4.0, D+"vecchio.jpg", "fill", (0.50, 0.45, 1.0), (0.50, 0.42, 0.90), "Ventinove anni dopo chiese a un pittore di dipingere quel giorno."),
 (3.8, D+"occhio.jpg", "fill", (0.50, 0.45, 1.0), (0.50, 0.45, 0.90), "Nel suo stemma da baronetto volle la gamba e lo squalo."),
 (4.6, D+"watson2.jpg", "fill", (0.50, 0.50, 1.0), (0.52, 0.48, 0.90), "^Nel testamento lasciò il quadro a una scuola per ragazzi poveri. «Una lezione utilissima per i giovani.»"),
 (5.0, D+"intero.jpg", "card", None, None, dict(titolo="Watson e lo squalo", autore="John Singleton Copley · 1778",
                                    valore="Stima: 20–40 milioni €", luogo="National Gallery of Art, Washington (ora non esposto)")),
]
if __name__ == "__main__":
    E.main(S, "p4", "P4_watson.mp4", carosello=True)
