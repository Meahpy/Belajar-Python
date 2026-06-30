a = "Muhammad D Elfan"
b = 23
print(a)

print("panjang string a =",len(a))
print("apakah M ada di dalam string a?= ", "M" in a)
print("apakah M tidak ada di dalam string a?= ", "M" not in a)
print("*"*12)
print("memperbesar =",a.upper())
print("mengkecilkan =",a.lower())
print("index pertama adalah? =", a[15])
print("index terakhir adalah? =", a[-1])
print("index ke 0 sampai 7 adalah? =", a[0:8]) #harus diingat bahwa index terakhir tidak termasuk
print(a[0:]) #akan menampilkan semua karakter dari index 0 sampai akhir
print(a[0:15:2])#diloncakkan 2 index
print(min(a)) #menampilkan karakter terkecil
print(max(a)) #menampilkan karakter terbesar

print(ord("M")) #menampilkan kode ascii dari karakter M
print(chr(77)) #menampilkan karakter dari kode ascii 77
print(a.count("a")) #menampilkan jumlah karakter a
pesan = "Halo nama saya " + a + ", umur saya " + str(b) + " tahun"
print(pesan)