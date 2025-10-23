data_0 = [1,2]
data_1 = [3,4]
data_2d = [data_0,data_1,10]
data_3d = data_2d.copy()
print(data_2d)
print(data_3d)

# mengambil data dari nested list
data = data_2d[0][1] # ibarat sesuai urutan 
print(f"data = {data}")

# address
print(f"address asli = {hex(id(data_2d))}")
print(f"address copy = {hex(id(data_3d))}")

print('\naddress dari member -1\n ')
print(f"addres asli = {hex(id(data_2d[0]))}")
print(f"addres copy = {hex(id(data_3d[0]))}")

# mengunakan deepcopy

from copy import deepcopy

data_2d = [data_0,data_1]
data_4d = deepcopy(data_2d)

data_2d[1][0] = 30
print(f"\ndata asli =\t {hex(id(data_2d))}")
print(f'data =\t {data_2d}')
print(f"data copy =\t {hex(id(data_3d))}")
print(f'data =\t {data_3d}')
print(f"data deepcopy =\t {hex(id(data_4d))}")
print(f'data =\t {data_4d}')