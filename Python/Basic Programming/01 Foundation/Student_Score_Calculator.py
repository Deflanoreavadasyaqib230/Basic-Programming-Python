# ===== STUDENT SCORE CALCULATOR =====
# program untuk menghitung nilai akhir mahasiswa per-mata kuliah
# lengkap berdasarkan bobot nilai UTS, UAS dan Tugas
# lalu dikumulatif dari semua mata kuliah pada satu semester
# untuk sementara hanya sampai semester 3

# -----  Deksripsi Awal Program -----
print("============== PROGRAM PENGHITUNG NILAI AKHIR MAHASISWA ==============")
print("     Semester 1"                                               )
print("         - Basic Programming"                                  )
print("         - Calculus"                                           )
print("         - Physics"                                            )
print("         - Dasar Komputasi"                                    )
print("         - English"                                            )
print("     Semester 2"                                               )
print("         - Data Sturcture and Algorithm"                       )
print("         - Computer Architecture and Organization"             )
print("         - Human-Computer Interaction"                         )
print("         - Matrices and Vector Spaces"                         )
print("         - Discrete Mathematic"                                )
print("     Semester 3"                                               )
print("         - Probability and Statistic"                          )
print("         - Database"                                           )
print("         - Informatics Logic"                                  )
print("         - Web Programming"                                    )
print("         - Software Engineering"                               )
print("         - Operating System"                                   )
print("     Semester 4"                                               )
print("         - Automata and Language Theory"                       )
print("         - Object-Oriented Programming"                        )
print("         - Advanced Web Programming"                           )
print("         - Computer Networks"                                  )
print("         - Database System"                                    )
print("         - Machine Learning"                                   )
print("         - Digital Logic Circuit"                              )
print("     Semester 5"                                               )
print("         - Artificial Intelligence"                            )
print("         - Cryptogrhapy"                                       )
print("         - Data Mining"                                        )
print("         - Distributed System"                                 )
print("         - Project Management"                                 )
print("         - Information System"                                 )
print("         - Technopreneurship"                                  )
print("     Semester 6"                                               )
print("         - Embedded System"                                    )
print("         - Numerical Computing"                                )
print("         - Object-Oriented Analysis and Design"                )
print("         - Software Requirement Engineering"                   )
print("         - Mobile Development"                                 )
print("         - Cloud Computing"                                    )
print("         - Cyber Security"                                     )
print("     Semester 7"                                               )
print("         - Research Methodology"                               )
print("         - Frontend Development"                               )
print("         - Backend Development"                                )
print("         - Professional Ethics"                                )
print("         - Networks Management"                                )
print("         - Digital Forencis"                                   )
print("         - Internship"                                         )
print("     Semester 8"                                               )
print("         - Job Guidance and Thesis"                            )
print("======================================================================")



# ----- Pengumpulan Data Nilai Mata Kuliah(Input) -----
print("================== SILAHKAN INPUT NILAI SEMESTER 1-3 =================")
print("     Semester 1")
bpr = float(input("      Nilai Basic Programming                      : "))
phy = float(input("      Nilai Physics                                : "))
bcm = float(input("      Nilai Basic Computation                      : "))
cal = float(input("      Nilai Calculus                               : "))

print("     Semester 2")
dsa = float(input("      Nilai Data Structure and Algorithm           : "))
hci = float(input("      Nilai Human-Computer Interaction             : "))
mvs = float(input("      Nilai Matrices and Vector Spaces             : "))
coa = float(input("      Nilai Computer Organization and Architecture : "))
dis = float(input("      Nilai Discrete Mathematic                    : "))

print("     Semester 3")
prs = float(input("      Nilai Probability and Statistis              : "))
dbs = float(input("      Nilai Database                               : "))
inl = float(input("      Nilai Informatics Logic                      : "))
web = float(input("      Nilai Website Programming                    : "))
ops = float(input("      Nilai Operating System                       : "))

print("     Semester 4")
alt = float(input("      Nilai Automata and Language Theory           : "))
oop = float(input("      Nilai Object-Oriented Programming            : "))
awp = float(input("      Nilai Advanced Web Programming               : "))
dlc = float(input("      Nilai Digital Logic Circuit                  : "))
net = float(input("      Nilai Computer Networks                      : "))
mle = float(input("      Nilai Machine Learning                       : "))
dby = float(input("      Nilai Database System                        : "))

print("     Semester 5")
ain = float(input("      Nilai Artificial Intelligence                : "))
crp = float(input("      Nilai Cryptoghrapy                           : "))
dtm = float(input("      Nilai Data Mining                            : "))
dis = float(input("      Nilai Distributed System                     : "))
prm = float(input("      Nilai Project Manager                        : "))
ins = float(input("      Nilai Information System                     : "))
tec = float(input("      Nilai Technopreneurship                      : "))

print("     Semester 6")
emb = float(input("      Nilsi Embedded System                        : "))
num = float(input("      Nilai Numerical Computing                    : "))


# ----- Logika Perhitungan -----
# ----- Deklarasi Jumlah Mata Kuliah Per-Semester -----
jml_matkul_sem1 = 4
jml_matkul_sem2 = 5
jml_matkul_sem3 = 5
jml_matkul_sem4 = 7 
jml_matkul_sem5 = 7
jml_matkul_sem6 = 7

# ----- Operasi Matematika -----
rata2_sem1 = (bpr + phy + cal + bcm)                            / jml_matkul_sem1
rata2_sem2 = (dsa + hci + mvs + coa + dis)                      / jml_matkul_sem2
rata2_sem3 = (prs + dbs + inl + web + ops)                      / jml_matkul_sem3
rata2_sem4 = (alt + oop + awp + dlc + net + mle + dby)          / jml_matkul_sem4
rata2_sem5 = (ain + crp + dtm + dis + prm + ins + tec)   / jml_matkul_sem5

