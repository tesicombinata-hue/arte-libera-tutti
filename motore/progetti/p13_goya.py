import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
I = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p13", "intero.jpg")
S = [
 (3.8, I, "fill", (0.40, 0.81, 0.16), (0.40, 0.81, 0.14), "^Goya lo dipinse sul muro di casa sua. Non gli diede mai un titolo."),
 (4.0, I, "fit", 1.0, 1.04, "^Madrid, intorno al 1820. Goya ha più di settant'anni ed è sordo."),
 (3.6, I, "fill", (0.42, 0.78, 0.30), (0.42, 0.79, 0.27), "^Un cane. Solo la testa, che spunta da dietro qualcosa."),
 (3.6, I, "fill", (0.50, 0.40, 0.55), (0.50, 0.42, 0.50), "Sopra di lui, quasi tutto il quadro è vuoto."),
 (3.8, I, "fill", (0.62, 0.84, 0.30), (0.60, 0.84, 0.27), "^Sta affondando? Si sta nascondendo? Nessuno lo sa."),
 (3.6, I, "fill", (0.45, 0.70, 0.62), (0.45, 0.71, 0.56), "^Guarda in alto. Verso qualcosa che noi non vediamo."),
 (4.0, I, "fill", (0.30, 0.25, 0.45), (0.30, 0.24, 0.41), "È una delle quattordici Pitture nere, dipinte sui muri della sua casa."),
 (3.8, I, "fill", (0.78, 0.15, 0.30), (0.78, 0.15, 0.27), "Nessuno gliele aveva chieste. Non erano fatte per essere viste."),
 (3.6, I, "fill", (0.50, 0.62, 0.40), (0.50, 0.62, 0.36), "Nel 1823 Goya lasciò la Spagna. La casa passò al nipote."),
 (4.2, I, "fill", (0.50, 0.50, 0.95), (0.50, 0.52, 0.85), "Cinquant'anni dopo, i dipinti furono staccati dai muri e trasportati su tela."),
 (4.0, I, "fit", 1.04, 1.0, "^Oggi sono al Prado. E il cane è ancora lì, che guarda in alto."),
 (5.0, I, "card", None, None, dict(titolo="Il cane", autore="Francisco Goya · 1819–1823 circa",
                                   valore="Stima: 30–60 milioni €", luogo="Museo del Prado, Madrid")),
]
if __name__ == "__main__":
    E.main(S, "p13", "P13_goya_cane.mp4")
