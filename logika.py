# Tabel Kebenaran

# NOT, OR, AND, XOR

'''
NOT : arti sebenarnya adalah bukan 
OR  : salah satu atau keduanya benar, makan semuanya benar
AND : salah satu atau keduanya salah, maka semua salah
XOR : Akan benar jika salah satu benar, jika keduanya benar/salah = salah
'''

print ('=== NOT ===')

a = 5
b = not a
c = not b
print ('A :', b)
print ('B :', c)

print ()

print ('=== OR ===')

a = True
b = True
c = a or b
print (a, 'OR', b, '=', c )

a = True
b = False
c = a or b
print (a, 'OR', b, '=', c)

a = False
b = True
c = a or b
print (a, 'OR', b, '=', c)

a = False
b = False
c = a or b
print (a, 'OR', b, '=', c)

print()

print ('=== AND ===')

a = True
b = True
c = a and b
print (a,'AND', b, '=', c)

a = True
b = False
c = a and b
print ( a, 'AND', b, '=', c)

a = False
b = True
c = a and b
print (a, 'AND', b, '=', c)

a = False
b = False
c = a and b
print (a, 'AND', b, '=', c)

print()

print('=== XOR ===')

a = True
b = True
c = a ^ b
print (a, 'XOR', b, '=', c)

a = True
b = False
c = a ^ b
print (a, 'XOR', b, '=', c)

a = False
b = True
c = a ^ b
print (a, 'XOR', b, '=', c)

a = False
b = False
c = a ^ b
print (a, 'XOR', b, '=', c)
