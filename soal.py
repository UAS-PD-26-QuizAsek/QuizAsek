# file sistem soal,Untuk ketersedian soal baru 2 
SOAL = {
    1: [
        {
            "soal": "Utuk memajukan suatu bangsa harus diawali dengan mencerdaskan intelektual generasi muda maka anak indonesia harus menjadi generasi yang...",
            "pilihan": ["Cemas", "Pintar","Kenyang", "Pindah kewarganegaran"],
            "kunci": 1
        },
        {
            "soal": "Pemangku kebijakan mempunyai hak untuk ",
            "pilihan": ["Ngata ngatain pakar", "Membuat rakyat geram", "Membuat peraturan", "Memblokir konten kritik"],
            "kunci": 2
        },
        {
            "soal": "Salah satu upaya dalam melestarikan flora fauna di Indonesia adalah....",
            "pilihan": ["Menjaga habitat aslinya", "Memindahkan taman nasional", "Buka tambang", "Menjaga harta dan bisnis keluarga"],
            "kunci": 0
        },
        {
            "soal": "Suara yang tidak bisa didengar oleh manusi disebut",
            "pilihan": ["Upah guru honorer", "Ultrasonik", "Rakyat kecil", "Aksi kamisan"],
            "kunci": 1
        },
        {
            "soal": "Salah satu upaya dalam memberantas kemiskinan di suatu negara adalah dengan",
            "pilihan": ["Menurunkan grafik kemiskinan", "Membuat laporan palsu", "Meningkatkan kualitas pendidikan", "naikin pajak"],
            "kunci": 2
        }
    ],

    2: [
        {
            "soal": "Orang yang mempunya hati yang mantap dan kepercayaan diri yang besar dalam menghadapi bahaya disebut...",
            "pilihan": ["Aktivis", "Berantemin buzzer", "Berani", "Bertarung dengan naga"],
            "kunci": 2
        },
        {
            "soal": "Ketika kita memesan tempat layanan atau fasilitas sebelum waktu penggunaanya agar ketersedianya terjamin biasanya kita harus",
            "pilihan": ["Propaganda", "Reservasi", "Relokasi satwa", "Bakar tempatnya"],
            "kunci": 1
        },
        {
            "soal": "Pemberian secara sukarela dalam bentu uang,barang atau jasa disebut ?",
            "pilihan": ["Nyogok", "Danantara", "Donasi", "Doktrin politisi"],
            "kunci": 2
        },
        {
            "soal": "Dalam kondisi tertekan dan ternacam kita harus bisa ",
            "pilihan": ["Bela diri", "Ngeblokir rekening aktivis", "Mempercepat pemilu", "Bela yang ngasih duit"],
            "kunci": 0
        },
        {
            "soal": "Salah satu cara mengurangi angka korupsi adalah",
            "pilihan": ["Menurunkan bendera greenpeace", "menjaga kekompakan", "melakukan trasnfer oposisi", "melakukan transparasnsi"],
            "kunci": 3
        }
    ],

}


def periksa():

    masalah = []
    for level, daftar in SOAL.items():
        if len(daftar) != 5:
            masalah.append(f"level {level}: jumlah soal {len(daftar)}, seharusnya 5")
        for n, s in enumerate(daftar, 1):
            if not s.get("soal"):
                masalah.append(f"level {level} soal {n}: teks soal kosong")
            if len(s.get("pilihan", [])) != 4:
                masalah.append(f"level {level} soal {n}: harus tepat 4 pilihan")
            if s.get("kunci") not in (0, 1, 2, 3):
                masalah.append(f"level {level} soal {n}: kunci harus 0, 1, 2, atau 3")
    return masalah


if __name__ == "__main__":
    hasil = periksa()
    print("\n".join(hasil) if hasil else f"Soal aman: {len(SOAL)} level terisi.")
