"""Strumenti per scaricare immagini e preparare le inquadrature.

python3 strumenti.py griglia IMMAGINE [USCITA]      anteprima con griglia di coordinate relative
python3 strumenti.py iiif URL_BASE CARTELLA nome:cx,cy,h ...
    scarica ritagli 9:16 ad alta risoluzione da un server IIIF (es. NGA: https://api.nga.gov/iiif/<id>)
    cx, cy = centro relativo all'immagine intera; h = altezza del ritaglio / altezza immagine
"""
import sys, json, subprocess, os
import cv2

def griglia(path, out=None, maxw=1100, maxh=1400):
    im = cv2.imread(path); h, w = im.shape[:2]
    s = min(maxw / w, maxh / h)
    im = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    H, W = im.shape[:2]
    for i in range(1, 20):
        x = int(W * i / 20); y = int(H * i / 20)
        c = (0, 255, 255) if i % 2 == 0 else (0, 160, 160)
        cv2.line(im, (x, 0), (x, H), c, 1); cv2.line(im, (0, y), (W, y), c, 1)
        if i % 2 == 0:
            cv2.putText(im, f"{i/20:.1f}", (x + 2, 12), 0, 0.38, (0, 255, 255), 1)
            cv2.putText(im, f"{i/20:.1f}", (2, y - 2), 0, 0.38, (0, 255, 255), 1)
    out = out or os.path.splitext(path)[0] + "_griglia.jpg"
    cv2.imwrite(out, im); return out

def iiif(base, folder, specs, height=2400):
    info = json.loads(subprocess.run(["curl", "-s", base + "/info.json"], capture_output=True, text=True).stdout)
    W, H = info["width"], info["height"]
    os.makedirs(folder, exist_ok=True)
    for sp in specs:
        name, v = sp.split(":"); cx, cy, h = map(float, v.split(","))
        ph = h * H; pw = ph * 9 / 16
        x = int(min(max(0, cx * W - pw / 2), W - pw)); y = int(min(max(0, cy * H - ph / 2), H - ph))
        url = f"{base}/{x},{y},{int(pw)},{int(ph)}/,{height}/0/default.jpg"
        r = subprocess.run(["curl", "-s", "-o", f"{folder}/{name}.jpg", "-w", "%{http_code}", url], capture_output=True, text=True)
        print(name, r.stdout)

if __name__ == "__main__":
    if sys.argv[1] == "griglia": a = sys.argv[2:]; print(griglia(a[0], a[1] if len(a) > 1 else None, *map(int, a[2:])))
    elif sys.argv[1] == "iiif": iiif(sys.argv[2], sys.argv[3], sys.argv[4:])
