#Type data di Python

# tipe data: angka satuan ( Integer )

print("=== ini adalah Tipe Int ===")
data_integer = 9
print("angka :", data_integer)
print("data :", type(data_integer))

print()

# tipe data : angka dengan koma ( Float )

print("=== ini adalah tipe Float ===")
data_float = 2.3
print("Angka Float :", data_float)
print("data : ", type(data_float))

print()

# tipe data : Kumpulan huruf / karakter ( String )

print("=== Ini adalah Tipe String ===")
data_string = "Ean"
print("Karakter: ", data_string)
print("data :" , type(data_string))

print()


# tipe data : Biner / Bo0lean ( True / False )
print("=== ini adalah tipe Boolean ===")
data_bool = False
print("data : ", data_bool)
print("Value : ", type(data_bool))

print()

## Tipe data Khusus

# Bilangan Komplex

print("Ini adalah Tipe Bilangan Komplex")
data_complex = complex(23,9)
print("data :", data_complex)
print("Bilangan :", type(data_complex))

print()

# Tipe data : from C language

print("Ini adalah extras dari materi ini")
from ctypes import c_double

data_c_double = c_double (10.5)
print ("data : ", data_c_double)
print("Tipe : ", type(data_c_double))
