import os
import pygame

FOLDER = os.path.dirname(os.path.abspath(__file__))
FOLDER_SUARA = os.path.join(FOLDER, "suara")

FILE_KLIK = "klik.mpeg"
FILE_BENAR = "benar.mpeg"
FILE_SALAH = "salah.mpeg"
VOLUME = 0.7


class SistemSuara:
    def __init__(self):
        self.tersedia = False
        self._klik = self._benar = self._salah = None
        try:
            pygame.mixer.pre_init(44100, -16, 2, 512)
            pygame.mixer.init()
            self.tersedia = True
        except pygame.error as e:
            print("Audio tidak tersedia:", e)
            return
        self._klik = self._muat(FILE_KLIK)
        self._benar = self._muat(FILE_BENAR)
        self._salah = self._muat(FILE_SALAH)

    def _muat(self, file):
        try:
            s = pygame.mixer.Sound(os.path.join(FOLDER_SUARA, file))
            s.set_volume(VOLUME)
            return s
        except (pygame.error, FileNotFoundError):
            print("Suara tidak dimuat:", file)
            return None

    def klik(self):
        if self._klik:
            self._klik.play()

    def benar(self):
        if self._benar:
            self._benar.play()

    def salah(self):
        if self._salah:
            self._salah.play()