# ==================== CLASS DATA ====================
class Mahasiswa:
    """Class untuk menyimpan data mahasiswa"""
    def __init__(self, nim, nama, tugas, uts, uas):
        self.nim = nim
        self.nama = nama
        self.tugas = tugas
        self.uts = uts
        self.uas = uas
        self.nilai_akhir = 0
        self.grade = ""