#logika komparasi

#membuat gabungan area rentang dari angka

#+++++3-------------10++++++

inputuser = float(input("masukkan angka yang bernilai \nkurang dari 3 \natau\nlebih besar dari 10 :"))

#+++++3--------
#memerikasa angka kurang dari 3
iskurangdari = (inputuser < 3)
print("kurang dari 3 = ", iskurangdari)

#----------10+++++
#memeriksa lebih dari 10

islebihdari = (inputuser > 10)
print ("lebih dari 10 = ", islebihdari)

#+++++3-------------10++++++

iscorrect = islebihdari or islebihdari
print("angka dari logika OR =", iscorrect)
print("angka dari logika OR =", iscorrect) # Seharusnya: iskurangdari or islebihdari

print("\n",15*"=","\n")

# -------3+++++++++10----------
inputuser = float(input("masukkan angka yang bernilai \nlebih besar dari 3 \ndan\nkurang dari 10 :"))
# ----3+++++++++
islebihdari = inputuser > 3
print("lebih dari 3  = ",islebihdari)

# +++++10-------------
iskurangdari = inputuser < 10
print("kurang dari 10= ",iskurangdari)

iscorrect = iskurangdari and islebihdari
print("hasil dari logika AND =", iscorrect)

print("\n",15*"=","\n")
# soal 1
# ------ 0 ++++++++ 5 --------- 8 ++++++ 11 -----

inputuser = float(input("masukkan angka > 0 < 5 > 8 < 11 : "))
inputuser = float(input("masukkan angka di rentang (0 < angka < 5) atau (8 < angka < 11) : "))

islebihdari = (inputuser > 0)
print('tampilkan > 0 = ', islebihdari)
islebihdari = (inputuser > 8)
print('tampilkan > 8 = ', islebihdari)
iskurangdari = (inputuser < 5)
print('tampilkan < 5 = ',iskurangdari)
iskurangdari = (inputuser < 11)
print('tampilkan < 11= ',iskurangdari)
# Rentang pertama: (0 < angka < 5)
kondisi_1 = (inputuser > 0) and (inputuser < 5)
print(f'Angka berada di antara 0 dan 5: {kondisi_1}')

iscorrect = islebihdari and iskurangdari
print("hasil penggabungan AND = ",iscorrect)
# Rentang kedua: (8 < angka < 11)
kondisi_2 = (inputuser > 8) and (inputuser < 11)
print(f'Angka berada di antara 8 dan 11: {kondisi_2}')

iscorrect = kondisi_1 or kondisi_2
print("Hasil akhir = ",iscorrect)

print("\n",15*"=","\n")
# soal 2
#  ++++++ 0 ------- 5 ++++++++ 8 ------- 11 ++++++
inputuser = float(input("masukkan angka < 0 > 5 < 8 > 11 : "))

iskurangdari = (inputuser < 0)
print("tampilkan < 0 = ",iskurangdari)
iskurangdari = (inputuser < 8)
print("tampilkan < 8 = ",iskurangdari)
islebihdari = (inputuser > 5)
print("tampilkan < 5 = ",islebihdari)
islebihdari = (inputuser > 11)
print("tampilkan < 11= ",islebihdari)

iscorrect = iskurangdari and islebihdari
print("hasil penggabungan AND = ",iscorrect)
inputuser = float(input("masukkan angka < 0 atau (5 < angka < 8) atau > 11 : "))
iscorrect = (inputuser < 0) or ((inputuser > 5) and (inputuser < 8)) or (inputuser > 11)
print("Hasil akhir = ", iscorrect)
