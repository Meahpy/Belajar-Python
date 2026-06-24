inputNama = input("Masukkan nama Anda: ")
inputNilai = float(input("Masukkan nilai Pengetahuan Anda: "))
inputNilai2 = float(input("Masukkan nilai Literasi Anda: "))
inputAbsen = int(input("Masukkan jumlah absen Anda: "))

nilaiAkhir = (inputNilai * 0.4) + (inputNilai2 * 0.6)
islulusNilai = nilaiAkhir >= 80.0
islulusAbsen = inputAbsen <= 2

lulusbeasiswa = islulusNilai and islulusAbsen
print(f"Apakah {inputNama} lulus beasiswa: {lulusbeasiswa}")
