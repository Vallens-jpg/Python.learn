# operator dalam bentuk method

## merubah case dari string

# merubah semua ke uppercase

salam = "bro!"
print("normal =",salam)
salam = salam.upper()
print("upper =",salam)

# merubah semua ke lowercase
meme = "mikiR kIDs"
print("normal = ",meme)
meme = meme.lower()
print("lower = ",meme)

## pengecekan dengan isX method
salam = "sist" 
is_lower = salam.islower() # hasilnya adalah type bool
print(salam,"is lower =",is_lower)
is_upper = salam.isupper() # hasilnya adalah type bool
print(salam,"is upper =",is_upper)
print(type(is_upper))

# isalpha() <--- untuk mengecek semuanya huruf
# isalnum() <--- huruf dan angka
# isdecimal() <--- angka saja
# isspace() <--- spasi,tab,newline \n
# istitle() <--- semua kata dimulai dengan huruf besar

judul = "Long Time Ago"
cek_judul = judul.istitle() # hasil bool
print(judul," is title? =",cek_judul)

## cek komponen startseith() endswith()
cek_start = "Hello World".startswith("Hello") # hasilnya bool
print("start with = ",cek_start)

cek_end = "Hello World".endswith("World")
print("end with = ",cek_end)

## penggabungan komponen join() split()
pisah = ['i','love','you']
gabungan = ','.join(pisah)
print(pisah)
print(gabungan)

gabungan = ' '.join(pisah)
print(gabungan)
gabungan = '-'.join(pisah)
print(gabungan)

gabungan = "i love you"
print(gabungan)
print(gabungan.split(' '))

## alokasi karakter rjust(), ljust() center()
print(5*"=" + "data" + "="*5)

kanan ="kanan".rjust(10)
print("'"+kanan+"'")

kiri ="kiri".ljust(10)
print("'"+kiri+"'")

tengah ="tengah".center(20,"=")
print("'"+tengah+"'")

# kebalikannya -> strip()
tengah = tengah.strip("=") # untuk menghilangkan dari method yang sebelumnya
print("'"+tengah+"'")
