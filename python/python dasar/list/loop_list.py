# looping dari list

# for loop
print("for loop")
kumpulan_angka = [2,3,4,5,6,7,1,2,3,4,5,6]

for angka in kumpulan_angka:
 print(f"angka = {angka}")

peserta = ["sena","dina","suli",'faucet',"phantom"]
for nama in peserta:
 print(f"nama peserta = {nama}")

# for loop dan range
print("\nfor loop dan range")
angka = [10,12,32,45,67,34,25,67]
panjang = len(angka)
for i in range(panjang):
  print(f"angka = {angka[i]}")

# while loop
print("\nwhile loop")
angka = [10,12,32,45,67,34,25,]
panjang = len(angka)
i = 0
while i < panjang:
 print(f"angka = {angka[i]}")
 i += 1

# list comprehension
print("\nlist comprehension")
data = ["meta",10,11,12,"sui"]

[print(f"data = {i}") for i in data]

angka = [10,12,32,45,67,34,25,]
angka_kuadrat = [i**2 for i in angka]
print(f"angka kuadrat = {angka_kuadrat}")

# enumerate
print("\nenumerate")
data_list = ["meta","sol","btc","ether","sui"]
for index,data in enumerate (data_list):
 print(f"index = {index} data = {data}")
