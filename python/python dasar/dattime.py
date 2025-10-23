# date and time

import datetime as dt
hari_ini = dt.date.today()

print(hari_ini)
print(f"hari ini adalah hari = {hari_ini:%A}")

tanggal = dt.date(1005,10,10)
print(tanggal)
print(f"harin ini adalah hari = {tanggal:%A}")
