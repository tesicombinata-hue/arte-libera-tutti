import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p15") + "/"
I, Q = D + "intero.jpg", D + "quadro.jpg"
S = [
 (3.8, I, "fill", (0.435, 0.80, 0.24), (0.435, 0.80, 0.215), "^Una vedova chiese a un pittore un quadro «per sognare»."),
 (4.0, Q, "fit", 1.0, 1.04, "^Firenze, aprile 1880. Marie Berna entra nello studio di Arnold Böcklin."),
 (4.0, I, "fill", (0.50, 0.40, 0.62), (0.50, 0.38, 0.56), "Sul cavalletto c'è un quadro a metà: un'isola di rocce e cipressi."),
 (4.2, I, "fill", (0.44, 0.70, 0.48), (0.44, 0.70, 0.44), "^Lei ne vuole uno per sé. Con una barca, una figura velata di bianco e una bara."),
 (3.6, I, "fill", (0.25, 0.55, 0.50), (0.25, 0.54, 0.45), "Suo marito era morto qualche anno prima."),
 (4.0, I, "fill", (0.75, 0.56, 0.42), (0.75, 0.55, 0.38), "Nella roccia sono scavate delle tombe."),
 (4.4, I, "fill", (0.50, 0.50, 0.95), (0.50, 0.49, 0.86), "Böcklin le scrisse: «Potrai sognare di entrare nel mondo delle ombre.»"),
 (3.6, I, "fill", (0.64, 0.72, 0.36), (0.64, 0.71, 0.33), "In sei anni ne dipinse cinque versioni."),
 (4.0, I, "fill", (0.15, 0.60, 0.48), (0.15, 0.59, 0.43), "Il titolo, «L'isola dei morti», non lo scelse lui. Lo scelse il suo mercante."),
 (3.8, I, "fill", (0.80, 0.62, 0.50), (0.80, 0.62, 0.46), "Nel 1933 una delle versioni la comprò Adolf Hitler."),
 (4.4, Q, "fit", 1.04, 1.0, "^Böcklin aveva perso otto dei suoi quattordici figli."),
 (5.0, Q, "card", None, None, dict(titolo="L'isola dei morti", autore="Arnold Böcklin · 1880",
                                   valore="Stima: 10–20 milioni €", luogo="Metropolitan Museum, New York")),
]
if __name__ == "__main__":
    E.main(S, "p15", "P15_bocklin.mp4", carosello=True)
