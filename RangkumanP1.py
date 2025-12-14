# Rangkuman Belajar Python Part 1

# Ketika mengetik Print berarti anda akan menampilkan sesuatu
# untuk menampilkan itu, anda harus mengutarakan apa yang akan dikeluarkan
# Ex : ketika anda hendak mengeluarkan hello World, maka anda harus mengetik
print('hello world')
# fungsi koma atas dalam kalimat tersebut agar kata nya muncul
# jika ingin tidak menggunakan tanda kurung, maka yang ingin dikeluarkan
# harus bisa mendefinisikan hal tersebut, contohnnya seperti dibawah ini
a = 5
print (a)
# Variable a bernilai 5, ketika anda mau menampikan 5, maka tinggal print (a)
# dan ini semua adalah komen yang tidak akan ditampilkan atua keluar.
''' Komen bisa menggunakan pagar dan bisa menggunakan tanda kutip
jika ingin membuat dengan pagar, itu berlaku untuk satu baris
jika ingin menggunakan kutip atas 3 maka anda akan membuat komen dengan
banyak baris seperti yang ada di tulisan ini
'''
# Dan diatas adalah contoh implementasi dari pelajaran Variable 


# Part 2 ( Tipe Data )
# Umumnya di pemograman ada 4 Tipe Data pokok, yaitu 
# Interger ( INT ) = angka bulat / angka satuan
# String ( STR ) = gabungan karakter huruf dan angka
# Float ( float ) = angka denegan koma
# Boolean ( Bool ) = Bilangan Biner / True / False ( Tabel Kebenaran )

# Contoh pengkodean Tipe Data ( INT )

print ('=== Ini adalah Tipe data INT ===')
dataINT = 5
print('Angka : ', dataINT)
print('Tipe : ', type(dataINT))

print()

# Part 3 Casting Type 

integer = 0
print('data : ', integer, '|| tipe', type(integer))

dFloat = float(integer)
dString = str(integer)
dBoolean = bool(integer)

print('data :', dFloat, '|| tipe', type(dFloat)) # float dibulatkan kebawah
print('data :', dString, '|| tipe : ', type(dString))
print('data :', dBoolean, '|| tipe : ', type(dBoolean))

print ()
 
 
''' disitu terlihat variable int bernilai 0, maka output yang dikeluarkan
 dari data adalah 0 dan tipe dari data tersebut dikategorikan berdasarkan jenis
 data yang ada di variable int itu. yaitu jenis data interger karna berupa angka
 murni tanpa koma ataupun huruf campur, dan untuk perubahan ke Boolean nya
 itu mendapat nilai false karna 0 tidak bernilai dan dalam biner, nilai
 0 itu berarti salah, dan jika dalam variable int nilainya adalah bukan 0
 maka nilai dari boolean nya akan TRUE bukan FALSE. itulah Casting Type
'''

# Part 4 Input data

''' disini kita akan belajar bagaimana kita bisa memasukan kalimat seperti
hal nya anda login ke suatu halaman website atau mengetik teks di platform
sosial media yang nantinya itu akan mengeluarkan output sesuai dengan apa yang 
anda ketik di laman sosial media dari lawan bicara anda tersebut. Let's Go
'''

username = int(input(' Masukan Userame disini : '))
password = str(input(' Masukan Password disini : '))

print (' Username : ', username)
print (' Password : ', password)

''' inilah contoh form input dimana saya menggunakan pada bagian username
itu dengan INT sehingga nantinya ketika kita masuk ke form validasi, kita
memastikan bahwa dibagian username harus dengan tipe integer saja. yaitu
berisi dari gabungan angka genap, tidak dengan koma atau kalimat lainnya.
dan dibagian password, saya menggunakan tipe data str agar nantinya password
dapat diisi dengan beberapa karakter unik sehingga keamanan akun akan lebih
menjanjikan dan tidak mudah di bobol oleh orang lain.
'''