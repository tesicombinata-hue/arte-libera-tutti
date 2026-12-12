import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
I = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p5", "intero.jpg")
S = [
 (3.8, I, "fill", (0.595, 0.43, 0.20), (0.595, 0.425, 0.18), "Sei anni dopo questo ritratto, quest'uomo fu ghigliottinato."),
 (4.0, I, "fit", 1.0, 1.04, "^Parigi, 1788. Antoine Lavoisier e sua moglie, Marie-Anne."),
 (4.0, I, "fill", (0.83, 0.50, 0.30), (0.83, 0.49, 0.27), "Lui è il padre della chimica moderna. Questi sono i suoi strumenti."),
 (4.0, I, "fill", (0.495, 0.36, 0.20), (0.495, 0.355, 0.18), "Lei lavora con lui in laboratorio: traduce, prende appunti, disegna gli esperimenti."),
 (3.8, I, "fill", (0.54, 0.60, 0.22), (0.54, 0.60, 0.20), "Il disegno lo aveva studiato con il pittore di questo quadro: David."),
 (4.0, I, "fill", (0.77, 0.60, 0.20), (0.77, 0.60, 0.18), "Ma Lavoisier ha anche un altro lavoro. Riscuote le tasse."),
 (4.0, I, "fill", (0.55, 0.45, 0.34), (0.55, 0.45, 0.31), "Nel 1789 il quadro viene ritirato dal Salon. Si teme che provochi disordini."),
 (3.6, I, "fill", (0.82, 0.84, 0.22), (0.82, 0.84, 0.20), "^Nel novembre del 1793 Lavoisier viene arrestato."),
 (4.2, I, "fill", (0.565, 0.49, 0.22), (0.565, 0.48, 0.20), "L'8 maggio 1794 viene ghigliottinato. Con lui muore anche il padre di Marie-Anne."),
 (3.8, I, "fill", (0.30, 0.62, 0.55), (0.32, 0.60, 0.50), "Il pittore, David, intanto era diventato deputato della Rivoluzione."),
 (4.4, I, "fill", (0.45, 0.42, 0.42), (0.45, 0.40, 0.36), "Marie-Anne tenne il quadro con sé fino alla sua morte, nel 1836."),
 (5.0, I, "card", None, None, dict(titolo="Antoine e Marie-Anne Lavoisier", autore="Jacques-Louis David · 1788",
                                    valore="Stima: 50–100 milioni €", luogo="Metropolitan Museum, New York")),
]
if __name__ == "__main__":
    E.main(S, "p5", "P5_lavoisier.mp4", carosello=True)
