"""
Baraja de ejemplo: 24 cartas clásicas de lotería dibujadas con el mismo molde que usa el editor
de la app (marco exterior, marco interior crema, zigzag ondulado, número y leyenda en Lexend).

Sirve para los comps, el README y los tableros de muestra. Tus cartas personalizadas se crean
en la app; esta baraja solo ilustra el formato.

Uso (desde la raíz del repo):
  pip install pillow
  python tools/baraja_ejemplo.py            # -> cards/ejemplo/Loteria_01.jpg … Loteria_24.jpg
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "cards", "ejemplo")
FONT = os.path.join(REPO, "android", "app", "src", "main", "res", "font", "lexend_regular.ttf")

# Geometría de CardTemplate.kt (unidades de carta 1500 × 2125).
W, H = 1500, 2125
OUTER = 100
ZIG = (200, 225, 1300, 1900)
CREAM = "#F7EFE2"
FINAL = (750, 1063)
K = 2  # sobremuestreo del dibujo


def wavy(rect, amp=22, length=100, steps=12):
    """Contorno ondulado del zigzag (mismas curvas cuadráticas que la app)."""
    l, t, r, b = rect
    pts = []

    def quad(p0, c, p1):
        for i in range(steps):
            u = i / steps
            pts.append(((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * c[0] + u * u * p1[0],
                        (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * c[1] + u * u * p1[1]))

    nx, ny = round((r - l) / length), round((b - t) / length)
    lx, ly = (r - l) / nx, (b - t) / ny
    x = l
    for _ in range(nx):
        quad((x, t), (x + lx / 4, t - amp), (x + lx / 2, t)); quad((x + lx / 2, t), (x + 3 * lx / 4, t + amp), (x + lx, t)); x += lx
    y = t
    for _ in range(ny):
        quad((r, y), (r + amp, y + ly / 4), (r, y + ly / 2)); quad((r, y + ly / 2), (r - amp, y + 3 * ly / 4), (r, y + ly)); y += ly
    for _ in range(nx):
        quad((x, b), (x - lx / 4, b + amp), (x - lx / 2, b)); quad((x - lx / 2, b), (x - 3 * lx / 4, b - amp), (x - lx, b)); x -= lx
    for _ in range(ny):
        quad((l, y), (l - amp, y - ly / 4), (l, y - ly / 2)); quad((l, y - ly / 2), (l + amp, y - 3 * ly / 4), (l, y - ly)); y -= ly
    return pts


# ---------- Dibujo en un lienzo de 1000 × 1000 ----------

class Art:
    def __init__(self):
        self.im = Image.new("RGBA", (1000 * K, 1000 * K), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def e(self, box, c):
        self.d.ellipse([v * K for v in box], fill=c)

    def p(self, pts, c):
        self.d.polygon([(x * K, y * K) for x, y in pts], fill=c)

    def r(self, box, c, rad=0):
        self.d.rounded_rectangle([v * K for v in box], rad * K, fill=c)

    def l(self, pts, c, w):
        self.d.line([(x * K, y * K) for x, y in pts], fill=c, width=w * K, joint="curve")

    def pie(self, box, a, b, c):
        self.d.pieslice([v * K for v in box], a, b, fill=c)

    def star(self, cx, cy, ro, ri, c, n=5, rot=-90):
        pts = []
        for i in range(n * 2):
            a = math.radians(rot + i * 180 / n)
            rr = ro if i % 2 == 0 else ri
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        self.p(pts, c)


def gallo(a):
    a.p([(330, 520), (110, 240), (230, 500)], "#1F5A3A")
    a.p([(330, 560), (80, 420), (230, 620)], "#0E3B5C")
    a.p([(350, 610), (140, 640), (270, 720)], "#2E7D4F")
    a.e((300, 380, 700, 760), "#B23A1E")
    a.p([(560, 430), (600, 250), (720, 260), (690, 470)], "#B23A1E")
    a.e((570, 210, 730, 400), "#B23A1E")
    a.p([(585, 225), (600, 150), (635, 205), (660, 140), (685, 205), (720, 165), (715, 245)], "#E0262A")
    a.p([(722, 285), (800, 305), (722, 330)], "#F5A800")
    a.e((688, 330, 726, 410), "#E0262A")
    a.e((655, 270, 683, 298), "#1A1A1A")
    a.e((380, 480, 630, 660), "#8A2A14")
    for x0, x1 in ((470, 445), (560, 585)):
        a.l([(x0, 740), (x1, 900)], "#D9A53B", 16)
        a.l([(x1 - 45, 915), (x1, 900), (x1 + 45, 915)], "#D9A53B", 14)


def luna(a):
    mask = Image.new("L", a.im.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([200 * K, 160 * K, 800 * K, 760 * K], fill=255)
    md.ellipse([330 * K, 90 * K, 900 * K, 660 * K], fill=0)
    a.im.paste(Image.new("RGBA", a.im.size, "#F7E7A6"), (0, 0), mask)
    a.e((300, 470, 330, 500), "#1F2A5A")
    a.l([(285, 560), (330, 590)], "#1F2A5A", 10)
    for cx, cy, s in ((740, 760, 46), (820, 300, 30), (180, 860, 26)):
        a.star(cx, cy, s, s * 0.42, "#F5A800")


def sol(a):
    for i in range(12):
        t = math.radians(i * 30)
        a.l([(500 + 290 * math.cos(t), 480 + 290 * math.sin(t)), (500 + 400 * math.cos(t), 480 + 400 * math.sin(t))], "#FF6A13", 40)
    a.e((260, 240, 740, 720), "#F5A800")
    a.e((390, 400, 440, 450), "#5A2A08")
    a.e((560, 400, 610, 450), "#5A2A08")
    a.d.arc([400 * K, 450 * K, 600 * K, 610 * K], 20, 160, fill="#5A2A08", width=18 * K)


def estrella(a):
    a.star(500, 500, 400, 165, "#F5A800")
    a.star(500, 500, 190, 80, "#FFD25A")


def corazon(a):
    a.e((170, 220, 520, 560), "#D7261E")
    a.e((480, 220, 830, 560), "#D7261E")
    a.p([(185, 440), (500, 880), (815, 440), (500, 400)], "#D7261E")
    a.e((260, 300, 360, 380), "#FF8A80")
    a.l([(500, 140), (500, 260)], "#3A2215", 18)


def sandia(a):
    a.pie((90, 230, 910, 1050), 180, 360, "#2E7D32")
    a.pie((130, 270, 870, 1010), 180, 360, "#C5E1A5")
    a.pie((170, 310, 830, 970), 180, 360, "#E53935")
    for x, y in ((330, 520), (420, 440), (520, 410), (610, 450), (690, 540), (470, 560), (580, 560)):
        a.e((x - 14, y - 22, x + 14, y + 22), "#1A1A1A")


def nopal(a):
    a.p([(330, 940), (360, 800), (640, 800), (670, 940)], "#C2552D")
    a.e((380, 380, 620, 820), "#2E9E55")
    a.e((180, 250, 390, 560), "#2E9E55")
    a.e((610, 200, 820, 520), "#2E9E55")
    for x, y in ((470, 500), (530, 640), (450, 720), (260, 360), (300, 470), (700, 300), (720, 420)):
        a.l([(x - 12, y - 12), (x + 12, y + 12)], "#E8F5E9", 6)
    for x, y in ((230, 230), (700, 180), (500, 360)):
        a.e((x - 38, y - 46, x + 38, y + 46), "#E4007C")


def rosa(a):
    a.l([(500, 520), (480, 940)], "#2E7D32", 26)
    a.p([(485, 760), (330, 680), (300, 760), (470, 800)], "#43A047")
    a.p([(490, 660), (680, 590), (700, 670), (500, 700)], "#43A047")
    for box, c in (((270, 170, 730, 620), "#B71C1C"), ((310, 200, 690, 560), "#D32F2F"),
                   ((350, 250, 650, 520), "#E53935"), ((400, 300, 600, 470), "#EF5350"), ((450, 340, 550, 420), "#B71C1C")):
        a.e(box, c)


def pescado(a):
    a.p([(700, 500), (900, 340), (880, 500), (900, 660)], "#1565C0")
    a.e((120, 320, 760, 680), "#1E88E5")
    a.p([(380, 330), (470, 200), (560, 330)], "#1565C0")
    a.p([(400, 670), (470, 780), (540, 670)], "#1565C0")
    a.e((210, 430, 270, 490), "#FFFFFF")
    a.e((228, 448, 258, 478), "#1A1A1A")
    for x in (380, 470, 560):
        a.d.arc([(x - 60) * K, 400 * K, (x + 40) * K, 600 * K], 300, 60, fill="#90CAF9", width=10 * K)


def campana(a):
    a.r((470, 90, 530, 180), "#8D6E63", 20)
    a.pie((230, 150, 770, 690), 180, 360, "#F5A800")
    a.p([(230, 420), (770, 420), (860, 800), (140, 800)], "#F5A800")
    a.r((110, 770, 890, 840), "#E09000", 30)
    a.e((440, 820, 560, 940), "#8D6E63")
    a.l([(300, 520), (260, 760)], "#FFD25A", 18)


def arbol(a):
    a.r((440, 560, 560, 940), "#6D4C41", 20)
    for box in ((180, 230, 520, 560), (480, 200, 820, 540), (300, 80, 700, 440), (260, 380, 740, 700)):
        a.e(box, "#2E7D32")
    for x, y in ((330, 330), (640, 300), (520, 520), (390, 560)):
        a.e((x - 30, y - 30, x + 30, y + 30), "#E53935")


def pera(a):
    a.e((260, 420, 740, 920), "#C0CA33")
    a.e((340, 200, 660, 600), "#C0CA33")
    a.l([(500, 210), (520, 90)], "#5D4037", 20)
    a.p([(520, 130), (660, 70), (700, 150), (560, 170)], "#43A047")
    a.e((350, 520, 420, 640), "#E6EE9C")


def barril(a):
    a.e((220, 120, 780, 220), "#8D5A35")
    a.r((220, 170, 780, 880), "#A1673F", 60)
    a.e((220, 830, 780, 930), "#8D5A35")
    for y in (260, 500, 740):
        a.r((210, y, 790, y + 45), "#4E342E", 10)
    for x in (340, 500, 660):
        a.l([(x, 230), (x, 860)], "#8D5A35", 8)


def bandera(a):
    a.r((140, 80, 175, 960), "#6D4C41", 10)
    a.e((128, 60, 188, 120), "#F5A800")
    a.r((175, 140, 410, 560), "#00A35C")
    a.r((410, 140, 645, 560), "#FFFFFF")
    a.r((645, 140, 880, 560), "#D7261E")
    a.e((470, 290, 585, 405), "#8D6E63")
    a.d.arc([455 * K, 300 * K, 600 * K, 430 * K], 20, 160, fill="#2E7D32", width=10 * K)


def paraguas(a):
    a.pie((120, 160, 880, 920), 180, 360, "#6B3FA0")
    for i in range(4):
        x0 = 120 + i * 190
        a.pie((x0, 470, x0 + 190, 610), 0, 180, "#6B3FA0")
    a.p([(500, 160), (430, 540), (570, 540)], "#8E63C9")
    a.l([(500, 540), (500, 860)], "#3A2215", 22)
    a.d.arc([400 * K, 800 * K, 500 * K, 900 * K], 0, 180, fill="#3A2215", width=22 * K)
    a.l([(500, 100), (500, 165)], "#3A2215", 18)


def escalera(a):
    a.l([(320, 80), (260, 940)], "#8D5A35", 40)
    a.l([(680, 80), (740, 940)], "#8D5A35", 40)
    for i in range(7):
        y = 170 + i * 115
        t = (y - 80) / 860
        a.l([(320 - 60 * t, y), (680 + 60 * t, y)], "#A1673F", 30)


def maceta(a):
    a.p([(280, 600), (720, 600), (660, 930), (340, 930)], "#C2552D")
    a.r((250, 560, 750, 640), "#A63F1F", 16)
    for pts in (((500, 570), (330, 250), (440, 560)), ((500, 570), (500, 120), (560, 560)), ((500, 570), (700, 230), (580, 570)),
                ((500, 570), (230, 430), (420, 590)), ((500, 570), (790, 420), (600, 590))):
        a.p(pts, "#2E9E55")
    for x, y in ((330, 250), (500, 120), (700, 230)):
        a.e((x - 40, y - 40, x + 40, y + 40), "#E4007C")


def cantaro(a):
    a.d.arc([560 * K, 260 * K, 820 * K, 600 * K], 270, 90, fill="#A63F1F", width=34 * K)
    a.e((200, 300, 800, 920), "#C2552D")
    a.r((390, 150, 610, 360), "#C2552D", 30)
    a.r((360, 130, 640, 190), "#A63F1F", 20)
    a.r((205, 560, 795, 620), "#F5A800")
    for x in range(250, 780, 70):
        a.e((x - 14, 576, x + 14, 604), "#2F5DD8")


def botella(a):
    a.r((420, 80, 580, 140), "#5D4037", 14)
    a.r((440, 130, 560, 330), "#2E7D32", 30)
    a.p([(440, 300), (560, 300), (680, 440), (320, 440)], "#2E7D32")
    a.r((320, 420, 680, 940), "#2E7D32", 50)
    a.r((340, 560, 660, 780), "#F7EFE2", 16)
    a.r((390, 640, 610, 700), "#D7261E", 10)
    a.l([(370, 460), (370, 900)], "#66BB6A", 18)


def mano(a):
    skin = "#E9B48A"
    a.r((290, 450, 710, 900), skin, 120)
    for x0, top in ((300, 160), (400, 100), (500, 120), (600, 200)):
        a.r((x0, top, x0 + 95, 560), skin, 48)
    a.p([(300, 600), (130, 430), (190, 380), (360, 520)], skin)
    a.e((120, 360, 220, 460), skin)
    a.l([(380, 620), (420, 780)], "#C98B5E", 10)


def bota(a):
    a.p([(330, 100), (590, 100), (600, 640), (860, 720), (880, 860), (300, 860)], "#6D4C41")
    a.r((300, 840, 470, 920), "#3E2723", 16)
    a.r((560, 840, 880, 900), "#3E2723", 16)
    a.r((320, 100, 600, 190), "#8D6E63", 20)
    a.e((220, 760, 300, 840), "#F5A800")
    for x, y in ((430, 330), (470, 450), (430, 570)):
        a.star(x, y, 40, 16, "#F5A800")


def calavera(a):
    a.e((230, 140, 770, 680), "#FAFAFA")
    a.r((340, 560, 660, 820), "#FAFAFA", 40)
    a.e((310, 360, 460, 510), "#1A1A1A")
    a.e((540, 360, 690, 510), "#1A1A1A")
    a.p([(500, 540), (465, 610), (535, 610)], "#1A1A1A")
    for x in range(380, 640, 52):
        a.l([(x, 680), (x, 790)], "#1A1A1A", 8)
    a.l([(360, 735), (640, 735)], "#1A1A1A", 8)
    for x, c in ((330, "#E4007C"), (500, "#F5A800"), (670, "#00A9B5")):
        a.e((x - 55, 150, x + 55, 260), c)
        a.e((x - 18, 187, x + 18, 223), "#FAFAFA")


def chalupa(a):
    a.p([(80, 620), (920, 620), (800, 790), (200, 790)], "#8D5A35")
    a.r((80, 600, 920, 640), "#6D4C41", 10)
    a.l([(760, 200), (640, 780)], "#3E2723", 18)
    for x, c in ((260, "#E4007C"), (360, "#F5A800"), (460, "#D7261E"), (560, "#FF6A13")):
        a.e((x - 60, 500, x + 60, 610), c)
        a.e((x - 22, 535, x + 22, 575), "#FFD25A")
    a.d.arc([60 * K, 800 * K, 300 * K, 880 * K], 200, 340, fill="#2F5DD8", width=14 * K)
    a.d.arc([700 * K, 800 * K, 940 * K, 880 * K], 200, 340, fill="#2F5DD8", width=14 * K)


def pino(a):
    a.r((450, 780, 550, 940), "#6D4C41", 14)
    for top, base, half in ((80, 380, 170), (250, 580, 260), (430, 800, 350)):
        a.p([(500, top), (500 + half, base), (500 - half, base)], "#1B5E20")
    a.star(500, 90, 60, 25, "#F5A800")


DECK = [
    ("EL GALLO", gallo, "#2F5DD8", "#F3D9A8"),
    ("LA LUNA", luna, "#1F2A5A", "#8EA2D8"),
    ("EL SOL", sol, "#E4007C", "#FFF1B8"),
    ("LA ESTRELLA", estrella, "#00A9B5", "#D6F1F2"),
    ("EL CORAZÓN", corazon, "#E91E63", "#FCE4EC"),
    ("LA SANDÍA", sandia, "#2E7D32", "#F8D7D0"),
    ("EL NOPAL", nopal, "#00A35C", "#F3E3A8"),
    ("LA ROSA", rosa, "#B71C1C", "#E8F5E9"),
    ("EL PESCADO", pescado, "#0D47A1", "#D7ECFA"),
    ("LA CAMPANA", campana, "#6B3FA0", "#F3E5F5"),
    ("EL ÁRBOL", arbol, "#33691E", "#FFF3D6"),
    ("LA PERA", pera, "#827717", "#FFE0D1"),
    ("EL BARRIL", barril, "#FF6A13", "#FFE7CC"),
    ("LA BANDERA", bandera, "#1A1A1A", "#E3E3E3"),
    ("EL PARAGUAS", paraguas, "#F5A800", "#E6DDF5"),
    ("LA ESCALERA", escalera, "#2F5DD8", "#FFE9B8"),
    ("LA MACETA", maceta, "#A63F1F", "#E7F5D8"),
    ("EL CÁNTARO", cantaro, "#00A9B5", "#FFE3C9"),
    ("LA BOTELLA", botella, "#E4007C", "#E8F5E9"),
    ("LA MANO", mano, "#6B3FA0", "#FDE3C8"),
    ("LA BOTA", bota, "#FF6A13", "#F3E3D3"),
    ("LA CALAVERA", calavera, "#1A1A1A", "#B39DDB"),
    ("LA CHALUPA", chalupa, "#2F5DD8", "#CDEBF5"),
    ("EL PINO", pino, "#1B5E20", "#E3F2FD"),
]


def luminance(hex_color):
    r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def legend_layout(text, font_path, max_w=980):
    """Igual que CardTemplate.legendLines: 1 línea si cabe; si no, 2 líneas; baja el tamaño."""
    size = 104
    while size >= 48:
        f = ImageFont.truetype(font_path, size)
        if f.getlength(text) <= max_w:
            return [text], f
        words = text.split()
        if len(words) > 1 and size <= 92:
            best = min(((" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))),
                       key=lambda p: max(f.getlength(p[0]), f.getlength(p[1])))
            if max(f.getlength(best[0]), f.getlength(best[1])) <= max_w:
                return list(best), f
        size -= 4
    return [text], ImageFont.truetype(font_path, 48)


def render(number, name, draw, outer, zig):
    card = Image.new("RGB", (W, H), outer)
    d = ImageDraw.Draw(card)
    d.rectangle([OUTER, OUTER, W - OUTER, H - OUTER], fill=CREAM)
    d.polygon(wavy(ZIG), fill=zig)

    art = Art()
    draw(art)
    art_img = art.im.resize((900, 900), Image.LANCZOS)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(wavy(ZIG), fill=255)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.paste(art_img, (300, 520), art_img)
    card.paste(layer, (0, 0), Image.composite(layer, Image.new("RGBA", (W, H), (0, 0, 0, 0)), mask))

    ink = "#1A1A1A" if luminance(zig) > 0.42 else "#FFFFFF"
    d.text((300, 410), f"# {number}", font=ImageFont.truetype(FONT, 82), fill=ink, anchor="ls")
    lines, f = legend_layout(name, FONT)
    line_h = f.size * 1.14
    base = 1752 - line_h * len(lines) / 2 + f.size * 0.82
    for line in lines:
        d.text((W / 2, base), line, font=f, fill=ink, anchor="ms")
        base += line_h
    return card.resize(FINAL, Image.LANCZOS)


def main():
    os.makedirs(OUT, exist_ok=True)
    for i, (name, draw, outer, zig) in enumerate(DECK, start=1):
        render(i, name, draw, outer, zig).save(os.path.join(OUT, f"Loteria_{i:02d}.jpg"), quality=88, optimize=True)
    print(f"{len(DECK)} cartas en {OUT}")


if __name__ == "__main__":
    main()
