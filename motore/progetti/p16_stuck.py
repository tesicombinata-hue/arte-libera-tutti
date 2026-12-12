import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
I = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p16", "intero.jpg")
S = [
 (3.8, I, "fill", (0.37, 0.22, 0.28), (0.37, 0.21, 0.25), "Il pittore mise questo quadro su un altare. Nel suo studio."),
 (4.0, I, "fit", 1.0, 1.04, "^Monaco, 1893. È il quadro di cui parlano tutti."),
 (3.6, I, "fill", (0.32, 0.27, 0.40), (0.32, 0.26, 0.36), "Il volto è quasi tutto nell'ombra. Restano gli occhi."),
 (3.6, I, "fill", (0.22, 0.36, 0.20), (0.22, 0.36, 0.18), "Poi te ne accorgi: sulla sua spalla c'è un serpente."),
 (4.0, I, "fill", (0.72, 0.36, 0.34), (0.72, 0.35, 0.31), "Le si avvolge intorno al corpo. Lei è Eva. Il titolo è «Il peccato»."),
 (3.8, I, "fill", (0.86, 0.10, 0.20), (0.86, 0.10, 0.18), "Franz Stuck ha trent'anni. Con questo quadro diventa famoso."),
 (3.6, I, "fill", (0.50, 0.30, 0.60), (0.50, 0.29, 0.54), "Il museo di Monaco lo compra subito."),
 (3.4, I, "fill", (0.215, 0.355, 0.13), (0.215, 0.355, 0.12), "Il serpente ti guarda. Dritto negli occhi."),
 (3.6, I, "fill", (0.37, 0.20, 0.20), (0.37, 0.20, 0.18), "Ne dipingerà almeno dodici versioni."),
 (4.4, I, "fit", 1.04, 1.0, "^Una la mette al centro dell'altare che si è progettato da solo, nella sua villa."),
 (5.0, I, "card", None, None, dict(titolo="Il peccato", autore="Franz von Stuck · 1893",
                                   valore="Stima: 3–5 milioni €", luogo="Neue Pinakothek, Monaco (museo chiuso per lavori)")),
]
if __name__ == "__main__":
    E.main(S, "p16", "P16_stuck_peccato.mp4")
