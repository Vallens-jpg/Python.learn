# latihan perulangan membuat segitiga siku-siku

print("mengugnakan for loop")
sisi = 4
for i  in range(sisi):
   print('*' * (i + 1)) 
print("akhir dari for loop\n")

print("mengugnakan while loop")
count = 1
while True:
   print("*" * count)
   count += 1
   if count > sisi:
      break
   
print("akhir dari while loop")

# hanya ganjil saja
print("\nhanya ganjil saja")
sisi = 5
count = 1
while True:
    if (count %2):
        print("*" * count)
        count += 1
    else :
        count += 1
    if count > sisi:
        break
print("akhir dari while loop")

print("\nsegitiga ")
count = 1
sisi = 9
spasi = int(sisi/2)
while True:
    if(count%2):
        print(' ' * spasi +"+" * count) 
        spasi -= 1
        count += 1
    else:
        count += 1
    if count > sisi:
        break
    
print("akhir dari while loop")

print("belah ketupat")
count = 1
sisi = 9
spasi = sisi // 2

while count <= sisi:
    print(" " * spasi + "+" * count)
    count += 2 # kenapa ditambah 2 agar menjadi piramid
    spasi -= 1
    
count = sisi - 2
spasi = 1
while count > 0:
    print(" " * spasi + "+" * count)
    count -= 2
    spasi += 1
    
print("akhir dari while loop")

hitungan = 1
sis = 13
space = sis // 2

while hitungan <= sis:
    print(" " * space + "*" * hitungan)
    hitungan += 2
    space -= 1

hitungan -=4
space = 1
while hitungan > 0:
    print(" " * space + "*" * hitungan)
    hitungan -= 2
    space += 1
    
print("akhir dari while loop")