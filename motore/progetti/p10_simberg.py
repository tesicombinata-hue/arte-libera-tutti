import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
I = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p10", "intero.jpg")
S = [
 (4.0, I, "fill", (0.50, 0.38, 0.48), (0.50, 0.37, 0.43), "Due ragazzi portano un angelo ferito. Nessuno sa cosa gli sia successo."),
 (4.0, I, "fit", 1.0, 1.04, "^Helsinki, 1903. Un sentiero lungo la baia, in un parco della città."),
 (3.6, I, "fill", (0.635, 0.31, 0.16), (0.635, 0.31, 0.145), "Ha un'ala macchiata di sangue. Non può volare."),
 (3.6, I, "fill", (0.465, 0.30, 0.18), (0.465, 0.30, 0.16), "Ha gli occhi bendati. Non vede dove la stanno portando."),
 (3.8, I, "fill", (0.39, 0.57, 0.20), (0.39, 0.57, 0.18), "In mano stringe dei bucaneve, i primi fiori dopo l'inverno."),
 (3.6, I, "fill", (0.19, 0.22, 0.26), (0.19, 0.21, 0.23), "Il ragazzo davanti guarda a terra e va avanti."),
 (3.8, I, "fill", (0.81, 0.15, 0.24), (0.81, 0.145, 0.22), "^Quello dietro si gira. E guarda verso di noi."),
 (4.2, I, "fill", (0.665, 0.24, 0.36), (0.665, 0.23, 0.32), "Il sentiero portava alla scuola per ragazze cieche e a una casa per disabili."),
 (3.8, I, "fill", (0.77, 0.55, 0.24), (0.77, 0.55, 0.21), "L'anno prima Simberg era stato a letto per mesi, gravemente malato."),
 (3.4, I, "fill", (0.43, 0.78, 0.22), (0.43, 0.78, 0.20), "^Guarito, dipinse questo quadro."),
 (4.2, I, "fill", (0.48, 0.45, 0.70), (0.48, 0.44, 0.63), "Non volle mai spiegarlo. Lasciò che ognuno ci vedesse quello che voleva."),
 (4.0, I, "fit", 1.04, 1.0, "^Nel 2006 i finlandesi lo hanno votato il loro quadro nazionale."),
 (5.0, I, "card", None, None, dict(titolo="L'angelo ferito", autore="Hugo Simberg · 1903",
                                   valore="Stima: 5–10 milioni €", luogo="Ateneum, Helsinki")),
]
if __name__ == "__main__":
    E.main(S, "p10", "P10_simberg.mp4")
