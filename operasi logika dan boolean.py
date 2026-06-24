#OR (kalau ada true maka dia akan menghasilkan output true)
a = True
b = False
c = a or b
print(a, "or", b, "=", c)
a = False
b = True
c = a or b
print(a, "or", b, "= ", c)
a = True
b = True
c = a or b
print(a, "or", b, "= ", c)
a = False
b = False
c = a or b
print(a, "or", b, "= ", c)

print("====AND====")

#AND (kalau ada dua nilai yang sama maka hasilnya akan nilai itu sendiri, kalau beda hasilnya akan false)
a = True
b = False
c = a and b
print(a, "and", b, "=", c)
a = False
b = True
c = a and b
print(a, "and", b, "= ", c)
a = True
b = True
c = a and b
print(a, "and", b, "= ", c)
a = False
b = False
c = a and b
print(a, "and", b, "= ", c)

print("====XOR====")
#XOR (jika kedua nilai inputnya berbeda maka akan menghasilkan true dan jika kedua nilai inputnya sama maka akan menghasilkan false)

a = True
b = False
c = a ^ b
print(a, "xor", b, "=", c)
a = False
b = True
c = a ^ b
print(a, "xor", b, "= ", c)
a = True
b = True
c = a ^ b
print(a, "xor", b, "= ", c)
a = False
b = False
c = a ^ b
print(a, "xor", b, "= ", c)

print("====NOT====")
#NOT (invers dari nilai nya)


a = True
c = not a
print("not", a, "=", c)
