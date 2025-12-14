#Casting Type

# Casting Integer

print("****INTEGER***")

data_int = 9
print("data : ", data_int, "type = ", type(data_int))

data_float = float(data_int)
data_str = str(data_int)
data_boolean = bool(data_int)

print("data : ", data_float, "Type = ",type(data_float))
print("data : ", data_str, "Type = ",type(data_str))
print("data : ", data_boolean, "Type = ",type(data_boolean))

print()

# Casting Float

print("****FLOAT***")

data_float = 9.9
print("data : ", data_float, "type : ", type(data_float))

data_int = int(data_float) # dibulatkan kebawah jika tidak pas (9.9 = 9)
data_str = str(data_float)
data_boolean = bool(data_float) # akan false jika nilainnya 0

print("data : ", data_int, "type : ", type(data_int))
print("data : ", data_str, "type : ", type(data_str))
print("data : ", data_boolean, "type : ", type (data_boolean))

print()

# Casting Boolean

print("****BOOLEAN***")

data_boolean = False
print("data : ", data_boolean, "type : ", type(data_boolean))

data_int = int(data_boolean) # akan dibulatkan kebawah jika tidak cocok ex 9.9 = 9
data_str = str(data_boolean)
data_float = float(data_boolean) # akan false jika nilainnya 0

print("data : ", data_int, "type : ", type(data_int))
print("data : ", data_str, "type : ", type(data_str))
print("data : ", data_float, "type : ", type (data_float))

print()

# Casting String

print("****STRING***")

data_str = "10"
print("data : ", data_str, "type : ", type(data_str))

data_int = int(data_str)
data_float = float(data_str)
data_boolean = bool(data_str)

print("data : ", data_int, "type : ", type(data_int))
print("data : ", data_float, "type : ", type(data_float))
print("data : ", data_boolean, "type : ", type(data_boolean))

print()