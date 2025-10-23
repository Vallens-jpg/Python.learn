# if else statement

print("Program Penilaian Siswa\n")

nilai = int(input("Masukkan Nilai Anda: "))
if nilai == 100:
    print("Nilai Anda Sempurna! selamat, Anda Lulus dengan predikat Mumtaz!")
elif nilai >= 75:
    print("Selamat, Anda Lulus!")
elif nilai >= 60:
    print("Anda Remedial.\nsilahkan menghubungi guru mapel terkait.")
else:
    print("Maaf, Anda Tidak Lulus.\nsilahkan menghubungi guru mapel terkait.")
print("Program Selesai.")
