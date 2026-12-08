# Belajar Dasar Operator
# ----- CATATAN -----
""" 
    jika dalam penulisan suatu integer kita menambahkan "_"
    maka output yang dihasilkan akan secara otomatis
    meng-FORMAT tiap berapa digit angka simbol titik muncul
"""
print("========== MACAM-MACAM IMPLEMENTASI OPERATOR PYTHON ==========")
print("----- Menghitung Volume Segitiga -----")

str_panjang = input( "    Masukkan nilai panjang : " )
str_lebar   = input( "    Masukkan nilai lebar   : " )
str_tinggi  = input( "    Masukkan nilai tinggi  : " )

panjang = float(str_panjang)
lebar   = float(str_lebar)
tinggi  = float(str_tinggi)

volume = panjang * lebar * tinggi

print(f"Hasil perhitungan luas segitiga anda adalah: {volume}")
print("Apakah jawaban ini membantu?")



# ---------- MULTIPLE ASSIGNMENT ----------
#   bisa juga ditulis seperti ini jika nilai teta:
#   assignment dengan beberapa variabels sekaligus
pnjng, lbr, tngg = 12, 3, 2

vol = pnjng * lbr * tngg

print(volume)
# ------------------------------------------



# ---------- UNARY PLUS AND MINUS ----------
suhu          = 32
suhu_negatif  = -suhu # menghasilkan nilai negatif dari suhu

print(suhu)
print(suhu_negatif)
print(+suhu)

# ----

bayar = -50000
admin = 2500

total_bayar = bayar - admin

print(total_bayar)
# ------------------------------------------



# ---------- AUGMENTED ASSIGNMENT ----------
total_belanja = 0

total_belanja += 15_000
total_belanja += 15_000
total_belanja += 15_000

print(f"Total belanja: Rp.{total_belanja:,.2f}")

# ----

saldo_anda = 200_000

saldo_anda -= 30_000
print(saldo_anda)

saldo_anda *= 2
print(saldo_anda)

saldo_anda /= 4
print(saldo_anda)

# ----

detik = 243

detik //= 60 # OPERATOR //: menampilkan hasil pembagian yang dibulatkan
print(detik)

detik = 243

detik %= 60 # OPERATOR %: menampilkan sisa dari pembagian
print(detik)