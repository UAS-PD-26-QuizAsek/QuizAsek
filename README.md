# QuizAsek

Aplikasi kuis desktop berbasis Python (Tkinter) dengan antarmuka yang dirancang di Figma. Dilengkapi efek suara dan penyimpanan progres pengerjaan.

## Fitur
- Menu kuis dengan beberapa level
- Soal pilihan ganda dengan umpan balik benar/salah
- Efek suara klik, jawaban benar, dan jawaban salah
- Progres tersimpan, sehingga kuis bisa dilanjutkan
- Pop-up konfirmasi keluar, halaman tentang, dan profil

## Teknologi
- Python 3.x
- Tkinter (GUI)
- Pillow (pengolahan gambar)
- Pygame mixer (suara)

## Instalasi
```bash
git clone https://github.com/[username]/QuizAsek.git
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
├── main.py        # GUI utama dan alur halaman
├── app.py         # kerangka aplikasi
├── kuis.py        # logika kuis
├── soal.py        # bank soal
├── data.py        # data aplikasi
├── progres.py     # simpan dan muat progres
├── suara.py       # sistem suara
├── gambar.py      # pemuat aset gambar
├── gambar/        # aset gambar hasil desain Figma
├── font/          # font Poppins
└── suara/         # klik.mpeg, benar.mpeg, salah.mpeg
```

## Kelompok
| Nama | NIM | Bagian |
|------|-----|--------|
| Rully Mahfud Masdhuki |26031554105 | Source Code Aplikasi & UI/UX design |
| [Nama 2] | [NIM] | Laporan Akhir Proyek |
| [Nama 3] | [NIM] | UI/UX Aplikasi |

Dosen pengampu: [Nama dosen beserta gelarnya]
