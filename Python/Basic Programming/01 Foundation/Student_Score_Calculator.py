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
print("         - System and Cyber Security"                          )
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
oad = float(input("      Nilai Object-Oriented Analysis and Design    : "))
sre = float(input("      Nilai Software Requirement Engineering       : "))
mob = float(input("      Nilai Mobile Development                     : "))
clo = float(input("      Nilai Cloud Computing                        : "))
cyb = float(input("      Nilai System and Cyber Security              : "))

print("     Semester 7")
rem = float(input("      Nilai Research Methodology                   : "))
fre = float(inout("      Nilai Frontend Development                   : "))
bre = float(input("      Nilai Backend Development                    : "))
pet = float(input("      Nilai Professional Ethics                    : "))
nem = float(input("      Nilai Network Management                     : "))
dif = float(input("      Nilai Digital Forensic                       : "))
its = float(input("      Nilai Internship                             ; "))

print("     Semester 8")
jgt = float(input("      Nilai Job Guidance and Thesis                : "))

# ----- Logika Perhitungan -----
# ----- Deklarasi Jumlah Mata Kuliah Per-Semester -----
jml_matkul_sem1 = 4
jml_matkul_sem2 = 5
jml_matkul_sem3 = 5
jml_matkul_sem4 = 7 
jml_matkul_sem5 = 7
jml_matkul_sem6 = 7
jml_matkul_sem7 = 7

# ----- Operasi Matematika -----
rata2_sem1 = (bpr + phy + cal + bcm)                            / jml_matkul_sem1
rata2_sem2 = (dsa + hci + mvs + coa + dis)                      / jml_matkul_sem2
rata2_sem3 = (prs + dbs + inl + web + ops)                      / jml_matkul_sem3
rata2_sem4 = (alt + oop + awp + dlc + net + mle + dby)          / jml_matkul_sem4
rata2_sem5 = (ain + crp + dtm + dis + prm + ins + tec)          / jml_matkul_sem5
rata2_sem6 = (emb + num + oad + sre + mob + clo + cyb)          / jml_matkul_sem6
rata2_sem7 = (rem + fre + bre + pet + nem + dif + its)          / jml_matkul_sem7

# ----- Konversin Ke Nilai Huruf -----
def penentu_grade(nilai):
    if 85 <= nilai <= 100:
        return "A"
    elif 80 <= nilai <= 84:
        return "AB"
    elif 75 <= nilai <= 79:
        return "B"
    elif 70 <= nilai <= 74:
        return "BC"
    elif 65 <= nilai <= 69:
        return "C"
    elif 60 <= nilai <= 64:
        return "CD"
    elif 55 <= nilai <= 59:
        return "D"
    elif 50 <= nilai <= 54:
        return "DE"
    elif 0 <= nilai <= 49:
        return "E"
    else:
        return "Nilai Tidak Valid."

# ----- Mengambil Nilai Huruf -----
# ----- Semester 1
grd_bpr = penentu_grade(bpr), grd_phy = penentu_grade(phy), grd_cal = penentu_grade(cal)
grd_bcm = penentu_grade(bcm)

# ----- Semester 2
grd_dsa = penentu_grade(dsa), grd_hci = penentu_grade(hci), grd_dis = penentu_grade(dis)
grd_mvs = penentu_grade(mvs), grd_coa = penentu_grade(coa)

# ----- Semester 3
grd_prs = penentu_grade(prs), grd_dbs = penentu_grade(dbs), grd_ops = penentu_grade(ops)
grd_inl = penentu_grade(inl), grd_web = penentu_grade(web)

# ----- Semester 4
grd_alt = penentu_grade(alt), grd_oop = penentu_grade(oop), grd_dby = penentu_grade(dby)
grd_awp = penentu_grade(awp), grd_dlc = penentu_grade(dlc), grd_mle = penentu_grade(mle)
grd_net = penentu_grade(net)

# ----- Semester 5
grd_ain = penentu_grade(ain), grd_crp = penentu_grade(crp), grd_tec = penentu_grade(tec)
grd_dtm = penentu_grade(dtm), grd_dis = penentu_grade(dis), grd_inl = penentu_grade(inl)
grd_prm = penentu_grade(prm)

# ----- Semester 6
grd_emb = penentu_grade(emb), grd_oad = penentu_grade(oad), grd_mob = penentu_grade(mob)
grd_num = penentu_grade(num), grd_sre = penentu_grade(sre), grd_clo = penentu_grade(clo)
grd_cyb = penentu_grade(cyb)

# ----- Semester 7 
grd_rem = penentu_grade(rem), grd_fre = penentu_grade(fre), grd_bre = penentu_grade(bre)
grd_pet = penentu_grade(pet), grd_nem = penentu_grade(nem), grd_dif = penentu_grade(dif)
grd_its = penentu_grade(its)

# ----- Semester 8 
grd_jgt = penentu_grade(jgt)