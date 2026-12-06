# ------------ CONTOH PROGRAM 1 DYNAMIC TYPING -------------
umur = 25
print(umur)
print(type(umur))

umur2 = "dua puluh lima"
print(umur2)
print(type(umur2))



# ------------ CONTOH PROGRAM 2 MULTIPLE ASSIGNMENT -------------
# memberikan nilai yang sama ke beberapa variabel secara bersamaan
x = y = z = 0

# memberikan nilai yang berbeda dalam satu baris (tuple unpacking)
nama, usia, status = "Aloy", 22, True
print(nama, usia, status)



# ------------ CONTOH PROGRAM 3 TIPE DATA NUMERIK: INT DAN FLOAT -------------
jumlah_mhs = 150
rata2_nilai = 89.5
nil_pembagi = 4

# Pembagian Sejati (True Division) - Seolalu menghasilkan float
hasil_bagi = jumlah_mhs / nil_pembagi
print(
    f"hasil bagi: {hasil_bagi} (Tipe: {type(hasil_bagi)})."
    )

# Pembagian Bulat (Floor Division) - Membuang sisa desimal
hasil_bagi_bulat = jumlah_mhs // nil_pembagi
print(
    f"hasil bagi bulat: {hasil_bagi_bulat} (Tipe: {type(hasil_bagi_bulat)})."
    )

# Python INT tidak memiliki batas ukuran (arbitrary-precicision)
angka_besar = 10 ** 100 # 10 pangkat 100
print(angka_besar)



# ----- CATATAN -----
# Type(), digunakan untuk mengetahui tipe data dari objek atau nilai yang dirujuk oleh variabel



# ------------ CONTOH PROGRAM 4 TIPE DATA: STRING (STR) ------------
n_depan = input("Nama Depan: ")
n_belakang = input("Nama Belakang: ")

# String bersifat immutable (tidak bisa diubah isinya secaraa langsung di memori)
# Menggabungkan string (Concatenation)

n_lengkap = n_depan + " " + n_belakang
print(n_lengkap)

# Replikasi string menggunakan operator perkalian
garis_pemisah = "-" * 20
print(garis_pemisah)



# ------------ CONTOH PROGRAM 5 TIPE DATA: BOOLEAN ------------
is_lulus = True
is_hadir = False

# Boolean di Python secara teknis adalah subclass dari integer
# True bernilai 1, false bernilai 0
print(is_lulus + 5)
print(is_hadir * 10)



# ------------ CONTOH PROGRAM 6 TIPE DATA: NONE ------------
nilai_ujian = None
if nilai_ujian is None:
    print("Mahasiswa belum mengikuti ujian")



# CONTOH PROGRAM 7 TYPE CONVERSION (CASTING)----- 
in_teks = "100"
in_angka_pecahan = "95.5"

# string ke integer
jml_barang = int(in_teks)
print(f"jumlah barang + 10 = {jml_barang + 10}")

# String ke float (jika langsung ke int akan error karena ada tanda titik)
nilai = float(in_angka_pecahan)
print(f"nilai: {nilai}")

# Integer/Float ke String
age = 20

# tanpa str(), baris di bawah ini akan memicu TypeError
# pesan = "Usian saya adalah " + str(age) " tahun."
# print(pesan)