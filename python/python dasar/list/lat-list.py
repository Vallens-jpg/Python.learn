# program list buku

list_buku = []
while True:
    print("\nmasukkan data buku\n")
    judul = input('masukkan judul buku \t:')
    penulis = input('masukkan nama penulis \t:')
    
    buku_baru = [judul,penulis]
    list_buku.append(buku_baru)

    print("\n\n","="*20,'\n')
    for index,(judul,penulis) in enumerate(list_buku):
        print(f"{index+1} | {judul} | {penulis}")

    print("\n\n","="*20,'\n')
    decision = input("apakah lanjut/(Y/N) : ")
    if decision.upper() == "N":
     break
print("program selesai")