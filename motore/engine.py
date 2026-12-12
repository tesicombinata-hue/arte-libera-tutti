"""Motore di montaggio locale di Arte Libera Tutti (ricostruito il 12/12/2026).

Scena = (durata_s, immagine, modo, partenza, arrivo, testo)
  modo "fill": ritaglio 9:16 con zoom lento. partenza/arrivo = (cx, cy, h) relativi
               all'immagine intera: centro x, centro y, altezza del ritaglio / altezza immagine.
  modo "fit":  opera intera su sfondo sfocato della stessa immagine. partenza/arrivo = zoom (1.0 = larga quanto lo schermo).
  modo "card": scheda finale. testo = dict(titolo, autore, valore, luogo); valore o luogo possono mancare.
Testo: se inizia con "^" va in alto, altrimenti in basso (centro a y=1260). "\n" forza un a capo.
"""
import os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
XFADE = 8
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
TEXT_SIZE, TEXT_MAXW, TEXT_Y = 58, 840, 1260

_cache = {}
def load(path):
    if path not in _cache:
        im = cv2.imread(path, cv2.IMREAD_COLOR)
        if im is None: raise FileNotFoundError(path)
        _cache[path] = im
    return _cache[path]

# ---------- testo ----------
def wrap(text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if font.getlength(t) <= maxw or not cur: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    return lines

_emoji_cache = {}
def emoji_img(ch, size):
    key = (ch, size)
    if key not in _emoji_cache:
        f = ImageFont.truetype(EMOJI, 109)
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox())
        r = size / im.height
        _emoji_cache[key] = im.resize((max(1, int(im.width * r)), size), Image.LANCZOS)
    return _emoji_cache[key]

def draw_line(layer, y, text, font, color=(255, 255, 255, 255)):
    """Riga centrata; le emoji 💰 📍 a inizio riga si disegnano come immagini."""
    d = ImageDraw.Draw(layer)
    em = None
    if text[:1] in ("💰", "📍"):
        em, text = text[0], text[1:].strip()
    asc, desc = font.getmetrics()
    esz = int(asc * 0.95)
    tw = font.getlength(text) + ((esz + 16) if em else 0)
    x = (W - tw) / 2
    if em:
        layer.alpha_composite(emoji_img(em, esz), (int(x), int(y + asc - esz)))
        x += esz + 16
    d.text((x, y), text, font=font, fill=color)

def shadowed(layer):
    a = layer.split()[3]
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.85)))
    sh2 = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh2.putalpha(a.filter(ImageFilter.GaussianBlur(2)).point(lambda v: int(v * 0.6)))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(sh); out.alpha_composite(sh2); out.alpha_composite(layer)
    return out

def text_overlay(text):
    """Restituisce (BGR premoltiplicato float32? no: bgr uint8, alpha uint8) del testo + sfumatura."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    grad = np.zeros((H, W), np.float32)
    if text:
        top = text.startswith("^")
        t = text[1:] if top else text
        f = ImageFont.truetype(FONT, TEXT_SIZE)
        lines = wrap(t, f, TEXT_MAXW)
        lh = int(TEXT_SIZE * 1.25)
        block = lh * len(lines)
        y0 = (300 if top else TEXT_Y - block // 2)
        for i, ln in enumerate(lines):
            draw_line(lay, y0 + i * lh, ln, f)
        lay = shadowed(lay)
        ys = np.arange(H, dtype=np.float32)
        if top: grad = np.clip((700 - ys) / 700, 0, 1) ** 1.4 * 0.55
        else:   grad = np.clip((ys - 900) / 1020, 0, 1) ** 1.2 * 0.6
        grad = np.repeat(grad[:, None], W, 1)
    a = np.asarray(lay)
    rgb = a[..., :3][..., ::-1].astype(np.float32)
    al = a[..., 3].astype(np.float32) / 255
    # combina sfumatura (nero) e testo in un'unica sovrapposizione
    out_a = al + grad * (1 - al)
    col = np.where(out_a[..., None] > 0, rgb * (al / np.maximum(out_a, 1e-6))[..., None], 0)
    return col.astype(np.uint8), (out_a * 255).astype(np.uint8)

def apply_overlay(frame, ov):
    col, a = ov
    if a.max() == 0: return frame
    a3 = cv2.merge([a, a, a])
    inv = cv2.bitwise_not(a3)
    return cv2.add(cv2.multiply(col, a3, scale=1 / 255), cv2.multiply(frame, inv, scale=1 / 255))

# ---------- fondi ----------
def blurred_bg(img, dark=0.55):
    h, w = img.shape[:2]
    s = max(W / w, H / h)
    small = cv2.resize(img, (int(w * s / 4) + 1, int(h * s / 4) + 1), interpolation=cv2.INTER_AREA)
    sh, sw = small.shape[:2]
    x0, y0 = (sw - W // 4) // 2, (sh - H // 4) // 2
    small = small[y0:y0 + H // 4, x0:x0 + W // 4]
    small = cv2.GaussianBlur(small, (0, 0), 12)
    bg = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)
    return cv2.convertScaleAbs(bg, alpha=dark)

def feather_mask(w, h, r=40):
    m = np.zeros((h, w), np.uint8)
    cv2.rectangle(m, (r, r), (w - r, h - r), 255, -1)
    m = cv2.GaussianBlur(m, (0, 0), r / 2)
    return m

def paste(bg, fg, x, y, mask):
    out = bg.copy()
    h, w = fg.shape[:2]
    X0, Y0 = max(0, x), max(0, y)
    X1, Y1 = min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0: return out
    f = fg[Y0 - y:Y1 - y, X0 - x:X1 - x]
    m = mask[Y0 - y:Y1 - y, X0 - x:X1 - x]
    m3 = cv2.merge([m, m, m])
    roi = out[Y0:Y1, X0:X1]
    out[Y0:Y1, X0:X1] = cv2.add(cv2.multiply(f, m3, scale=1 / 255), cv2.multiply(roi, cv2.bitwise_not(m3), scale=1 / 255))
    return out

# ---------- scene ----------
class Scene:
    def __init__(self, dur, img, mode, a, b, text):
        self.dur, self.img, self.mode, self.a, self.b, self.text = dur, img, mode, a, b, text
        self.n = int(round(dur * FPS))
        self.src = load(img)
        if mode in ("fit", "card"):
            self.bg = blurred_bg(self.src, 0.5 if mode == "fit" else 0.35)
        if mode == "card":
            self.card = self._card()
        else:
            self.ov = text_overlay(text)

    def _fill(self, t):
        h0, w0 = self.src.shape[:2]
        cx = self.a[0] + (self.b[0] - self.a[0]) * t
        cy = self.a[1] + (self.b[1] - self.a[1]) * t
        hh = self.a[2] + (self.b[2] - self.a[2]) * t
        ch = hh * h0
        s = H / ch
        cw = W / s
        x0 = min(max(cx * w0 - cw / 2, 0), w0 - cw)
        y0 = min(max(cy * h0 - ch / 2, 0), h0 - ch)
        M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
        return cv2.warpAffine(self.src, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

    def _fit(self, t):
        z = self.a + (self.b - self.a) * t
        h0, w0 = self.src.shape[:2]
        s = W / w0 * z
        maxh = 1250 if h0 > w0 * 1.2 else H * 0.9   # opere verticali: lasciano spazio al testo
        if h0 * s > maxh: s = maxh / h0 * z
        fw, fh = int(w0 * s), int(h0 * s)
        fg = cv2.resize(self.src, (fw, fh), interpolation=cv2.INTER_AREA)
        if not hasattr(self, "_mask") or self._mask.shape != (fh, fw):
            self._mask = feather_mask(fw, fh, 30)
        cy = 740 if not (self.text or "").startswith("^") else 1050
        return paste(self.bg, fg, (W - fw) // 2, cy - fh // 2, self._mask)

    def _card(self):
        d = self.text
        h0, w0 = self.src.shape[:2]
        s = min(1080 / w0, 920 / h0)
        fw, fh = int(w0 * s), int(h0 * s)
        fg = cv2.resize(self.src, (fw, fh), interpolation=cv2.INTER_AREA)
        img_y = 960 - fh // 2
        frame = paste(self.bg, fg, (W - fw) // 2, img_y, feather_mask(fw, fh, 14))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ft, fa, fi = ImageFont.truetype(FONT, 72), ImageFont.truetype(FONT_SEMI, 46), ImageFont.truetype(FONT_SEMI, 48)
        tl = wrap(d["titolo"], ft, 960)
        y = img_y - 50 - 62 - len(tl) * 88
        for ln in tl:
            draw_line(lay, y, ln, ft); y += 88
        draw_line(lay, y + 8, d["autore"], fa, (235, 235, 235, 255))
        y = img_y + fh + 50
        for k, e in (("valore", "💰"), ("luogo", "📍")):
            if d.get(k):
                for ln in wrap(d[k], fi, 900):
                    draw_line(lay, y, (e + " " + ln) if ln == wrap(d[k], fi, 900)[0] else ln, fi); y += 64
                y += 14
        a = np.asarray(shadowed(lay))
        al = a[..., 3]
        col = a[..., :3][..., ::-1].copy()
        return apply_overlay(frame, (col, al))

    def frame(self, i):
        t = i / max(1, self.n - 1)
        if self.mode == "card": return self.card
        f = self._fill(t) if self.mode == "fill" else self._fit(t)
        return apply_overlay(f, self.ov)

def build(scenes_spec):
    return [Scene(*s) for s in scenes_spec]

def contact(scenes, path, cols=6):
    th = []
    for k, s in enumerate(scenes):
        for i in (0, s.n - 1):
            f = cv2.resize(s.frame(i), (216, 384), interpolation=cv2.INTER_AREA)
            cv2.putText(f, f"{k+1}{'a' if i == 0 else 'b'}", (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
            th.append(f)
    while len(th) % cols: th.append(np.zeros_like(th[0]))
    rows = [np.hstack(th[r:r + cols]) for r in range(0, len(th), cols)]
    cv2.imwrite(path, np.vstack(rows))

def slides(scenes, outdir):
    """Un PNG per scena all'inquadratura di arrivo, per i caroselli TikTok."""
    os.makedirs(outdir, exist_ok=True)
    for k, s in enumerate(scenes):
        cv2.imwrite(os.path.join(outdir, f"{k+1:02d}.png"), s.frame(s.n - 1))

def render(scenes, path):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "8M", "-bufsize", "16M",
                          "-pix_fmt", "yuv420p", "-movflags", "+faststart", path], stdin=subprocess.PIPE)
    prev_tail = None
    for k, s in enumerate(scenes):
        last = k == len(scenes) - 1
        body = s.n - (0 if last else XFADE)
        for i in range(body):
            f = s.frame(i)
            if prev_tail is not None and i < XFADE:
                a = (i + 1) / (XFADE + 1)
                f = cv2.addWeighted(prev_tail[i], 1 - a, f, a, 0)
            p.stdin.write(f.tobytes())
        prev_tail = None if last else [s.frame(i) for i in range(s.n - XFADE, s.n)]
        # i fotogrammi di coda si fondono con l'inizio della scena successiva
    p.stdin.close(); p.wait()

def main(S, sigla, nome_video, carosello=False):
    """python3 progetti/xx.py [contact|render|slides|all]: anteprime, video, foto del carosello in _render/<sigla>/"""
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_render", sigla)
    os.makedirs(out, exist_ok=True)
    sc = build(S)
    what = sys.argv[1] if len(sys.argv) > 1 else "contact"
    if what in ("contact", "all"): contact(sc, f"{out}/anteprime.jpg")
    if what in ("slides", "all") and carosello: slides(sc, f"{out}/tiktok-carosello")
    if what in ("render", "all"): render(sc, f"{out}/{nome_video}")
    return out
