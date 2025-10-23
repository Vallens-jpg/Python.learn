# continue,pass,break
# pass = tidak akan dieksekusi,hanya sebagai dummy
# continue = melanjutkan ke perulangan selanjutnya
# break = menghentikan perulangan
angka = 0
while angka < 10:
    angka += 1
    print(angka)
    if angka == 5:
        print("hello shahroni")
        continue # akan melanjutkan ke perulangan selanjutnya
    print("dpr mantap")
print("selesai")
print("\n===================================")
print("break\n")
angka = 0
while angka < 10:
    angka += 1
    print(angka)
    if angka == 5:
        print("hello shahroni")
        break # akan menghentikan perulangan
    print("dpr mantap")
print("selesai")
