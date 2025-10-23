# teknik menduplikat list
# jika menduplikat list tanpa copy,maka akan memunculkan data pada address yang sama

a = ["a", "b", "c","d"]
print(f"a = {a}")
b = a
print(f"b = {b}")

# merubah member a
# ini akan merubah kedua list
a[1] = "angelo"
b.sort()
print(f"a = {a}")
print(f"b = {b}")


# address dari kedua list
print(f"address a = {hex(id(a))}")
print(f"address b = {hex(id(b))}")

# menduplikat list dengan copy dengan addres yang berbeda
c = a.copy()
print(f"c = {c}")
print(f"address c = {hex(id(c))}")

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")

print("\nmerubah data ke - 0")
c[0] = "russel"
print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")