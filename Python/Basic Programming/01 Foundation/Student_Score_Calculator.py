"""
===== STUDENT SCORE CALCULATOR =====
Program penghitung IP per semester dan IPK mahasiswa.

Alur:
    1. Input nilai angka (0-100) tiap mata kuliah
    2. Konversi nilai angka -> nilai huruf
    3. Konversi nilai huruf -> bobot
    4. IP semester = sum(bobot x SKS) / sum(SKS) dalam satu semester
    5. IPK         = sum(bobot x SKS) / sum(SKS) seluruh matkul yang ditempuh

PENTING: Nilai SKS, batas huruf, dan bobot di bawah adalah PLACEHOLDER.
Sesuaikan dengan Buku Pedoman Akademik dan kurikulum resmi kampus.
"""

from typing import NamedTuple


# ============================================================
# 1. DATA (satu-satunya sumber kebenaran untuk daftar matkul)
# ============================================================
class MataKuliah(NamedTuple):
    nama: str
    sks: int


class HasilMatkul(NamedTuple):
    nama: str
    sks: int
    nilai: float
    huruf: str
    bobot: float


# SKS di bawah adalah PLACEHOLDER -> ganti sesuai kurikulum resmi
KURIKULUM: dict[int, list[MataKuliah]] = {
    1: [
        MataKuliah("Basic Programming", 4),
        MataKuliah("Calculus", 3),
        MataKuliah("Physics", 3),
        MataKuliah("Dasar Komputasi", 2),
        MataKuliah("English", 2),
    ],
    2: [
        MataKuliah("Data Structure and Algorithm", 4),
        MataKuliah("Computer Organization and Architecture", 3),
        MataKuliah("Human-Computer Interaction", 3),
        MataKuliah("Matrices and Vector Spaces", 3),
        MataKuliah("Discrete Mathematics", 3),
    ],
    3: [
        MataKuliah("Probability and Statistics", 3),
        MataKuliah("Database", 3),
        MataKuliah("Informatics Logic", 3),
        MataKuliah("Web Programming", 3),
        MataKuliah("Software Engineering", 3),
        MataKuliah("Operating System", 3),
    ],
    4: [
        MataKuliah("Automata and Language Theory", 3),
        MataKuliah("Object-Oriented Programming", 3),
        MataKuliah("Advanced Web Programming", 3),
        MataKuliah("Computer Networks", 3),
        MataKuliah("Database System", 3),
        MataKuliah("Machine Learning", 3),
        MataKuliah("Digital Logic Circuit", 2),
    ],
    5: [
        MataKuliah("Artificial Intelligence", 3),
        MataKuliah("Cryptography", 3),
        MataKuliah("Data Mining", 3),
        MataKuliah("Distributed System", 3),
        MataKuliah("Project Management", 2),
        MataKuliah("Information System", 3),
        MataKuliah("Technopreneurship", 2),
    ],
    6: [
        MataKuliah("Embedded System", 3),
        MataKuliah("Numerical Computing", 3),
        MataKuliah("Object-Oriented Analysis and Design", 3),
        MataKuliah("Software Requirement Engineering", 3),
        MataKuliah("Mobile Development", 3),
        MataKuliah("Cloud Computing", 3),
        MataKuliah("System and Cyber Security", 3),
    ],
    7: [
        MataKuliah("Research Methodology", 2),
        MataKuliah("Frontend Development", 3),
        MataKuliah("Backend Development", 3),
        MataKuliah("Professional Ethics", 2),
        MataKuliah("Network Management", 3),
        MataKuliah("Digital Forensics", 3),
        MataKuliah("Internship", 4),
    ],
    8: [
        MataKuliah("Job Guidance and Thesis", 6),
    ],
}

# Batas bawah tiap huruf, WAJIB urut menurun -> PLACEHOLDER, verifikasi ke pedoman akademik
BATAS_HURUF: list[tuple[float, str]] = [
    (85, "A"), (80, "AB"), (75, "B"), (70, "BC"), (65, "C"),
    (60, "CD"), (55, "D"), (50, "DE"), (0, "E"),
]

# Bobot huruf -> PLACEHOLDER, verifikasi ke pedoman akademik
BOBOT_HURUF: dict[str, float] = {
    "A": 4.0, "AB": 3.5, "B": 3.0, "BC": 2.5, "C": 2.0,
    "CD": 1.5, "D": 1.0, "DE": 0.5, "E": 0.0,
}

NILAI_MIN, NILAI_MAX = 0.0, 100.0


# ============================================================
# 2. INPUT DENGAN VALIDASI
# ============================================================
def input_angka(prompt: str, minimum: float, maksimum: float, tipe=float):
    """Meminta input berulang sampai tipe dan range-nya valid (CWE-20)."""
    while True:
        teks = input(prompt).strip().replace(",", ".")  # terima '85,5'
        try:
            angka = tipe(teks)
        except ValueError:
            print(f"   [!] Input '{teks}' bukan angka yang valid. Ulangi.")
            continue
        # NaN dan inf otomatis gagal di perbandingan ini
        if not (minimum <= angka <= maksimum):
            print(f"   [!] Harus di antara {minimum} dan {maksimum}. Ulangi.")
            continue
        return angka


# ============================================================
# 3. LOGIKA PERHITUNGAN (fungsi murni, mudah diuji)
# ============================================================
def nilai_ke_huruf(nilai: float) -> str:
    if not (NILAI_MIN <= nilai <= NILAI_MAX):
        raise ValueError(f"Nilai di luar range {NILAI_MIN}-{NILAI_MAX}: {nilai}")
    for batas_bawah, huruf in BATAS_HURUF:
        if nilai >= batas_bawah:
            return huruf
    raise RuntimeError("BATAS_HURUF tidak mencakup 0")  # tidak terjadi jika data benar


def hitung_ip(daftar: list[HasilMatkul]) -> float:
    """Rata-rata berbobot SKS. Dipakai untuk IP semester DAN IPK."""
    total_sks = sum(m.sks for m in daftar)
    if total_sks == 0:
        return 0.0
    return sum(m.bobot * m.sks for m in daftar) / total_sks


def proses_matkul(matkul: MataKuliah, nilai: float) -> HasilMatkul:
    huruf = nilai_ke_huruf(nilai)
    return HasilMatkul(matkul.nama, matkul.sks, nilai, huruf, BOBOT_HURUF[huruf])


# ============================================================
# 4. TAMPILAN
# ============================================================
GARIS = "=" * 72


def tampilkan_kurikulum() -> None:
    print(GARIS)
    print("PROGRAM PENGHITUNG IP & IPK MAHASISWA".center(72))
    print(GARIS)
    for semester, daftar in KURIKULUM.items():
        print(f"  Semester {semester}")
        for mk in daftar:
            print(f"     - {mk.nama:<45} {mk.sks} SKS")
    print(GARIS)


def tampilkan_khs(semester: int, hasil: list[HasilMatkul]) -> None:
    print(f"\n  --- KHS Semester {semester} ---")
    print(f"  {'Mata Kuliah':<42}{'SKS':>4}{'Nilai':>8}{'Huruf':>7}{'Bobot':>7}")
    for m in hasil:
        print(f"  {m.nama:<42}{m.sks:>4}{m.nilai:>8.2f}{m.huruf:>7}{m.bobot:>7.2f}")
    total_sks = sum(m.sks for m in hasil)
    print(f"  Total SKS: {total_sks} | IP Semester {semester}: {hitung_ip(hasil):.2f}")


# ============================================================
# 5. PROGRAM UTAMA
# ============================================================
def main() -> None:
    tampilkan_kurikulum()
    semester_akhir = input_angka(
        f"Sudah menempuh sampai semester berapa? (1-{max(KURIKULUM)}): ",
        1, max(KURIKULUM), int,
    )

    semua_hasil: list[HasilMatkul] = []
    for semester in range(1, semester_akhir + 1):
        print(f"\n{GARIS}\n  INPUT NILAI SEMESTER {semester}\n{GARIS}")
        hasil_semester = [
            proses_matkul(mk, input_angka(f"  Nilai {mk.nama:<42}: ", NILAI_MIN, NILAI_MAX))
            for mk in KURIKULUM[semester]
        ]
        tampilkan_khs(semester, hasil_semester)
        semua_hasil.extend(hasil_semester)

    # IPK dihitung dari SELURUH matkul, BUKAN rata-rata IP semester
    print(f"\n{GARIS}")
    print(f"  Total SKS ditempuh : {sum(m.sks for m in semua_hasil)}")
    print(f"  IPK                : {hitung_ip(semua_hasil):.2f}")
    print(GARIS)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram dihentikan oleh pengguna.")