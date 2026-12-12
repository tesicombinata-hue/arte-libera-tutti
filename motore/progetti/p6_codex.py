import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine as E
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "immagini", "p6") + "/"
DV, CT, TX = D + "codex_diavolo.jpg", D + "codex_citta.jpg", D + "codex_testo.jpg"
S = [
 (3.8, DV, "fill", (0.40, 0.45, 0.26), (0.40, 0.45, 0.235), "Un monaco aveva una notte per non essere murato vivo."),
 (4.0, DV, "fit", 1.0, 1.04, "^Promise di scrivere il libro più grande del mondo. In una notte."),
 (3.6, TX, "fill", (0.56, 0.32, 0.26), (0.56, 0.31, 0.23), "A mezzanotte capì che non ce l'avrebbe fatta."),
 (4.0, DV, "fill", (0.40, 0.58, 0.48), (0.40, 0.57, 0.43), "^Allora chiamò il diavolo. E per ringraziarlo, lo disegnò."),
 (3.6, DV, "fill", (0.40, 0.75, 0.16), (0.40, 0.75, 0.145), "^Eccolo. Quasi mezzo metro, a pagina 290."),
 (4.2, CT, "fill", (0.50, 0.45, 0.62), (0.50, 0.44, 0.56), "Di fronte c'è la città del cielo. Paradiso e inferno, faccia a faccia."),
 (3.6, TX, "fill", (0.27, 0.45, 0.55), (0.27, 0.44, 0.50), "Bella leggenda. La verità fa più impressione."),
 (4.0, TX, "fill", (0.56, 0.62, 0.20), (0.56, 0.62, 0.18), "Dalla prima all'ultima pagina, la scrittura è la stessa. Una sola mano."),
 (4.0, TX, "fill", (0.24, 0.30, 0.16), (0.24, 0.30, 0.145), "Un uomo solo. Ogni riga tracciata, ogni lettera, ogni colore."),
 (3.8, CT, "fill", (0.50, 0.20, 0.24), (0.50, 0.20, 0.21), "Gli studiosi calcolano almeno vent'anni. Forse trenta."),
 (3.6, TX, "fill", (0.79, 0.605, 0.10), (0.79, 0.605, 0.09), "Non sappiamo nemmeno come si chiamasse."),
 (4.4, DV, "fill", (0.40, 0.50, 0.75), (0.40, 0.50, 0.68), "La leggenda dice una notte. Lui ci ha messo una vita."),
 (5.0, DV, "card", None, None, dict(titolo="Codex Gigas", autore="Boemia · inizio XIII secolo",
                                    valore="Stima: oltre 50 milioni €", luogo="Biblioteca nazionale di Svezia, Stoccolma")),
]
if __name__ == "__main__":
    E.main(S, "p6", "P6_codex_gigas.mp4", carosello=True)
