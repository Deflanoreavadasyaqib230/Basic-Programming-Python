# menampilkan beberapa nilai spasi (default)
print("Python","Java","Rust","PHP")

# Mengubah karakter pemisah (sep) default (spasi) menjadi " - "
print("Python","Java","Rust","PHP", sep = " - ")

# Secara default, print() menambahkan newline (\n) di akhir
print("Baris Pertama", end="")
print("Baris kedua (tapi dicetak di baris yang sama)")

nama_pengguna = input("Masukkan nama anda: ")
print("Halo", nama_pengguna)

bahasa = "Python"
versi = 3.15

# f-string dasar: letakkan huruf 'f' sebelym tanda kutip, dan kurung kurawal {} untuk variable
print(f"saya mempelajari {bahasa} versi {versi}.")

# f-string dapat mengevaluasi expression (perhitungan matematika) secara langsung
print(f"Tahun depan, versinya mungkin menjadi {versi + 0.01}.")