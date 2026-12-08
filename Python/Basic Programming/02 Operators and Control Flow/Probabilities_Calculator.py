# ===== KALKULATOR PROBABILITAS DASAR =====
    # Menggunakan rumus probabilitas dasar:
    # P(A u B) rumus gabungan
    # P(A n B) rumus irisaan
    # 1 - P(A u B) rumus komplemen

print("========== KALKULATOR PROBABILITAS DASAR ==========")
print("     Pilih Rumus: ")
print("         1. Gabungan 2 Kejadian"  )
print("         2. Irisan 2 Kejadian"    )
print("         3. Komplemen"            )
print("         4. Teorema Peluang"      )
print("         5. Teorema Bayes"        )
str_pilih_rumus = input("     Pilih Rumus (ketik antara 1-5): ")
print("===================================================")

print()

# ----- Konversi Nilai Inputan Opsi -----
opt = int(str_pilih_rumus)

if opt == 1:
    # ----- Pengambilan Data (Input) -----
    print("   Rumus Mencari Irisan Dari 2 Kejadian")
    str_ir_A = input("     Masukkan nilai A        (ex: 0.10): ")
    str_ir_B = input("     Masukkan nilai B        (ex: 0.10): ")
    str_ir_U = input("     Masukkan nilai Gabungan (ex: 0.10): ")

    print()
    
    # ----- Konversi Data Terinput -----
    nil_A = float(str_ir_A)
    nil_B = float(str_ir_B)
    nil_U = float(str_ir_U)

    # ----- Proses Perhituhngan Matematika -----
    hasil_irisan = nil_A + nil_B - nil_U
    hasil_mid    = nil_A + nil_B

    # ----- Output Hasil Perhitungan -----
    print("---------- Hasil dan Langkah ----------")
    print( "       P(A n B) = P(A) + P(B) - P(A u B)")
    print(f"       P(A n B) = {nil_A} + {nil_B} - {nil_U}")
    print(f"       P(A n B) = {hasil_mid:,.2f} - {nil_U}")
    print(f"       P(A n B) = {hasil_irisan:,.2f}")

elif opt == 2:
    # ----- Pengambilan Data (Input) -----
    print("   Rumus Mencari Gabungan Dari 2 Kejadian")
    str_gab_A = input("     Masukkan nilai A        (ex: 0.10): ")
    str_gab_B = input("     Masukkan nilai B        (ex: 0.10): ")
    str_gab_I = input("     Masukkan nilai Irisan   (ex: 0.10): ")

    print()

    # ----- Konversi Data Terinput -----
    nil_A = float(str_gab_A)
    nil_B = float(str_gab_B)
    nil_I = float(str_gab_I)

    # ----- Proses Perhitungan Matematika -----
    hasil_gabungan = nil_A + nil_B - nil_I
    hasil_mid = nil_A + nil_B

    # ----- Output Hasil Perhitungan -----
    print("---------- Hasil dan Langkah ----------")
    print( "       P(A n B) = P(A) + P(B) - P(A n B)")
    print(f"       P(A n B) = {nil_A} + {nil_B} - {nil_I}")
    print(f"       P(A n B) = {hasil_mid:,.2f} - {nil_I}")
    print(f"       P(A n B) = {hasil_gabungan:,.2f}")

elif opt == 3:
    # ----- Pengambilan Data (Input) -----
    print("   Rumus Mencari Komplemen Dari 2 Kejadian")
    str_gab_A = input("     Masukkan nilai A        (ex: 0.10): ")
    str_gab_B = input("     Masukkan nilai B        (ex: 0.10): ")

    print()
    
    # ----- Konversi Data Terinput -----
    nil_A = float(str_gab_A)
    nil_B = float(str_gab_B)

    # Deklarasi Nilai Komplemen
    nil_K = 1

    # ----- Proses Perhitungan Matematika -----
    cari_gabungan = nil_A + nil_B
    komplemen = nil_K - cari_gabungan
    hasil_mid = nil_A + nil_B

    # ----- Output Hasil Perhitungan -----
    print("---------- Hasil dan Langkah ----------")
    print( "       P(A n B) = P(A) + P(B) - P(A n B)")
    print(f"       P(A n B) = {nil_A} + {nil_B} - {nil_I}")
    print(f"       P(A n B) = {hasil_mid:,.2f} - {nil_I}")
    print(f"       P(A n B) = {hasil_gabungan:,.2f}")

else:
    print("Opsi yang anda pilih tidak valid.")