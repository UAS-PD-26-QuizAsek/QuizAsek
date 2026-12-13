# QuizAsek

**QuizAsek** adalah aplikasi kuis desktop interaktif berbasis Python. Antarmukanya dirancang di Figma (10 halaman, kanvas 1920x1080) dan diimplementasikan menggunakan Tkinter, Pillow, dan Pygame. Pengguna menjawab soal pilihan ganda dengan batas waktu, memperoleh umpan balik visual dan suara secara langsung, serta membuka level berikutnya secara bertahap sesuai progres yang tersimpan.

## Fitur Utama

- **Sistem level bertahap**: terdapat 21 level pada kategori Pengetahuan Umum. Level berikutnya terbuka setelah level sebelumnya diselesaikan, sedangkan level yang belum terbuka ditampilkan dalam keadaan terkunci.
- **Kuis dengan batas waktu**: setiap soal memiliki waktu pengerjaan 7 detik. Jika waktu habis, jawaban dinilai salah dan kuis berlanjut ke soal berikutnya.
- **Umpan balik instan**: jawaban benar dan salah ditandai secara visual dan disertai efek suara.
- **Halaman hasil**: menampilkan jumlah jawaban benar dan salah, total waktu, serta lingkaran persentase yang terisi sesuai nilai. Pengguna dapat mengulangi level, melanjutkan ke level berikutnya, atau kembali ke menu.
- **Penyimpanan progres otomatis**: level yang telah terbuka disimpan ke berkas `progres.json`, sehingga kemajuan tetap ada saat aplikasi dibuka kembali.
- **Konfirmasi keluar**: pop-up muncul saat pengguna meninggalkan kuis yang sedang berjalan agar progres pengerjaan tidak hilang tanpa disengaja.
- **Antarmuka responsif**: ukuran jendela dapat diubah, dan seluruh elemen desain menyesuaikan skala secara proporsional.
- **Efek interaksi tombol**: tombol memberikan respons visual saat disorot dan ditekan (hover dan press).
- **Penanganan kegagalan yang aman**: jika perangkat audio tidak tersedia, aplikasi tetap berjalan tanpa suara.

## Alur Penggunaan

1. **Selamat datang**: pengguna masuk ke aplikasi.
2. **Beranda dan menu kuis**: navigasi melalui bilah samping (Beranda, Menu Kuis, Tentang, Keluar, Profil).
3. **Pilih kategori**: kategori *Umum* tersedia, sedangkan kategori *Tidak Umum* dan *Sangat Tidak Umum* masih ditandai "segera hadir".
4. **Pilih level**: hanya level yang sudah terbuka yang dapat dikerjakan.
5. **Kerjakan soal**: jawab sebelum waktu habis, lalu lanjut ke soal berikutnya.
6. **Lihat hasil**: tinjau skor, lalu ulangi, lanjut, atau kembali ke menu.

## Arsitektur Sistem

Kode dipisahkan berdasarkan tanggung jawab agar mudah dipelihara dan dikembangkan:

| Berkas | Peran |
|--------|-------|
| `main.py` | Titik masuk aplikasi |
| `app.py` | Antarmuka grafis: pengelolaan halaman, tombol, animasi, timer, dan navigasi |
| `kuis.py` | Logika kuis: penilaian jawaban, penghitungan skor, persentase, dan waktu |
| `soal.py` | Bank soal per level (soal, pilihan jawaban, dan kunci) |
| `data.py` | Konfigurasi terpusat: ukuran jendela, daftar halaman, koordinat tombol, dan pengaturan kuis |
| `progres.py` | Pembacaan dan penyimpanan level yang terbuka (penulisan atomik ke `progres.json`) |
| `suara.py` | Pengelolaan efek suara (klik, benar, salah) |
| `gambar.py` | Pemrosesan gambar: skala, kecerahan, dan lingkaran persentase |

Logika kuis (`kuis.py`) sengaja dipisahkan dari antarmuka (`app.py`), sehingga aturan penilaian dapat diuji dan diubah tanpa menyentuh kode tampilan.

## Persyaratan

- **Python 3.9 atau lebih baru** (diuji pada Python 3.12.10)
- **Sistem operasi Windows**: font Poppins dimuat otomatis hanya di Windows. Pada sistem operasi lain, pasang font pada folder `font/` secara manual.
- Pustaka pihak ketiga:
  - [Pillow](https://pypi.org/project/pillow/): pengolahan gambar
  - [Pygame](https://pypi.org/project/pygame/): pemutaran suara

Tkinter sudah termasuk dalam instalasi Python standar di Windows.

## Instalasi

```bash
git clone https://github.com/UAS-PD-26-QuizAsek/QuizAsek.git
cd QuizAsek
pip install -r requirements.txt
```

## Cara Menjalankan

```bash
python main.py
```

## Struktur Proyek

```
QuizAsek/
├── main.py          # titik masuk aplikasi
├── app.py           # GUI utama: halaman, tombol, timer, navigasi
├── kuis.py          # logika kuis dan penilaian
├── soal.py          # bank soal per level
├── data.py          # konfigurasi halaman, koordinat, dan pengaturan
├── progres.py       # simpan dan muat progres (progres.json)
├── suara.py         # efek suara
├── gambar.py        # pemrosesan gambar
├── gambar/          # aset visual hasil desain Figma
├── font/            # font Poppins
├── suara/           # klik.mpeg, benar.mpeg, salah.mpeg
└── requirements.txt # daftar dependensi
```

## Menambah Soal

Seluruh soal berada di `soal.py` dengan format berikut. Nilai `kunci` adalah indeks jawaban benar, dimulai dari 0.

```python
SOAL = {
    1: [
        {
            "soal": "Teks pertanyaan",
            "pilihan": ["Pilihan A", "Pilihan B", "Pilihan C", "Pilihan D"],
            "kunci": 1   # Pilihan B
        },
    ],
}
```

Setiap level baru yang ditambahkan ke `SOAL` otomatis dapat dimainkan.

## Mengatur Ulang Progres

Hapus berkas `progres.json`, atau jalankan:

```bash
python progres.py reset
```

## Status Pengembangan

- Kategori **Pengetahuan Umum**: tersedia (level 1 dan 2 sudah berisi soal, level lainnya disiapkan untuk pengembangan berikutnya)
- Kategori **Tidak Umum** dan **Sangat Tidak Umum**: dalam rencana pengembangan

## Kelompok

| Nama | NIM | Bagian |
|------|-----|--------|
| Natasya Irdina Dealisa Amiera | 26031554005 | Source Code Aplikasi, Laporan Akhir Proyek |
| Rully Mahfud Masdhuki | 26031554105 | Source Code Aplikasi, UI/UX Aplikasi |

Dosen pengampu: Sabrina Amelialevi, S.Kom., M.Kom
