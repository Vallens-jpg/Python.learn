# for loop (perulangan)

angka = [1, 2, 3, 4, 5] # ini adalah list 
for x in angka:
    print(f"angka saat ini adalah = {x}")
print("selesai\n")

# penggunaan range
angka2_range = range(5) # ini akan menghasilkan angka 0-4
for i in angka2_range:
    print(f"angka saat ini adalah = {i}")
print("selesai")

# penggunaan range
angka2_range = range(1,5) # ini akan menghasilkan angka 1-4. yang pertama itu start, yang kedua itu stop
for i in angka2_range:
    print(f"angka saat ini adalah = {i}")
print("\nselesai")

# menngunakan string
data_string = "saya belajar python"
for huruf in data_string:
    print(huruf)
print("\nselesai")