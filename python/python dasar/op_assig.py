# operasi ditambah assignment

a = 5 # ini adalah assignment
print("nilai a :",a)

a += 1 # adalah a = a + 1
print("nilai a+= 1, nilai a menjadi : ",a)

a -= 2 # adalah a = a - 1
print("nilai a-= 1, nilai a menjadi : ",a)

a *= 5 # adalah a = a * 1
print("nilai a*= 1, nilai a menjadi : ",a)

a /= 5 # adalah a = a / 1
print("nilai a/= 1, nilai a menjadi : ",a)

b = 10
print("\nnilai b =",b)

# modulus dan floor division
b %= 3 
print("nilai b%= 3, nilbi b menjadi : ",b)

b = 10
print("\nnilai b =",b)

b //= 3 
print("nilai b //= 3, nilai b menjadi : ",b)

# pangkat/eksponen
a = 5
print("\nnilai a =",a)

a **= 3 
print("nilai a **= 3, nilai a menjadi : ",a)

# operasi bitwise
# OR
c = True
print("\nnilai c =",c)
c |= False # OR
print("\nnilai c |= false, nilai c menjadi : ",c)
c = False
print("nilai c =",c)
c |= False # OR
print("\nnilai c |= false, nilai c menjadi : ",c)

# AND
c = True
print("\nnilai c =",c)
c &= False # AND
print("\nnilai c &= false, nilai c menjadi : ",c)
c = True
print("nilai c =",c)
c &= True # AND
print("\nnilai c &= True, nilai c menjadi : ",c)\

# XOR
c = True
print("\nnilai c =",c)
c ^= False # XOR
print("\nnilai c ^= false, nilai c menjadi : ",c)
c = True
print("nilai c =",c)
c ^= True # XOR
print("\nnilai c ^= True, nilai c menjadi : ",c)

# Shifting
d = 0b0100
print("\nnilai d =",format('04b'))
d >>= 2
print("nilai d >>= 2, nilai d menjadi",format(d,'04b'))
d <<= 1
print("nilai d <<= 1, nilai d menjadi",format(d,'04b'))