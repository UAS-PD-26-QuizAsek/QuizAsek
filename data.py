import os

FRAME_W, FRAME_H = 1920, 1080

# ====== PENGATURAN ANIMASI TOMBOL ======
HOVER_TERANG = 1.12
TEKAN_GELAP = 0.85
TEKAN_SKALA = 0.94
JEDA_PINDAH = 90
# ====== JENDELA ======
JUDUL = "QuizAsek"
UKURAN_JENDELA = (1280, 720)
UKURAN_MINIMUM = (640, 360)
FILE_IKON = "logo.png"
WARNA_SISI = "#E6F7FD"

HALAMAN_AWAL = "welcome"

AKSI = {"keluar", "sebelumnya", "buka_popup", "tutup_popup", "keluar_kuis", "lanjutkan", "ulangi_kuis"}

# ============ SIDEBAR (ditulis sekali, dipakai beranda & menu_kuis) ============
SIDEBAR = [
    ("beranda",   "tombolberanda2.png",   23, 288, 283,  95, "beranda"),
    ("menu_kuis", "tombolmenukuis2.png",  23, 408, 283,  95, "menu_kuis"),
    ("tentang",   "tomboltentang2.png",   23, 532, 283,  95, "tentang"),
    ("keluar",    "tombolkeluar2.png",    23, 663, 283,  95, "keluar"),
    ("profil",    "tombolprofil2.png",     8, 807, 315, 258, "profil"),
]

# ============ HALAMAN ============
HALAMAN = {
    "welcome": {"bg": "desktop1.png", "tombol": [
        ("masuk", "tombolD1.png", 783, 706, 342, 113, "beranda"),
    ]},
    "beranda": {"bg": "desktop2.png", "sidebar": True, "tombol": []},
    "menu_kuis": {"bg": "desktop3.png", "sidebar": True, "tombol": [
        ("umum",         "tombolumum3.png",            360, 490, 335, 275, "level"),
        ("tidak_umum",   "tomboltidakumum3.png",       706, 491, 335, 275, "segera_hadir"),
        ("sangat_tidak", "tombolsangattidakumum3.png", 1052, 493, 335, 275, "segera_hadir"),
    ]},
    "soal": {"bg": "desktop4.png", "tombol": [
        ("lanjutkan", "tombollanjutkan4.png", 1288, 880, 272, 72, "lanjutkan"),
        ("kembali",   "tombolkembali4.png",   1584,  46, 199, 54, "buka_popup"),
    ]},
    "hasil": {"bg": "desktop5.png", "tombol": [
        ("ulangi",  "tombolulangi5.png",     354, 889, 272, 69, "ulangi_kuis"),
        ("lanjut",  "tombollanjutkuis5.png", 826, 889, 273, 72, "level"),
        ("kembali", "tombolkembali5.png",   1319, 889, 272, 69, "menu_kuis"),
    ]},
    "tentang": {"bg": "desktop6.png", "tombol": [
        ("kembali", "tombolkembali6.png", 1238, 806, 303, 83, "sebelumnya"),
    ]},
    "segera_hadir": {"bg": "desktop8.png", "tombol": [
        ("kembali", "tombolkembali8.png", 394, 785, 469, 96, "menu_kuis"),
    ]},
    "profil": {"bg": "desktop9.png", "tombol": [
        ("kembali", "tombolkembali9.png", 741, 720, 464, 96, "sebelumnya"),
    ]},
    "level": {"bg": "desktop10.png", "tombol": [
        ("kembali", "tombolkembali10.png", 1584, 46, 199, 54, "menu_kuis"),
    ]},
}

# ============ POPUP KELUAR (lapisan di atas halaman "soal") : dipakai Tahap 3 ============
DIM = ("#000000", 0.35)
POPUP = {
    "gambar": "popupkeluar4.png", "x": 595, "y": 263, "w": 730, "h": 414,
    "tombol": [
        ("lanjut_kerja", "tombollanjutkanmengerjakan4.png", 637, 572, 350, 74, "tutup_popup"),
        ("ya_keluar",    "tombolkeluar4.png",               1045, 572, 245, 74, "keluar_kuis"),
    ],
}

# ============ HALAMAN SOAL : dipakai Tahap 2 ============
JUMLAH_SOAL = 5
WAKTU_PER_SOAL = 7
KOTAK_SOAL = (363, 277, 1182, 293)
TITIK_SOAL = (413, 316)
KOTAK_NOMOR = (506, 207, 54, 60)
KOTAK_WAKTU = (1365, 219, 134, 60)
JAWABAN_FILE = "tomboljawaban4.png"
JAWABAN_W, JAWABAN_H = 578.66, 110.88
JAWABAN_POS = [(369.37, 601), (972.37, 601), (369.37, 745.42), (972, 745.42)]
HURUF = ["A", "B", "C", "D"]
JAWABAN_TEKS_X, JAWABAN_TEKS_Y = 32, 30
JAWABAN_PAD_KANAN = 32
SOAL_PAD_KANAN = 50
TOMBOL_MATI = 0.75
WARNA_BENAR = ("#22C55E", 0.35)
WARNA_SALAH = ("#EF4444", 0.35)

# ============ HALAMAN HASIL : dipakai Tahap 3 ============
LINGKARAN = ("ikonlingkaran5.png", 808, 368, 300, 300)
LINGKARAN_REDUP = 0.25
KOTAK_PERSEN = (884, 441, 193, 165)
TITIK_PERSEN = (958, 518)
PERSEN_PAKAI_TANDA = False
KOTAK_BENAR = (647, 739, 69, 60)
KOTAK_SALAH = (1005, 739, 69, 59)
KOTAK_HASIL_WAKTU = (1336, 738, 100, 60)

# ============ LEVEL : dipakai Tahap 3 ============
JUMLAH_LEVEL = 21
FILE_SEGEL = "kotaksegel10.png"
LEVEL_W, LEVEL_H = 150, 120
LEVEL_X0, LEVEL_DX, LEVEL_Y0, LEVEL_DY = 340, 179.7, 357, 152
BARIS3_TERBALIK = True


def file_terbuka(n):

    return f"kotakterbuka{n}.png"


def posisi_level(n):

    baris, kolom = divmod(n - 1, 7)
    if baris == 2 and BARIS3_TERBALIK:
        kolom = 6 - kolom
    return round(LEVEL_X0 + kolom * LEVEL_DX), LEVEL_Y0 + baris * LEVEL_DY


# ============ GAYA TEKS: (font, ukuran px di frame 1920x1080, warna, tebal) ============
GAYA = {
    "soal":    ("Poppins", 37, "#000000", True),
    "jawaban": ("Poppins", 24, "#000000", False),
    "nomor":   ("Poppins", 40, "#000000", True),
    "waktu":   ("Poppins", 40, "#000000", False),
    "persen":  ("Poppins SemiBold", 96, "#000000", False),
    "hasil":   ("Poppins", 40, "#000000", False),
}


# ============ PEMERIKSA DATA ============
def _semua_tombol():
    for nama, h in HALAMAN.items():
        daftar = list(h["tombol"]) + (SIDEBAR if h.get("sidebar") else [])
        yield nama, h, daftar


def periksa_data():
    folder = os.path.dirname(os.path.abspath(__file__))
    folder_gambar = os.path.join(folder, "gambar")
    masalah, wajib = [], set()

    for nama, h, daftar in _semua_tombol():
        wajib.add(h["bg"])
        ids = [t[0] for t in daftar]
        for d in sorted({i for i in ids if ids.count(i) > 1}):
            masalah.append(f"{nama}: nama tombol dobel '{d}'")
        for n, f, x, y, w, hh, tujuan in daftar:
            wajib.add(f)
            if x < 0 or y < 0 or x + w > FRAME_W or y + hh > FRAME_H:
                masalah.append(f"{nama}.{n}: keluar dari frame 1920x1080")
            if tujuan not in HALAMAN and tujuan not in AKSI:
                masalah.append(f"{nama}.{n}: tujuan '{tujuan}' tidak dikenal")

    for n, f, x, y, w, hh, tujuan in POPUP["tombol"]:
        if tujuan not in HALAMAN and tujuan not in AKSI:
            masalah.append(f"popup.{n}: tujuan '{tujuan}' tidak dikenal")

    if HALAMAN_AWAL not in HALAMAN:
        masalah.append(f"HALAMAN_AWAL '{HALAMAN_AWAL}' tidak ada di HALAMAN")

    # file untuk tahap berikutnya (hanya diperiksa, belum dipakai Tahap 1)
    wajib |= {POPUP["gambar"], JAWABAN_FILE, LINGKARAN[0], FILE_SEGEL}
    wajib |= {t[1] for t in POPUP["tombol"]}
    wajib |= {file_terbuka(n) for n in range(1, JUMLAH_LEVEL + 1)}

    for f in sorted(wajib):
        if not (os.path.exists(os.path.join(folder_gambar, f)) or os.path.exists(os.path.join(folder, f))):
            masalah.append(f"file tidak ada: {f}")
    return masalah


if __name__ == "__main__":
    hasil = periksa_data()
    if hasil:
        print(f"{len(hasil)} masalah ditemukan:")
        print("\n".join(" - " + m for m in hasil))
    else:
        print("Data aman: tidak ada file hilang, nama dobel, atau tujuan salah.")