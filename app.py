import os
import tkinter as tk
from tkinter import font as tkfont
from PIL import ImageTk

import data
import gambar as gbr
import progres
from kuis import Kuis
from suara import SistemSuara


def muat_font():
    """Windows: muat file .ttf/.otf dari folder 'font/' (jika ada) supaya Poppins tersedia
    tanpa harus dipasang. Dipanggil saat file ini diimpor, sebelum jendela dibuat."""
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "font")
    if os.name != "nt" or not os.path.isdir(folder):
        return
    import ctypes
    for nama in os.listdir(folder):
        if nama.lower().endswith((".ttf", ".otf")):
            ctypes.windll.gdi32.AddFontResourceExW(os.path.join(folder, nama), 0x10, 0)


muat_font()

URUTAN_EVENT = ("<Enter>", "<Leave>", "<ButtonPress-1>", "<ButtonRelease-1>")


class App:
    def __init__(self, root):
        self.root = root
        root.title(data.JUDUL)
        lebar, tinggi = data.UKURAN_JENDELA
        root.geometry(f"{lebar}x{tinggi}")
        root.minsize(*data.UKURAN_MINIMUM)
        root.aspect(16, 9, 16, 9)
        self._pasang_ikon()
        self._cek_font()

        self.suara = SistemSuara()
        self.kuis = Kuis()

        # STATE
        self.halaman = data.HALAMAN_AWAL
        self.sebelumnya = "beranda"
        self.level_terbuka = progres.muat()
        self.popup_terbuka = False
        self.sisa = data.WAKTU_PER_SOAL
        self.id_timer = None
        self.id_waktu = None
        self.aksi = {}
        self.tombol = {}
        self.sedang_tekan = None
        self.foto = []
        self.timer_resize = None
        self.sx = self.sy = 1.0
        self._dilaporkan = set()

        self.canvas = tk.Canvas(root, bg=data.WARNA_SISI, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.saat_resize)

        self.daftarkan("lanjutkan", self.lanjutkan)
        self.daftarkan("ulangi_kuis", self.ulangi_kuis)
        self.daftarkan("buka_popup", self.buka_popup)
        self.daftarkan("tutup_popup", self.tutup_popup)
        self.daftarkan("keluar_kuis", self.keluar_kuis)

    # ================= navigasi =================
    def daftarkan(self, nama_aksi, fungsi):

        self.aksi[nama_aksi] = fungsi

    def pindah(self, nama_halaman):
        if nama_halaman not in data.HALAMAN:
            print(f"Halaman '{nama_halaman}' tidak ada di data.HALAMAN")
            return
        self.hentikan_timer()
        self.popup_terbuka = False
        if nama_halaman != self.halaman:
            self.sebelumnya = self.halaman
        self.halaman = nama_halaman
        self.render()

    def jalankan(self, tujuan):
        if tujuan in data.HALAMAN:
            if tujuan != self.halaman:
                self.pindah(tujuan)
        elif tujuan == "keluar":
            self.root.destroy()
        elif tujuan == "sebelumnya":
            self.pindah(self.sebelumnya)
        elif tujuan.startswith("mulai_level_"):
            self.mulai_level(int(tujuan.rsplit("_", 1)[1]))
        elif tujuan.startswith("jawab_"):
            self.jawab(int(tujuan.rsplit("_", 1)[1]))
        elif tujuan in self.aksi:
            self.aksi[tujuan]()
        else:
            print(f"Aksi '{tujuan}' belum tersedia (dibuat di tahap berikutnya).")

    # ================= kuis =================
    def mulai_level(self, level):
        if not self.kuis.mulai(level):
            return
        self.pindah("soal")
        self.mulai_timer()

    def ulangi_kuis(self):
        if self.kuis.level:
            self.mulai_level(self.kuis.level)

    # ---------- popup keluar ----------
    def buka_popup(self):
        if self.halaman != "soal" or self.popup_terbuka:
            return
        self.jeda_timer()
        self.popup_terbuka = True
        self.render()

    def tutup_popup(self):
        if not self.popup_terbuka:
            return
        self.popup_terbuka = False
        self.render()
        self.lanjut_timer()

    def keluar_kuis(self):
        self.kuis.reset()
        self.pindah("menu_kuis")

    def jawab(self, indeks):
        if self.halaman != "soal" or self.popup_terbuka or self.kuis.sudah_dijawab:
            return
        terpakai = data.WAKTU_PER_SOAL - self.sisa
        benar = self.kuis.jawab(indeks, terpakai)
        if benar is None:
            return
        self.hentikan_timer()
        if benar:
            self.suara.benar()
        else:
            self.suara.salah()
        self.render()

    def waktu_habis(self):
        if self.halaman != "soal" or self.popup_terbuka:
            return
        if not self.kuis.waktu_habis(data.WAKTU_PER_SOAL):
            return
        self.suara.salah()
        self.render()

    def lanjutkan(self):
        k = self.kuis
        if self.halaman != "soal" or self.popup_terbuka or not k.sudah_dijawab:
            return
        if k.lanjut():
            self.render()
            self.mulai_timer()
        else:
            self.level_terbuka = progres.buka_sampai(k.level + 1, data.JUMLAH_LEVEL)
            self.pindah("hasil")

    # ================= timer =================
    def mulai_timer(self):
        self.hentikan_timer()
        self.sisa = data.WAKTU_PER_SOAL
        self._tick()

    def _tick(self):
        self.id_timer = None
        self._tampil_waktu()
        if self.sisa <= 0:
            self.waktu_habis()
            return
        self.id_timer = self.root.after(1000, self._kurangi)

    def _kurangi(self):
        self.id_timer = None
        self.sisa -= 1
        self._tick()

    def hentikan_timer(self):
        if self.id_timer is not None:
            self.root.after_cancel(self.id_timer)
            self.id_timer = None

    def jeda_timer(self):
        self.hentikan_timer()

    def lanjut_timer(self):
        if (self.halaman == "soal" and self.id_timer is None
                and not self.kuis.sudah_dijawab and self.sisa > 0):
            self.id_timer = self.root.after(1000, self._kurangi)

    def _format_waktu(self, detik):
        return f"{detik // 60:02d} : {detik % 60:02d}"

    def _tampil_waktu(self):

        if self.id_waktu is not None:
            self.canvas.itemconfig(self.id_waktu, text=self._format_waktu(self.sisa))

    # ================= internal =================
    def _pasang_ikon(self):
        try:
            self.ikon = ImageTk.PhotoImage(gbr.buka(data.FILE_IKON))
            self.root.iconphoto(True, self.ikon)
        except Exception as e:
            print("Ikon jendela tidak dipasang:", e)

    def _cek_font(self):
        ada = set(tkfont.families(self.root))
        for nama in sorted({g[0] for g in data.GAYA.values()}):
            if nama not in ada:
                print(f"Font '{nama}' belum terpasang, Tkinter memakai font pengganti. "
                      f"Pasang fontnya, atau taruh file .ttf di folder 'font/'.")

    def _lapor(self, error):
        pesan = str(error)
        if pesan not in self._dilaporkan:
            self._dilaporkan.add(pesan)
            print(pesan)

    def saat_resize(self, event):
        if self.timer_resize:
            self.root.after_cancel(self.timer_resize)
        self.timer_resize = self.root.after(50, self.render)

    # ================= menggambar =================
    def render(self):

        lebar = self.canvas.winfo_width()
        tinggi = self.canvas.winfo_height()
        if lebar < 10 or tinggi < 10:
            return
        self.sx = lebar / data.FRAME_W
        self.sy = tinggi / data.FRAME_H

        self.canvas.delete("all")
        self.canvas.config(cursor="")
        self.foto.clear()
        self.tombol.clear()
        self.sedang_tekan = None
        self.id_waktu = None

        halaman = data.HALAMAN[self.halaman]
        self.taruh(halaman["bg"], 0, 0, data.FRAME_W, data.FRAME_H)
        if halaman.get("sidebar"):
            for t in data.SIDEBAR:
                self.pasang_tombol(t)
        for t in halaman["tombol"]:
            if self.halaman == "soal" and t[0] == "lanjutkan" and not self.kuis.sudah_dijawab:
                self.pasang_tombol(t, aktif=False, redup=True)
            else:
                self.pasang_tombol(t)

        if self.halaman == "soal":
            self._gambar_soal()
            if self.popup_terbuka:
                self._gambar_popup()
        elif self.halaman == "level":
            self._gambar_level()
        elif self.halaman == "hasil":
            self._gambar_hasil()

    def taruh(self, nama_file, x, y, w, h, anchor="nw"):

        try:
            gambar = gbr.ubah_ukuran(gbr.buka(nama_file), w * self.sx, h * self.sy)
        except FileNotFoundError as e:
            self._lapor(e)
            return None
        foto = ImageTk.PhotoImage(gambar)
        self.foto.append(foto)
        return self.canvas.create_image(round(x * self.sx), round(y * self.sy),
                                        image=foto, anchor=anchor)

    def teks(self, isi, x, y, gaya, lebar=None, anchor="nw", rata="left"):
        """Tulis teks di koordinat frame. Ukuran font Figma dikali skala tinggi."""
        nama, ukuran, warna, tebal = data.GAYA[gaya]
        px = -max(1, round(ukuran * self.sy))        # negatif = piksel di Tkinter
        font = (nama, px, "bold") if tebal else (nama, px)
        opsi = {"text": isi, "font": font, "fill": warna, "anchor": anchor, "justify": rata}
        if lebar:
            opsi["width"] = max(1, round(lebar * self.sx))
        return self.canvas.create_text(round(x * self.sx), round(y * self.sy), **opsi)

    def pasang_tombol(self, t, aktif=True, klik=True, redup=False, popup=False):

        nama, file, x, y, w, h, tujuan = t
        if self.popup_terbuka and not popup:
            aktif = False
        try:
            asli = gbr.buka(file)
        except FileNotFoundError as e:
            self._lapor(e)
            return None

        lebar, tinggi = w * self.sx, h * self.sy
        dasar = gbr.ubah_ukuran(asli, lebar, tinggi)
        pusat_x = round((x + w / 2) * self.sx)
        pusat_y = round((y + h / 2) * self.sy)

        if not aktif:
            gambar = gbr.atur_kecerahan(dasar, data.TOMBOL_MATI) if redup else dasar
            foto = ImageTk.PhotoImage(gambar)
            self.foto.append(foto)
            return self.canvas.create_image(pusat_x, pusat_y, image=foto, anchor="center")

        kecil = gbr.ubah_ukuran(asli, lebar * data.TEKAN_SKALA, tinggi * data.TEKAN_SKALA)
        normal = ImageTk.PhotoImage(dasar)
        hover = ImageTk.PhotoImage(gbr.atur_kecerahan(dasar, data.HOVER_TERANG))
        tekan = ImageTk.PhotoImage(gbr.atur_kecerahan(kecil, data.TEKAN_GELAP))
        item = self.canvas.create_image(pusat_x, pusat_y, image=normal, anchor="center")

        self.tombol[item] = {
            "nama": nama, "tujuan": tujuan, "klik": klik,
            "normal": normal, "hover": hover, "tekan": tekan,
            "kotak": self.canvas.bbox(item),
        }
        self._ikat(item, item)
        return item

    def _ikat(self, item, item_tombol):

        for urutan, fungsi in zip(URUTAN_EVENT, (self.saat_masuk, self.saat_keluar,
                                                 self.saat_tekan, self.saat_lepas)):
            self.canvas.tag_bind(item, urutan, lambda e, i=item_tombol, f=fungsi: f(e, i))

    # ---------- halaman soal ----------
    def _gambar_soal(self):
        k = self.kuis
        if not k.daftar:
            return
        s = k.soal_sekarang

        for i, (jx, jy) in enumerate(data.JAWABAN_POS[:len(s["pilihan"])]):
            kotak = (f"jawaban{i}", data.JAWABAN_FILE, jx, jy,
                     data.JAWABAN_W, data.JAWABAN_H, f"jawab_{i}")
            item = self.pasang_tombol(kotak, aktif=not k.sudah_dijawab, klik=False)
            self._warnai_jawaban(i, jx, jy, s)
            id_teks = self.teks(f"{data.HURUF[i]}. {s['pilihan'][i]}",
                                jx + data.JAWABAN_TEKS_X, jy + data.JAWABAN_TEKS_Y, "jawaban",
                                lebar=data.JAWABAN_W - data.JAWABAN_TEKS_X - data.JAWABAN_PAD_KANAN)
            if item in self.tombol:
                self._ikat(id_teks, item)

        kx, ky, kw, kh = data.KOTAK_SOAL
        tx, ty = data.TITIK_SOAL
        self.teks(s["soal"], tx, ty, "soal", lebar=kx + kw - tx - data.SOAL_PAD_KANAN)
        nx, ny = data.KOTAK_NOMOR[:2]
        self.teks(f"{k.nomor + 1}/{k.jumlah}", nx, ny, "nomor")
        wx, wy = data.KOTAK_WAKTU[:2]
        self.id_waktu = self.teks(self._format_waktu(self.sisa), wx, wy, "waktu")

    def _warnai_jawaban(self, i, jx, jy, s):

        k = self.kuis
        warna = None
        if k.sudah_dijawab:
            if i == s["kunci"]:
                warna = data.WARNA_BENAR
            elif i == k.dipilih:
                warna = data.WARNA_SALAH
        if warna is None:
            return
        try:
            dasar = gbr.ubah_ukuran(gbr.buka(data.JAWABAN_FILE),
                                    data.JAWABAN_W * self.sx, data.JAWABAN_H * self.sy)
        except FileNotFoundError:
            return
        foto = ImageTk.PhotoImage(gbr.tint(dasar, warna[0], warna[1]))
        self.foto.append(foto)
        self.canvas.create_image(round((jx + data.JAWABAN_W / 2) * self.sx),
                                 round((jy + data.JAWABAN_H / 2) * self.sy),
                                 image=foto, anchor="center")

    # ---------- popup keluar ----------
    def _gambar_popup(self):
        warna, opacity = data.DIM
        foto = ImageTk.PhotoImage(gbr.lapisan_gelap(data.FRAME_W * self.sx, data.FRAME_H * self.sy,
                                                    warna, opacity))
        self.foto.append(foto)
        self.canvas.create_image(0, 0, image=foto, anchor="nw")
        p = data.POPUP
        self.taruh(p["gambar"], p["x"], p["y"], p["w"], p["h"])
        for t in p["tombol"]:
            self.pasang_tombol(t, popup=True)

    # ---------- halaman hasil ----------
    def _gambar_hasil(self):
        k = self.kuis
        if not k.daftar:
            return
        gambar, x, y, w, h = data.LINGKARAN
        try:
            dasar = gbr.ubah_ukuran(gbr.buka(gambar), w * self.sx, h * self.sy)
            foto = ImageTk.PhotoImage(gbr.lingkaran_persen(dasar, k.persen, data.LINGKARAN_REDUP))
            self.foto.append(foto)
            self.canvas.create_image(round(x * self.sx), round(y * self.sy), image=foto, anchor="nw")
        except FileNotFoundError as e:
            self._lapor(e)
        persen = f"{k.persen}%" if data.PERSEN_PAKAI_TANDA else str(k.persen)
        self.teks(persen, data.TITIK_PERSEN[0], data.TITIK_PERSEN[1], "persen", anchor="center")
        self.teks(str(k.benar), data.KOTAK_BENAR[0], data.KOTAK_BENAR[1], "hasil")
        self.teks(str(k.salah), data.KOTAK_SALAH[0], data.KOTAK_SALAH[1], "hasil")
        self.teks(self._format_waktu(k.waktu_total), data.KOTAK_HASIL_WAKTU[0],
                  data.KOTAK_HASIL_WAKTU[1], "hasil")

    # ---------- halaman level ----------
    def _gambar_level(self):
        for n in range(1, data.JUMLAH_LEVEL + 1):
            x, y = data.posisi_level(n)
            if n <= self.level_terbuka:
                self.pasang_tombol((f"level{n}", data.file_terbuka(n), x, y,
                                    data.LEVEL_W, data.LEVEL_H, f"mulai_level_{n}"))
            else:
                self.taruh(data.FILE_SEGEL, x, y, data.LEVEL_W, data.LEVEL_H)

    # ================= animasi + suara tombol =================
    def saat_masuk(self, event, item):
        t = self.tombol.get(item)
        if t:
            self.canvas.config(cursor="hand2")
            self.canvas.itemconfig(item, image=t["hover"])

    def saat_keluar(self, event, item):
        t = self.tombol.get(item)
        if t and self.sedang_tekan != item:
            self.canvas.config(cursor="")
            self.canvas.itemconfig(item, image=t["normal"])

    def saat_tekan(self, event, item):
        t = self.tombol.get(item)
        if t:
            self.sedang_tekan = item
            if t["klik"]:
                self.suara.klik()
            self.canvas.itemconfig(item, image=t["tekan"])

    def saat_lepas(self, event, item):
        t = self.tombol.get(item)
        if not t or self.sedang_tekan != item:
            return
        self.sedang_tekan = None
        x1, y1, x2, y2 = t["kotak"]
        if x1 <= event.x <= x2 and y1 <= event.y <= y2:
            self.canvas.itemconfig(item, image=t["hover"])
            self.root.after(data.JEDA_PINDAH, lambda: self.jalankan(t["tujuan"]))
        else:
            self.canvas.config(cursor="")
            self.canvas.itemconfig(item, image=t["normal"])