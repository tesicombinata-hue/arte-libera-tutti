import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p12") + "/"
T = lambda n: D + f"t{n}.jpg"   # tavole del Met, DP-17302-NNN
S = [
 (4.0, T("004"), "fit", 1.0, 1.05, "Il primo libro illustrato con fotografie lo fece una donna. Senza macchina fotografica."),
 (4.0, T("011"), "fill", (0.50, 0.48, 0.85), (0.50, 0.46, 0.76), "Inghilterra, 1843. Anna Atkins è una botanica. Studia le alghe."),
 (3.8, T("018"), "fill", (0.50, 0.45, 0.80), (0.50, 0.43, 0.72), "Disegnarle a mano è quasi impossibile. Sono troppo sottili."),
 (4.0, T("013"), "fill", (0.55, 0.45, 0.85), (0.55, 0.43, 0.76), "Un amico di famiglia, John Herschel, ha appena inventato un procedimento nuovo."),
 (3.6, T("014"), "fill", (0.52, 0.52, 0.80), (0.52, 0.50, 0.72), "Si stende sulla carta un liquido con sali di ferro."),
 (3.6, T("019"), "fill", (0.50, 0.45, 0.80), (0.50, 0.43, 0.72), "Sopra si appoggia l'alga, e si lascia tutto al sole."),
 (4.2, T("024"), "fill", (0.48, 0.48, 0.85), (0.48, 0.46, 0.76), "Poi si lava il foglio. Dove c'era l'alga resta bianco. Il resto diventa blu."),
 (3.8, T("034"), "fill", (0.50, 0.42, 0.62), (0.52, 0.40, 0.55), "Anche il testo lo scrive a mano e lo stampa allo stesso modo."),
 (4.0, T("035"), "fill", (0.48, 0.45, 0.70), (0.48, 0.43, 0.62), "In dieci anni, più di quattrocento immagini. Ogni copia è fatta foglio per foglio."),
 (4.0, T("028"), "fill", (0.50, 0.45, 0.62), (0.50, 0.43, 0.55), "Il famoso libro fotografico di Talbot uscirà otto mesi dopo."),
 (4.0, T("031"), "fill", (0.50, 0.45, 0.80), (0.50, 0.43, 0.72), "Del libro di Anna restano una ventina di copie in tutto il mondo."),
 (5.0, T("018"), "card", None, None, dict(titolo="Photographs of British Algae", autore="Anna Atkins · 1843–1853",
                                   valore="Una copia: 229.250 £ (Christie's, 2004)", luogo="Metropolitan Museum, New York (non esposto)")),
]
if __name__ == "__main__":
    E.main(S, "p12", "P12_atkins.mp4")
