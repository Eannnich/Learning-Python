# Latihan 2 ( Logika dan Komparasi )

# membuat gabungan area rentang dari angka

# +++3---10+++

inputuser = int(input('Masukan Nilai untuk melihat kelulusan :'))

print()

# Kurang dari 7

Nkurangdari = (inputuser < 7)
print ('Kurang dari 7 = ',Nkurangdari)

print()

Nlebihdari = (inputuser > 7)
print ('Lebih dari 7 = ',Nlebihdari)

print()

KKM = Nkurangdari or Nlebihdari
print('Apakah anda lulus ? ', KKM)


