import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
I = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p8", "intero.jpg")
S = [
 (3.8, I, "fill", (0.68, 0.43, 0.17), (0.68, 0.43, 0.15), "Lei è giovanissima. Lui potrebbe essere suo nonno."),
 (3.8, I, "fit", 1.0, 1.04, "^Mosca, 1862. Un matrimonio in chiesa."),
 (3.6, I, "fill", (0.47, 0.33, 0.18), (0.47, 0.33, 0.16), "Lo sposo è anziano, ricco, pieno di decorazioni."),
 (3.8, I, "fill", (0.42, 0.60, 0.18), (0.42, 0.60, 0.16), "Lei porge la mano per l'anello. Ma tiene gli occhi bassi."),
 (3.4, I, "fill", (0.20, 0.47, 0.30), (0.20, 0.47, 0.27), "Il prete sta per infilarglielo."),
 (3.6, I, "fill", (0.18, 0.34, 0.20), (0.18, 0.34, 0.18), "Intorno, tutti guardano lei."),
 (4.0, I, "fill", (0.90, 0.45, 0.46), (0.90, 0.44, 0.42), "In fondo a destra, un uomo con le braccia incrociate fissa lo sposo."),
 (4.2, I, "fill", (0.93, 0.32, 0.16), (0.93, 0.32, 0.145), "Ha il volto del pittore. Si disse che la sposa fosse il suo amore perduto."),
 (3.8, I, "fill", (0.47, 0.46, 0.46), (0.47, 0.45, 0.42), "Il quadro fece scalpore. Tret'jakov lo comprò subito."),
 (3.6, I, "fill", (0.67, 0.45, 0.28), (0.67, 0.45, 0.25), "^La modella si chiamava Praskov'ja Varencova."),
 (4.4, I, "fill", (0.62, 0.80, 0.35), (0.62, 0.79, 0.31), "Nel 1907 un pittore la ritrasse da anziana. Viveva in un ospizio per poveri."),
 (5.0, I, "card", None, None, dict(titolo="Il matrimonio diseguale", autore="Vasilij Pukirev · 1862",
                                   valore="Stima: 3–6 milioni €", luogo="Galleria Tret'jakov, Mosca")),
]
if __name__ == "__main__":
    E.main(S, "p8", "P8_pukirev.mp4", carosello=True)
