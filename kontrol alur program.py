# nama = input("Masukkan nama anda: ")
# if nama == "Muhammad D Elfan":
#     print("Selamat datang", nama)
# if nama != "Muhammad D Elfan":
#     print("Maaf, nama anda tidak terdaftar")

# umur = int(input("Masukkan umur anda: "))
# if umur >= 17:
#     print("Anda sudah dewasa")
# if umur < 17:
#     print("Anda masih dibawah umur")

# nilai = int(input("masukkan nilai anda: "))
# if nilai >= 70:
#     print("selamat anda lolos!")
# elif nilai >= 70:
#     print("anda berada di daftar tunggu")
# elif nilai >= 60:
#     print("anda berada di daftar tunggu")
# else:
#     print("maaf anda tidak lolos")

# umur = int(input("Masukkan umur anda: "))
# punyaSim = input("Apakah anda punya SIM? (ya/tidak): ")
# if umur >= 17 and punyaSim == "ya":
#     print("Anda boleh mengendarai kendaraan bermotor")
# if umur < 17 and punyaSim == "ya":
#     print("Anda tidak boleh mengendarai kendaraan bermotor karena masih dibawah umur")
# if umur >= 17 and punyaSim == "tidak":
#     print("Anda tidak boleh mengendarai kendaraan bermotor karena tidak punya SIM")

# username = input("Masukkan username anda: ")
# password = input("Masukkan password anda: ")
# if username == "admin":
#     if password == "admin123":
#         print("Selamat datang", username)
#     else:
#         print("Password salah")
# else:
#     print("Username tidak ditemukan")

# hari = input("Masukkan hari :")
# match hari:
#         case "senin" | "selasa" | "rabu" | "kamis" | "jumat:":
#             print("Hari kerja")
#         case "sabtu" | "minggu":
#             print("Hari libur")
#         case _:
#             print("Hari tidak valid")

nilai = int(input("Masukkan nilai anda: "))
hasil = "lulus" if nilai >= 70 else "tidak lulus"
print("Anda", hasil)