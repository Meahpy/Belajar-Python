#Kasir Toko Game 
namaPembeli = input("Masukkan nama pembeli: ")
saldoPembeli = float(input("Masukkan saldo pembeli: "))
umurPembeli = int(input("Masukkan umur pembeli: "))

hargaGameDewasa = 100000

cekUmur = umurPembeli >= 18
saldoCukup = saldoPembeli >= hargaGameDewasa
layakanPembelian = cekUmur and saldoCukup
print(f"apakah bisa membeli: {layakanPembelian}")

kembalian = saldoPembeli - hargaGameDewasa
print(f"kembalian: {kembalian}")