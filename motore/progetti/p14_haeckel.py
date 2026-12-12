import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p14") + "/"
T = lambda n: D + f"haeckel_{n}.jpg"   # tavole di Kunstformen der Natur
# Formato "Lo sguardo": una frase all'inizio, immagini senza testo, una frase di chiusura, nessuna scheda.
S = [
 (3.6, T("49"), "fill", (0.55, 0.30, 0.48), (0.55, 0.29, 0.43), "Nessuno di questi è inventato. Esistono tutti."),
 (2.4, T("16"), "fill", (0.50, 0.42, 0.50), (0.50, 0.41, 0.45), ""),
 (2.4, T("96"), "fill", (0.42, 0.50, 0.55), (0.42, 0.49, 0.50), ""),
 (2.4, T("67"), "fill", (0.50, 0.21, 0.22), (0.50, 0.21, 0.20), ""),
 (2.4, T("39"), "fill", (0.50, 0.50, 0.50), (0.50, 0.49, 0.45), ""),
 (2.4, T("49"), "fill", (0.30, 0.78, 0.38), (0.30, 0.77, 0.34), ""),
 (4.4, T("08"), "fill", (0.56, 0.30, 0.62), (0.56, 0.29, 0.56), "A una di queste meduse diede il nome di sua moglie."),
]
if __name__ == "__main__":
    E.main(S, "p14", "P14_haeckel_sguardo.mp4")
