# Operator Komparasi

 # >,<,>=,<=

a = 4
b = 2
#lebih dari 
print("===LEBIH DARI(>)===")
hasil = a  > 3
print(a,'>',3,'=',hasil)
hasil = b  > 3
print(b,'>',3,'=',hasil)
hasil = b  > 2
print(b,'>',2,'=',hasil)

#lebih dari 
print("===KURANG DARI(<)===")
hasil = a  < 3
print(a,'<',3,'=',hasil)
hasil = b  < 3
print(b,'<',3,'=',hasil)
hasil = b  < 2
print(b,'<',2,'=',hasil)

#lebih dari atau sama dengan
print("===LEBIH DARI ATAU SAMA DENGAN(>=)===")
hasil = a  >= 3
print(a,'>=',3,'=',hasil)
hasil = b  >= 3
print(b,'>=',3,'=',hasil)
hasil = b  >= 2
print(b,'>=',2,'=',hasil)

# kurang dari atau sama dengan
print("===KURANG DARI ATAU SAMA DENGAN(>=)===")
hasil = a  <= 3
print(a,'<=',3,'=',hasil)
hasil = b  <= 3
print(b,'<=',3,'=',hasil)
hasil = b  <= 2
print(b,'<=',2,'=',hasil)

# sama dengan
print("===KURANG DARI ATAU SAMA DENGAN(==)===")
hasil = a == 4
print(a,'==',4,'=',hasil)
hasil = b == 4
print(b,'==',4,'=',hasil)

# tidak sama dengan
print("===KURANG DARI ATAU SAMA DENGAN(!=)===")
hasil = a != 4
print(a,'!=',4,'=',hasil)
hasil = b != 4
print(b,'!=',4,'=',hasil)

# 'is' komparasi object identity
print("===object identity(is)===")
x = 5 # assignment untuk memuat object
y = 5 # akan berada dalam satu alamat yang sama jika nilainya sama dan akan berbeda ketika beda nilainya
print("nilai x = ",x,",id = ", hex(id(x)))
print("nilai y = ",y,",id = ", hex(id(y)))
hasil = x is y # tidak boleh pakai literal
print('x is 5 =',hasil)

# 'is not' komparasi object identity
print("===object identity(is not)===")
x = 5 # assignment untuk memuat object
y = 5 # akan berada dalam satu alamat yang sama jika nilainya sama dan akan berbeda ketika beda nilainya
print("nilai x = ",x,",id = ", hex(id(x)))
print("nilai y = ",y,",id = ", hex(id(y)))
hasil = x is not y # tidak boleh pakai literal
print('x is 5=',hasil)