# kalkulator sederhana

print(5*"=","Kalkulator Sederhana",5*"=")

angka_1 = float(input("\nMasukkan angka pertama: "))
operator = input("Masukkan operator (+,-,*,/): ")
angka_2 = float(input("Masukkan angka kedua: "))

if operator == "+":
    hasil = angka_1 + angka_2
    print(f"Hasil: {angka_1} {operator} {angka_2} = {hasil}")
elif operator == "-":
    hasil = angka_1 - angka_2
    print(f"Hasil: {angka_1} {operator} {angka_2} = {hasil}")
elif operator == "*":
    hasil = angka_1 * angka_2
    print(f"Hasil: {angka_1} {operator} {angka_2} = {hasil}")
elif operator == "/":
    hasil = angka_1 / angka_2
    print(f"Hasil: {angka_1} {operator} {angka_2} = {hasil}")
else:
    print("Operator tidak ditemukan")