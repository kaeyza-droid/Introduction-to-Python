# =====================================
# PROGRAM PYTHON TINGKAT LANJUT
# =====================================

import math          # Modul untuk operasi matematika lanjutan
from datetime import datetime  # Modul untuk waktu dan tanggal

print("=== Program Python Tingkat Lanjut ===\n")

# 1. FUNCTION DENGAN RETURN VALUE
def hitung_luas_lingkaran(jari_jari):
    """
    Menghitung luas lingkaran dengan rumus πr²
    Parameter:
        jari_jari (float): jari-jari lingkaran
    Return:
        float: hasil luas lingkaran
    """
    luas = math.pi * (jari_jari ** 2)
    return luas

print("Luas lingkaran dengan jari-jari 7 adalah:", hitung_luas_lingkaran(7))

# 2. CLASS DAN OBJECT (OOP)
class Mahasiswa:
    """
    Class ini merepresentasikan data mahasiswa
    """
    def __init__(self, nama, nim, jurusan):
        # Constructor: dijalankan saat object dibuat
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

    def tampilkan_info(self):
        # Method untuk menampilkan data mahasiswa
        print(f"Nama: {self.nama}, NIM: {self.nim}, Jurusan: {self.jurusan}")

    def ubah_jurusan(self, jurusan_baru):
        self.jurusan = jurusan_baru
        print(f"Jurusan {self.nama} telah diubah menjadi {self.jurusan}")

# Membuat object
print("\n=== Contoh OOP ===")
mhs1 = Mahasiswa("Keyza", "2210456", "RPL")
mhs1.tampilkan_info()
mhs1.ubah_jurusan("Informatika")

# 3. LIST COMPREHENSION
print("\n=== List Comprehension ===")
angka = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Membuat list baru dengan kuadrat dari setiap angka genap
kuadrat_genap = [x**2 for x in angka if x % 2 == 0]
print("Kuadrat angka genap:", kuadrat_genap)

# 4. EXCEPTION HANDLING
print("\n=== Exception Handling ===")
try:
    angka1 = int(input("Masukkan angka pertama: "))
    angka2 = int(input("Masukkan angka kedua: "))
    hasil = angka1 / angka2
    print("Hasil pembagian:", hasil)
except ZeroDivisionError:
    print("Error: Tidak bisa membagi dengan nol!")
except ValueError:
    print("Error: Input harus berupa angka!")
finally:
    print("Program pembagian selesai.\n")

# 5. FILE HANDLING
print("=== File Handling ===")
try:
    with open("data_mahasiswa.txt", "w") as file:
        file.write("Nama: Keyza\n")
        file.write("Jurusan: RPL\n")
        file.write("Nilai: 95\n")
    print("Data berhasil disimpan ke file data_mahasiswa.txt")

    # Membaca isi file
    with open("data_mahasiswa.txt", "r") as file:
        print("\nIsi file:")
        print(file.read())

except Exception as e:
    print("Terjadi kesalahan:", e)

# 6. LAMBDA FUNCTION
print("\n=== Lambda Function ===")
# Lambda digunakan untuk membuat fungsi sederhana tanpa nama
kali = lambda a, b: a * b
print("Hasil perkalian 5 x 3 =", kali(5, 3))

# 7. MENGGUNAKAN MODUL DATETIME
print("\n=== Modul Datetime ===")
waktu_sekarang = datetime.now()
print("Waktu saat ini:", waktu_sekarang.strftime("%d-%m-%Y %H:%M:%S"))

# ===============================
# Akhir Program
# ===============================
