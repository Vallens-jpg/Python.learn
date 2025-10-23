# nested list

# list biasa
data_0 = [0,1]
data_1 = [2,3]

list_biasa = [1,2,3,4,5]
print(f'list biasa = {list_biasa}')
# list yang digabung
list_2d = [data_0,data_1]
print(f"list digabung = {list_2d}")
# didalamnya ditambah lagi bisa
list_2d = [data_0,data_1,4,5,6]
print(f"list digabung = {list_2d}")

# contoh penggunaan

peserta_0 = ["max",12,"laki-laki"]
peserta_1 = ["john",13,"laki-laki"]
peserta_2 = ["jennie",14,"perempuan"]

list_peserta = [peserta_0,peserta_1,peserta_2]
print(f"list peserta = {list_peserta}\n")

# dengan for loop
# Cara 1: Menggunakan loop dan mengakses dengan indeks
# Berfungsi baik, tapi kurang deskriptif.
for peserta in list_peserta:
    print(f"nama\t = {peserta[0]}")
    print(f"umur\t = {peserta[1]}")
    print(f"gender\t = {peserta[2]}\n")

# Cara 2: Menggunakan loop dengan "Unpacking" (Cara yang lebih direkomendasikan)
# Kode lebih bersih dan mudah dibaca.
for nama, umur, gender in list_peserta:
    print(f"nama\t = {nama}")
    print(f"umur\t = {umur}")
    print(f"gender\t = {gender}\n")

# dengan reference
list_copy = list_peserta.copy()
print(f"list copy = {list_copy}")
peserta_0[0] = "michael"
print(f"list copy = {list_copy}")
print(f"list peserta = {list_peserta}")