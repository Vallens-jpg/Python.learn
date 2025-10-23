# operasi

#index dimulai dari 0
data = ["ucup", "otong", "dudung"]
data_0 = data[0] # mengambil data pertama
data_1 = data[1] # mengambil data kedua
data_2 = data[2] # mengambil data ketiga
# mengambil data list
print(f"data pertama adalah= {data_0}")
print(f"data kedua adalah= {data_1}")
print(f"data ketiga adalah= {data_2}")

data_terakhir = data[-1]
print(f"data terakhir adalah= {data_terakhir}")

# mengambil info panjang list
panjang_list = len(data)
print(f"panjang list adalah= {panjang_list}")

# manipulasi data list
# menambahkan item pada data list sesuai posisi
print(f"data sebelum di tambah= \n{data}")
data.insert(1, "mario") # menambahkan data pada index 1
print(f"data setelah di tambah= \n{data}")
data.append("joko") # menambahkan data pada index terakhir
print(f"data setelah di tambah= \n{data}")

# menggabungkan list dengan list
data_baru = ['john', 'andi', 'budi']
data.extend(data_baru) # menggabungkan data list
print(f"data setelah di gabung= \n{data}")

# mengubah data list
data[2] = "jennie" # mengubah data pada index 0
print(f"data setelah di ubah= \n{data}")

# menghapus data list
data.remove("joko") # menghapus data berdasarkan value
print(f"data setelah di hapus= \n{data}") # data harus sesuai dan sama dengan yang ada di list
data.pop(3) # menghapus data berdasarkan index
print(f"data setelah di hapus= \n{data}")
data.pop() # menghapus data terakhir
print(f"data setelah di hapus= \n{data}")