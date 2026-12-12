import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
I = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p9", "intero.jpg")
S = [
 (3.8, I, "fill", (0.29, 0.20, 0.24), (0.29, 0.19, 0.21), "Questa donna non morì così. Ma tutti la ricordano così."),
 (4.0, I, "fit", 1.0, 1.04, "^San Pietroburgo, 1777. Il fiume entra nella cella di una prigioniera."),
 (3.8, I, "fill", (0.72, 0.84, 0.32), (0.72, 0.84, 0.29), "L'acqua sale. Lei si è rifugiata sul letto."),
 (3.6, I, "fill", (0.565, 0.645, 0.20), (0.565, 0.645, 0.18), "Anche i topi cercano di salvarsi."),
 (3.8, I, "fill", (0.91, 0.28, 0.42), (0.91, 0.27, 0.38), "L'unica luce viene dalla finestra. Ed è troppo in alto."),
 (4.0, I, "fill", (0.27, 0.30, 0.42), (0.27, 0.29, 0.38), "Diceva di essere la figlia segreta dell'imperatrice Elisabetta."),
 (4.0, I, "fill", (0.40, 0.62, 0.42), (0.40, 0.60, 0.38), "Caterina la Grande la fece catturare in Italia, a Livorno, con un inganno."),
 (3.4, I, "fill", (0.86, 0.62, 0.30), (0.86, 0.62, 0.27), "Ma attenzione: l'alluvione è del 1777."),
 (3.6, I, "fill", (0.50, 0.90, 0.22), (0.50, 0.90, 0.20), "Lei era morta due anni prima. Di tubercolosi."),
 (4.2, I, "fill", (0.50, 0.55, 0.85), (0.50, 0.55, 0.78), "La leggenda però era più bella. E questo quadro l'ha resa vera per tutti."),
 (4.2, I, "fill", (0.28, 0.215, 0.21), (0.28, 0.215, 0.19), "Il pittore, Flavickij, morì due anni dopo. Di tubercolosi. Aveva 35 anni."),
 (5.0, I, "card", None, None, dict(titolo="La principessa Tarakanova", autore="Konstantin Flavickij · 1864",
                                   valore="Stima: 2–4 milioni €", luogo="Galleria Tret'jakov, Mosca")),
]
if __name__ == "__main__":
    E.main(S, "p9", "P9_tarakanova.mp4", carosello=True)
