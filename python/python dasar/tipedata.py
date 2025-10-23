# variabel adalah tempat menyimpan data

a = 10
x = 5
panjang = 1000

#pemanggilan
print("nilai a =",a)
print("nilai x =",x)
print("nilai panjang =",panjang)

#penamaan data
nilai_y = 10 #hanya bisa menggunakan underscore atau langsung
juta10 = 10000000 #angka tidak boleh di depan variabel
nilai_z = 17.5 # boleh

#pemanggilan 2
print("nilai a =",a)
a = 7
print("nilai a =",a)

# assignment indirect
b = a
print("nilai b =",b)
print()
print()
print()
# ---------------------------------------------------------------------------------------------------------------------------------------------------
#Tipe data

# type data :integer
data_integer = 11
print("data : ", data_integer)
print("- bertipe : ", type(data_integer))
# type data :float
data_float = 1.5
print("data : ", data_float)
print("- bertipe : ", type(data_float))
# type data :string
data_string = "budiono siregar"
print("data : ", data_string)
print("- bertipe : ", type(data_string))
# type data :boolean
data_bool = True
print("data : ", data_bool)
print("- bertipe : ", type(data_bool))

##Tipe data khusus

# bilangan kompleks
data_complex = complex(5,6)
print("data : ", data_complex)
print("- bertipe : ", type(data_complex))

# C syntax
from ctypes import c_double #masih banyak type data c lainnya
data_c_double = c_double(10.5)
print("data : ", data_c_double)
print("- bertipe : ", type(data_c_double))

# ------------------------------------------------------------------------------------------------------------------------------------------------------