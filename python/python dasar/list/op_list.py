data_angka = [1,2,3,4,5,4,7,9,2,1,5,6,7,8,9,6,7,8,9,0]
print(f"data angka = \n{data_angka}")

# ciunt data
jumlah_data_4 = data_angka.count(2)
jumlah_data_8 = data_angka.count(8)

print(f"jumlah angka 4 = {jumlah_data_4}")
print(f"jumlah angka 8 = {jumlah_data_8}")

# ambil posisi data
data = ["connor", "john", "max", "joseph", "kevin"]
print(f"data = \n{data}")
index_max = data.index("max")
print(f"index max = {index_max}")

# mengurutkan list (angka)
print(f"data sebelum diurutkan = \n{data_angka}")
data_angka.sort()
print(f"data sort = \n{data_angka}")

# mengurutkan list (string)
print(f"data sebelum sort = {data}")
data.sort()
print(f"data sort ={data}")

# balik sort list
data_angka.reverse()
data.reverse()
print(f"data di reverse = \n{data_angka} \n{data}")
