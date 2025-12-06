# ===============================
# Program: Dasar-Dasar Python
# Dibuat oleh: M Keyza Alfarizzi
# ===============================

# 1. OUTPUT DASAR
print("Halo, selamat datang di kelas Dasar Pemrograman Python!")  # Menampilkan teks ke layar

# 2. VARIABEL DAN TIPE DATA
nama = "Keyza"      # Tipe data string (teks)
umur = 18           # Tipe data integer (bilangan bulat)
tinggi = 175.5      # Tipe data float (bilangan desimal)
is_student = True   # Tipe data boolean (True/False)

print("\nData Siswa:")
print("Nama:", nama)
print("Umur:", umur)
print("Tinggi:", tinggi)
print("Status Siswa:", is_student)

# 3. OPERATOR MATEMATIKA
a = 10
b = 3
print("\nHasil Operasi Matematika:")
print("Penjumlahan:", a + b)
print("Pengurangan:", a - b)
print("Perkalian:", a * b)
print("Pembagian:", a / b)
print("Sisa Bagi:", a % b)

# 4. STRUKTUR KONDISI
print("\nPengecekan Umur:")
if umur >= 18:
    print("Kamu sudah dewasa.")
else:
    print("Kamu masih di bawah umur.")

# 5. PERULANGAN FOR
print("\nPerulangan For:")
for i in range(1, 6):  # range(1,6) menghasilkan angka 1 sampai 5
    print("Perulangan ke-", i)

# 6. PERULANGAN WHILE
print("\nPerulangan While:")
x = 0
while x < 5:
    print("Nilai x:", x)
    x += 1  # Menambah nilai x setiap loop

# 7. FUNGSI (FUNCTION)
# Fungsi adalah blok kode yang bisa dipanggil berulang kali
def sapa_pengguna(nama_pengguna):
    """
    Fungsi ini digunakan untuk menampilkan sapaan kepada pengguna.
    Parameter:
        nama_pengguna (str): nama orang yang akan disapa
    """
    print("Halo", nama_pengguna, "! Selamat belajar Python!")

# Memanggil fungsi
print("\nPemanggilan Fungsi:")
sapa_pengguna("Keyza")
sapa_pengguna("Siti")

# 8. DAFTAR (LIST)
buah = ["apel", "jeruk", "mangga"]
print("\nData List Buah:", buah)
buah.append("pisang")  # Menambah data ke dalam list
print("Setelah ditambah:", buah)

# 9. DICTIONARY
murid = {
    "nama": "Keyza",
    "kelas": "Pelatihan Nasional #3",
    "nilai": 90
}
print("\nData Dictionary:")
print("Nama:", murid["nama"])
print("Kelas:", murid["kelas"])
print("Nilai:", murid["nilai"])

# 10. INPUT DARI PENGGUNA
# (Baris ini bisa diaktifkan saat praktik interaktif)
# nama_input = input("\nMasukkan nama Anda: ")
# print("Halo", nama_input, "selamat datang di Python!")

# ===============================
# Akhir Program
# ===============================

