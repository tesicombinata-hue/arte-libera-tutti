"""Copia video e carosello da _render/<sigla> nella cartella del contenuto e scrive scheda e copy.

Uso da Python: consegna(cartella, sigla, video, scheda, instagram, tiktok, youtube_titolo, youtube_descr)
"""
import os, shutil, glob
RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def consegna(cartella, sigla, video, scheda, instagram, tiktok, yt_titolo, yt_descr):
    dst = os.path.join(RADICE, "contenuti", cartella)
    src = os.path.join(RADICE, "_render", sigla)
    os.makedirs(os.path.join(dst, "video"), exist_ok=True)
    os.makedirs(os.path.join(dst, "copy"), exist_ok=True)
    shutil.copy(os.path.join(src, video), os.path.join(dst, "video", video))
    slides = sorted(glob.glob(os.path.join(src, "tiktok-carosello", "*.png")))
    if slides:
        os.makedirs(os.path.join(dst, "tiktok-carosello"), exist_ok=True)
        for s in slides: shutil.copy(s, os.path.join(dst, "tiktok-carosello"))
    w = lambda n, t: open(os.path.join(dst, n), "w").write(t.strip() + "\n")
    w("README.md", scheda)
    w("copy/instagram.md", instagram)
    w("copy/tiktok.md", tiktok)
    w("copy/youtube-shorts.md", f"## Titolo (max 100 caratteri)\n{yt_titolo}\n\n## Descrizione\n{yt_descr.strip()}")
    assert len(yt_titolo) <= 100, "titolo YouTube troppo lungo"
    for f in glob.glob(os.path.join(dst, "**", "*.md"), recursive=True):
        assert "—" not in open(f).read(), f"trattino lungo in {f}"
    print("ok", dst, len(slides), "foto")
