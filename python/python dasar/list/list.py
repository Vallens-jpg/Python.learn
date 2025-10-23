## list
# kumpulan numbers
data_angka = [1, 2, 3, 4, 5]
print(data_angka)
# kumpulan string
data_string = ['satu', 'dua', 'tiga', 'empat', 'lima']
print(data_string)
# kumpulan boolean
data_boolean = [True, False, True, False]
print(data_boolean)
# kumpulan campuran
data_campuran = [1, 2, 'tiga', True, 4.5]
print(data_campuran)

## alternatif membuat list
data_range = range(1,10)
data_list = list(data_range)
print(data_list)

# list dengan for loop
list_for = [i**2 for i in range(1, 10)] # i nya bisa dioperatorkan apa saja
print(list_for)

# membuat list dengan for if
list_for_if =[i for i in range(0,10) if i != 5]
print(list_for_if)
list_for_if2 =[i for i in range(0,10) if i % 2 == 0]
print(list_for_if2)
list_for_if3 =[i for i in range(0,10) if i % 2 == 1]
print(list_for_if3)