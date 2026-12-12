import os
from PIL import Image, ImageChops, ImageDraw, ImageEnhance

FOLDER = os.path.dirname(os.path.abspath(__file__))
_cache = {}


def cari_file(nama):

    for folder in (os.path.join(FOLDER, "gambar"), FOLDER):
        lokasi = os.path.join(folder, nama)
        if os.path.exists(lokasi):
            return lokasi
    raise FileNotFoundError(
        f"File gambar '{nama}' tidak ditemukan (dicari di folder 'gambar/' dan folder proyek)."
    )


def buka(nama):

    if nama not in _cache:
        _cache[nama] = Image.open(cari_file(nama)).convert("RGBA")
    return _cache[nama]


def ubah_ukuran(gambar, w, h):

    return gambar.resize((max(1, round(w)), max(1, round(h))), Image.LANCZOS)


def atur_kecerahan(gambar, faktor):

    r, g, b, a = gambar.split()
    rgb = ImageEnhance.Brightness(Image.merge("RGB", (r, g, b))).enhance(faktor)
    rgb.putalpha(a)
    return rgb


def _hex_ke_rgb(warna):
    warna = warna.lstrip("#")
    return tuple(int(warna[i:i + 2], 16) for i in (0, 2, 4))


def tint(gambar, warna, opacity):

    r, g, b = _hex_ke_rgb(warna)
    alpha = gambar.split()[3].point(lambda v: int(v * opacity))
    lapisan = Image.new("RGBA", gambar.size, (r, g, b, 0))
    lapisan.putalpha(alpha)
    return lapisan


def lapisan_gelap(w, h, warna, opacity):

    r, g, b = _hex_ke_rgb(warna)
    return Image.new("RGBA", (max(1, round(w)), max(1, round(h))), (r, g, b, int(255 * opacity)))


def lingkaran_persen(gambar, persen, redup=0.25):

    persen = max(0, min(100, persen))
    w, h = gambar.size
    alpha = gambar.split()[3]

    besar = 4
    topeng = Image.new("L", (w * besar, h * besar), 0)
    if persen >= 100:
        topeng.paste(255, (0, 0, w * besar, h * besar))
    elif persen > 0:
        ImageDraw.Draw(topeng).pieslice((0, 0, w * besar - 1, h * besar - 1),
                                        -90, -90 + 360 * persen / 100, fill=255)
    topeng = topeng.resize((w, h), Image.LANCZOS)

    faktor = topeng.point(lambda v: int(v + redup * (255 - v)))
    hasil = gambar.copy()
    hasil.putalpha(ImageChops.multiply(alpha, faktor))
    return hasil