"""
    Program menghitung total tagihan berdasarkan input pengguna
    dengan penerapan type conversion, operasi matematika,
    dan formatting
"""

print("======= KALKULATOR TAGIHAN KEDAI =======")

# 1. Mengambil inputan (semua input awal bertipe string
nama_item = input(
    "Masukkan nama item         : "
    )
harga_satuan_teks = input(
    "Masukkan harga satuan (Rp) : "
    )
jumlah_beli_teks = input(
    "Masukkan jumlah beli       : "
)

# 2. Type Conversion (Casting)
# Mengubah string dari input() menjadi tipe numerik untuk perhitungan
# Catatan: kita menggunakan asumsi input valid untuk saat ini.
harga_satuan = float(harga_satuan_teks)
jumlah_beli = int(jumlah_beli_teks)

# 3. Pemrosesan Data (Operasi Matematika)
total_tagihan = harga_satuan * jumlah_beli
pajak = total_tagihan * 0.10 # asumsi pajak
total_bayar = total_tagihan - pajak

# 4. Output dengan f-string formatting
print("\n--- STRUK PEMBAYARAN ---")
print(f"Item     : {nama_item}")

# Formatting khusus di dalam f-string:
# :, memberikan separator ribuan (koma)
# .2f membatasi tampilan menjadi 2 angka di belakang koma
print(f"Qty        : {jumlah_beli} x Rp{harga_satuan:,.2f}")
print(f"Subtotal   : Rp{total_tagihan:,.2f}")
print(f"Pajak      : Rp{pajak:,.2f}")
print(f"Total      : Rp{total_bayar:,.2f}")
print("--------------------------------------------------")