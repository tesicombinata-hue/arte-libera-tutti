# Arte Libera Tutti · contenuti

Instagram **@arte_libera_tutti** · TikTok **@looklongenough** · YouTube Shorts

Qui c'è tutto quello che serve per pubblicare: video, caroselli e testi già divisi per piattaforma. Strategia, voce e backlog restano nel progetto Claude "World art explained".

## Settimana 14–20 dicembre 2026

| Giorno | Ora | ID | Contenuto | Instagram + Shorts | TikTok | Stato |
|---|---|---|---|---|---|---|
| **Lun 14** | 13:00 | P1 | [Perov, *Trojka*](contenuti/2026-12-14_P1_trojka/) | Video | Carosello | ✅ Pronto |
| | 20:30 | P3 | [Bosch, *La morte e l'avaro*](contenuti/2026-12-14_P3_bosch/) | Video | Video | ✅ Pronto |
| **Mar 15** | 13:00 | P10 | [Simberg, *L'angelo ferito*](contenuti/2026-12-15_P10_simberg/) | Video | Video | ✅ Pronto |
| | 20:30 | P4 | [Copley, *Watson e lo squalo*](contenuti/2026-12-15_P4_watson/) | Video | Carosello | ✅ Pronto |
| **Mer 16** | 13:00 | P9 | [Flavickij, *La principessa Tarakanova*](contenuti/2026-12-16_P9_tarakanova/) | Video | Carosello | ✅ Pronto |
| | 20:30 | P11 | [Bastien-Lepage, *Giovanna d'Arco*](contenuti/2026-12-16_P11_giovanna/) | Video | Video | ✅ Pronto |
| **Gio 17** | 13:00 | P12 | [Anna Atkins, le alghe in cianotipia](contenuti/2026-12-17_P12_atkins/) | Video | Video | ✅ Pronto |
| | 20:30 | P5 | [David, *Lavoisier e la moglie*](contenuti/2026-12-17_P5_lavoisier/) | Video | Carosello | ✅ Pronto |
| **Ven 18** | 13:00 | P6 | [Codex Gigas](contenuti/2026-12-18_P6_codex_gigas/) | Video | Carosello | ✅ Pronto |
| | 20:30 | P13 | [Goya, *Il cane*](contenuti/2026-12-18_P13_goya_cane/) | Video | Video | ✅ Pronto |
| **Sab 19** | 13:00 | P14 | [Haeckel, "Lo sguardo"](contenuti/2026-12-19_P14_haeckel_sguardo/) | Video | Video | ✅ Pronto |
| | 20:30 | P8 | [Pukirev, *Il matrimonio diseguale*](contenuti/2026-12-19_P8_pukirev/) | Video | Carosello | ✅ Pronto |
| **Dom 20** | 13:00 | P15 | [Böcklin, *L'isola dei morti*](contenuti/2026-12-20_P15_bocklin/) | Video | Carosello | ✅ Pronto |
| | 20:30 | P16 | [von Stuck, *Il peccato*](contenuti/2026-12-20_P16_stuck_peccato/) | Video | Video | ✅ Pronto |

Legenda: ✅ approvato e pronto · ⏳ bloccato · 🔲 da fare. Un contenuto compare qui con il link solo quando è approvato.

## Com'è fatta ogni cartella
```
contenuti/AAAA-MM-GG_ID_nome/
├── README.md              scheda: uscita, piattaforme, musica, fonti, checklist
├── video/                 il video 1080×1920 (Reels, Shorts e TikTok)
├── tiktok-carosello/      solo se su TikTok esce come carosello: foto 01, 02, ... in ordine
└── copy/
    ├── instagram.md       caption completa, con fonti e hashtag
    ├── tiktok.md          versione corta, prima riga pensata per la ricerca
    └── youtube-shorts.md  titolo (max 100 caratteri) + descrizione
```

## Come scaricare
- **Un file:** aprilo e clicca l'icona di download (in alto a destra, "Download raw file").
- **Un testo da incollare:** apri il file `.md` e usa l'icona "Copy raw file".
- **Tutto il repository:** pulsante verde **Code** → **Download ZIP**.

## Perché i testi cambiano per piattaforma
- **Instagram:** caption lunga con la storia completa; si legge mentre il reel riparte.
- **TikTok:** descrizione corta; la prima riga serve alla ricerca e a far scorrere il carosello.
- **YouTube Shorts:** conta il titolo (ricerca e suggeriti); descrizione breve con le fonti.

## Regole fisse
- Video esportati **senza audio**: la musica si aggiunge dall'app al momento di pubblicare.
- Immagini solo da fonti in pubblico dominio o CC0 (musei e Wikimedia Commons), mai generate o ritoccate con l'AI.
- Ogni fatto ha la sua fonte nella scheda; ciò che è incerto è dichiarato in caption.

## motore/
Il programma di montaggio (Python + ffmpeg) con gli script di ogni contenuto e le immagini sorgente, così ogni video si può rifare identico. `python3 motore/progetti/p1_trojka.py all` genera anteprime, foto del carosello e video in `_render/`.
