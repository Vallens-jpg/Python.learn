import datetime as dt
print("="*5,"Program hitung umur",5*"=")
print("\nSilahkan masukkan tanggal,bulan dan tahun lahir\n")

tanggal = int(input("Tanggal \t= "))
bulan = int(input("Bulan \t\t= "))
tahun = int(input("Tahun \t\t= " ))

tanggal_lahir = dt.date(tahun,bulan,tanggal) # formatnya harus seperti ini gak boleh diubah
print(f"\ntanggal lahir anda adalah = {tanggal_lahir}\n")

hari_ini = dt.date.today()
print(f"hari ini tanggal = {hari_ini}\n")

umur_hari =  hari_ini - tanggal_lahir
umur_tahun = umur_hari.days // 365
umur_bulan = (umur_hari.days % 365) // 30

print(f"anda lahir pada hari = {tanggal_lahir:%A}\n")
print(f"Umur anda saat ini adalah = {umur_tahun} Tahun,{umur_bulan} Bulan")