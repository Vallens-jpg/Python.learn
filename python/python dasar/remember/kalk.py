print("="*5,"Program kalkulator sederhana", "="*5)

angka_1 = float(input("masukkan angka pertama = "))
operator = input("masukkan operator = ")
angka_2 = float(input("masukkan angka kedua = "))

print(angka_1,operator,angka_2)

if operator == "+":
    hasil = angka_1 + angka_2
    if hasil.is_integer():
     print(f"hasil dari = {angka_1} {operator} {angka_2} = {int(hasil)}")
    else:
        print(f"hasil dari {angka_1} {operator} {angka_2} = {hasil}")
elif operator == "-":
    hasil = angka_1 - angka_2
    if hasil.is_integer():
     print(f"hasil dari = {angka_1} {operator} {angka_2} = {int(hasil)}")
    else:
        print(f"hasil dari {angka_1} {operator} {angka_2} = {hasil}")
elif operator == "*":
    hasil = angka_1 * angka_2
    if hasil.is_integer():
     print(f"hasil dari = {angka_1} {operator} {angka_2} = {int(hasil)}")
    else:
        print(f"hasil dari {angka_1} {operator} {angka_2} = {hasil}")
elif operator == "/":
    hasil = angka_1 / angka_2
    if hasil.is_integer():
     print(f"hasil dari = {angka_1} {operator} {angka_2} = {int(hasil)}")
    else:
        print(f"hasil dari {angka_1} {operator} {angka_2} = {hasil}")
else:
    print("operator not expected")