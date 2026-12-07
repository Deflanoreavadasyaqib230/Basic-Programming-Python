# Belajar Dasar Operator

print("========== MACAM-MACAM IMPLEMENTASI OPERATOR PYTHON ==========")
print("----- Menghitung Volume Segitiga -----")

str_panjang = input( "    Masukkan nilai panjang : " )
str_lebar   = input( "    Masukkan nilai lebar   : " )
str_tinggi  = input( "    Masukkan nilai tinggi  : " )

panjang = float(str_panjang)
lebar   = float(str_lebar)
tinggi  = float(str_tinggi)

volume = panjang * lebar * tinggi

print("Hasil perhitungan luas segitiga anda adalah: ")
print(f"{volume}. Apakah jawaban ini membantu?")

# ---------- MULTIPLE ASSIGNMENT ----------
#   bisa juga ditulis seperti ini jika nilai teta:
#   assignment dengan beberapa variabels sekaligus
pnjng, lbr, tngg = 12, 3, 2

vol = pnjng * lbr * tngg

print(volume)
# ------------------------------------------

# ---------- UNARY PLUS AND MINUS ----------
suhu          = 32
suhu_negatif  = -suhu

print(suhu)
print(suhu_negatif)
print(+suhu)