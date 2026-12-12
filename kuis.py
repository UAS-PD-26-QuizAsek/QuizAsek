import soal as bank


class Kuis:
    def __init__(self):
        self.reset()

    def reset(self):
        self.level = 0
        self.daftar = []
        self.nomor = 0
        self.benar = 0
        self.salah = 0
        self.waktu_total = 0
        self.dipilih = None
        self.sudah_dijawab = False

    # ---------- mulai ----------
    def tersedia(self, level):
        return bool(bank.SOAL.get(level))

    def mulai(self, level):

        if not self.tersedia(level):
            return False
        self.reset()
        self.level = level
        self.daftar = list(bank.SOAL[level])
        return True

    # ---------- info ----------
    @property
    def jumlah(self):
        return len(self.daftar)

    @property
    def soal_sekarang(self):
        return self.daftar[self.nomor]

    @property
    def persen(self):
        return round(self.benar / self.jumlah * 100) if self.jumlah else 0

    # ---------- aksi ----------
    def jawab(self, indeks, terpakai=0):

        if self.sudah_dijawab or not self.daftar:
            return None
        self.dipilih = indeks
        self.sudah_dijawab = True
        self.waktu_total += terpakai
        benar = indeks == self.soal_sekarang["kunci"]
        if benar:
            self.benar += 1
        else:
            self.salah += 1
        return benar

    def waktu_habis(self, terpakai):

        if self.sudah_dijawab or not self.daftar:
            return False
        self.dipilih = None
        self.sudah_dijawab = True
        self.salah += 1
        self.waktu_total += terpakai
        return True

    def lanjut(self):
        
        if not self.sudah_dijawab:
            return None
        if self.nomor + 1 < self.jumlah:
            self.nomor += 1
            self.dipilih = None
            self.sudah_dijawab = False
            return True
        return False