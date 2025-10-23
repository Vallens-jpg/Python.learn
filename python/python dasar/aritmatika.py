# KONVERSI SUHU

print("====PROGRAM KONVERSI SUHU====")

celcius = int(input("masukkan suhu celcius: "))

print("suhu celcius yang dimasukkan adalah: ",celcius)

fahrenheit = (celcius * 9/5) + 32
print("hasil konversi ke fahrenheit adalah :",fahrenheit)

reamur = celcius * 4/5
print("hasil konversi ke reamur adalah : ",reamur)

kelvin = celcius + 273.15
print("hasil konversi ke kelvin adalah : ",kelvin)

fah_kel = (fahrenheit - 32)* 5/9 + 273.15
print("hasil konversi fah ke kelv adalah : ",fah_kel)

kel_fah = (kelvin - 273.15) * 9/5 +32
print("haisl konversi kel ke fah adlaah: ",kel_fah)