# server_status_report.py
# Program ini menampilkan laporan status server fiktif ke terminal

print('--- LAPORAN STATUS SERVER HARIAN ---')
print('tanggal : 2026-12-23')
print('waktu   : 20:00:32 WIB')
print() #print() menampilkan laporan status server fiktif ke terminal (MENAMPILKAN OUTPUT)

print("[INFO] status CPU : normal (15% Usage)")
print("[INFO] status RAM : normal (4.3GB / 16GB)")
print("WARNING penyimpanan : hampir penuh (89% Usage)")
print()

print('Catatan Administrator: ')
print('segera lakukan permbersihan file log pada direktori /vaar/log/')
print('------------------------------------')

# ===== CATATAN =====
# print() umumnya digunakan untuk menampilkan output.
# dalam python menggunakan tanda kutip dua atau satu itu sama saja, selama pasangan kutipan sama.

""" 
    komentar digunakan untuk memberikan caatatan agar pembaca kode mengerti fungsi
    atau apa yang dikerjakan dari suatu bagian atau baris kode.
"""
# clean code: gunakan komentar untuk menjelaskan mengapa(WHY) sebuah kode ditulis bukan apa(WHAT).

# ===== CATATAN TAMBAHAN =====
# untuk membersihkan terminal agar tampilan kosong adalah menggunakan perintah "CLEAR".
# menambahkan spasi di awal baris pada bahasa pyhton bisa menyebabkan error.