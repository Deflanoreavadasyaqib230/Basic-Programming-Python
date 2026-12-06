"""
    Program utuk membuat struk belanja toko kopi.
    Menunjukkan penggunaan input, f-string dan formatting output
"""

# ---------- Section 1: Deskripsi Untuk Input ----------
print("========== SELAMAT DATANG DI KEDAI KOPIPULEH ===========")
print("Berikut menu yang tersedia: ")
print("     Makanan Berat/Ringan")
print("         1. Dorayaki 25k")
print("         2. Pastry 25k")
print("         3. Cheese Burger 25k")
print("         4. Sereal 25k")
print("     Minuman (Hanya Kopi)")
print("         1. Vanilla Latte 25k")
print("         2. Amricano/Sweet 25k")
print("         3. Creamy Latte 25k")

# ---------- Section 2: Pengumpulan Data (Input) -----------
print("Silahkan pilih menu yang akan anda pesan, dibawah ini..")
nama_pelanggan = input ("   Nama Pelanggan : ")
nama_produk = input("   Nama Produk    : ")
jumlah_beli = input("   Jumlah Beli    : ")

# ---------- Section 3: Pemrosesan Data Sementara


# ---------- Section 4: Output Laporan (f-string dan formatting) -----------
print() # untuk baris kosong
print(f"Nama    : {nama_pelanggan}")
print(f"Barang  : {nama_produk} ({jumlah_beli} cup)")
print(f"Total   : {jumlah_beli} x rp.25.0000,-")
print("------------------------------------------------")
print(f"Terima Kasih, {nama_pelanggan}! Silahkan tunggu pesanan anda.")

# ----- CATATAN -----
# untuk mengaktifkan virtual environment, ketik terminal: .\.venv\Scripts\Activate.ps1
# print() jika kosong biasanya digunakan untuk menciptakan baris kosong
"""
    f-string digunakan untuk menampilkan nilai hasil dari input menggunakan print.
    ditulis seperti pada contoh diatas, yang ada didalam kurung kurawal adalah nilai
    dari variabel yang diambil.
"""

# Contoh Penerapan Clean Code Pada Sesi Ini
# Kurang rapi jika terlalu panjang
pesan_panjang = f"Halo {nama_pelanggan}, pesanan {nama_produk} Anda sedang diproses dan akan segera diantar ke meja Anda."

# Rapi dan sesuai PEP 8
pesan_panjang = (
    f"Halo {nama_pelanggan}, pesanan {nama_produk} Anda "
    "sedang diproses dan akan segera diantar ke meja Anda."
)

# CATATAN TAMBAHAN
"""
    Pada Python, parameter sep=": " digunakan di dalam fungsi print() 
    untuk menentukan pemisah antar-item yang dicetak 
    (menggantikan spasi bawaan dengan tanda titik dua dan spasi).

    Cara Kerja sep pada print()
    Secara default, fungsi print() memisahkan setiap argumen menggunakan satu spasi 
    (sep=" "). Dengan menambahkan sep=": ", kamu mengubah pemisah tersebut.

    Python (Contoh Program):
        nama = "Budi"
        pesanan = "Kopi Susu"

    Tanpa sep (default menggunakan spasi)
        print("Pelanggan", nama)
    Output: Pelanggan Budi

    Menggunakan sep=": "
        print("Pelanggan", nama, sep=": ")
    Output: Pelanggan: Budi

Contoh Penggunaan dengan Banyak Item:
    Jika ada lebih dari dua argumen di dalam print(), 
    karakter pada sep akan disisipkan di antara semua item tersebut.

    Python (Contoh Program):
        print("Meja 5", "Kopi Susu", "Diproses", sep=" | ")
    Output: Meja 5 | Kopi Susu | Diproses
"""