# operasi dan manipulasi string

# 1. menyambung string
nama_pertama = "zaid"
nama_tengah = "D"
nama_akhir = "conqueror"

nama_lengkap = nama_pertama +" "+ nama_tengah +"'"+ nama_akhir
print(nama_lengkap)

#2. menghitung panjang string
panjang = len(nama_lengkap)
print("panjang dari " + nama_lengkap + "=" + str(panjang))

#3. operator untuk string
# mengecek apkaj ada komponen char atau string pada string

d = "zaid"
status = d in nama_lengkap
print(d + " ada di " + nama_lengkap + "=" + str(status))

d = "Zaid"
status = d in nama_lengkap
print(d + " ada di " + nama_lengkap + "=" + str(status))
# negasi dari sebelumnya
d = "fulan"
status = d not in nama_lengkap
print(d + " tidak ada di " + nama_lengkap + "=" + str(status))

# mengulang string
print("wk"*10)
print(15*"wk")

# indexing (huruf pertama adalah ke-0)
print("index ke-0 " + nama_lengkap[0])
print("index ke-5 " + nama_lengkap[5])
print("index ke-(-1) " + nama_lengkap[-1]) # dimulai dari belakang
print("index ke-[-2] " + nama_lengkap[-2]) # dimulai dari belakang
print("index ke-[0:3] : " + nama_lengkap[0:5]) # menampilkan dari-sampai
print("index ke-[3:7] : " + nama_lengkap[3:8]) 
print("index ke-[0,2,4,6,8,10] : " + nama_lengkap[0:10:2]) 

# item paling kecil
print("paling kecil : " + min(nama_lengkap))
# item paling besar
print("paling besar : " + max(nama_lengkap))

ascii_code = ord(" ")
print ("ASCII code untuk spasi adalah ",str(ascii_code))
data = 117
print("char untuk ASCII 117 adalah ",chr(data))

# 4. operator dalam bentuk method
data = " i saw i came i conquer"
jumlah = data.count("a") # menghitung jumlah huruf tertentu
print("jumlah a pada ",data,"=", str(jumlah))