import json
import os

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "progres.json")


def muat():
    """Level tertinggi yang terbuka. Awal = 1."""
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return max(1, int(json.load(f).get("level_terbuka", 1)))
    except (OSError, ValueError, TypeError, AttributeError):
        return 1


def simpan(level):
    try:
        sementara = FILE + ".tmp"
        with open(sementara, "w", encoding="utf-8") as f:
            json.dump({"level_terbuka": level}, f)
        os.replace(sementara, FILE)
    except OSError as e:
        print("Progres tidak tersimpan:", e)


def buka_sampai(level, batas=21):

    sekarang = muat()
    baru = min(level, batas)
    if baru > sekarang:
        simpan(baru)
        return baru
    return sekarang


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        angka = 1 if sys.argv[1] == "reset" else int(sys.argv[1])
        simpan(max(1, min(21, angka)))
    print("Level terbuka sekarang: 1 sampai", muat())