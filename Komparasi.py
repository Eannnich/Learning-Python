# Operasi Komperasi

# Setiap hasi; dari operasi komparasi adalah boolean

#>,<,>=,<==,==,!=,is,is not

"""
 Lebih besar dari ( > )
 Lebih kecil dari ( < )
 Lebih dari sama dengan ( >== )
 kurang dari sama dengan ( >== )
 Sama dengan ( == )
 Tidak sama dengan ( != )
 Identitas Objek ( Is )
 Bukan identitas objek ( Is Not )
 """ 


# ( > )

print("Lebih besar dari : ")

a = 4
b = 2

hasil = a > 3
print (a,">", 3, "=", hasil)
hasil = b > 3
print (b,">", 3, "=", hasil)

print ()

# ( < )

print ("Lebih kecil dari : ")

a = 4
b = 2

hasil = a < 3
print (a,"<", 3, "=", hasil)
hasil = b < 3
print (b, "<", 3, "=", hasil)

print()

# Lebih dari sama dengan ( >= )

print ("Lebih dari sama dengan : ")

a = 4
b = 2

hasil = a >= 3
print (a,">=", 3, "=", hasil)
hasil = b >= 3
print (b,"<=", 3, "=", hasil)

print ()

# Sama dengan ( == )

print (" Sama dengan ")

a = 4
b = 2

hasil = a == 3
print (a, "==", 3, "=", hasil)
hasil = b == 3
print (b, "==", 3,"=", hasil)

print()

# Tidak sama dengan ( != )

print ("Tidak sama dengan :")

a = 4
b = 2

hasil = a != 3
print (a,"!=", 3, "=", hasil)
hasil = b != 3
print (b, "!=", 3, "=", hasil)

print ()

# Identitas Objek ( Is )

x = 5
y = 5

print('nilai x = ', x, 'id', hex(id(x)))
print('nilai y = ', y, 'id', hex(id(y)))

hasil = x is y
print ('x is y =', hasil)

print ()

# Bukan Identitas Objek ( Is Not )

x = 5
y = 6

print ('Nilai X :', x, 'id',hex(id(x)))
print ('Nilai y :', y, 'id',hex(id(y)))

hasil = x is not y
print ('x is not y', hasil)


