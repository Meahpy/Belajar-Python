# for i in range(1, 11):
#     print(i)

# for i in range(10):
#     print("pengen punya pacar")
#     print(i)

# for huruf in "Elfan":
#     print(huruf)

# password = ""
# while password != "123":
#     password = input("Masukkan password: ")
#     if password != "123":
#         print("Password salah!")
# print("Password benar!")

# tersangka = "Caca"

# while True:
#     namaTersangka = input("Masukkan nama tersangka: ")
#     if namaTersangka == tersangka:
#         print("Tersangkan ditemukan!")
#         break
#     else:
#         print("Tersangka tidak ditemukan!")

# for i in range(100):
#     if i % 2 == 0:
#         print(i, "adalah bilangan genap")

# kata = input("Masukkan kata: ")
# kataDicari = input("Masukkan kata yang dicari: ")
# for huruf in kata:
#     if huruf == kataDicari:
#         print("Huruf", kataDicari, "ditemukan!")
#         break
# else:
#     print("Huruf", kataDicari, "tidak ditemukan!")

# password = "Kontol"
# percobaan = 0
# maxPercobaan = 3

# while percobaan < maxPercobaan:
#     passwordInput = input("Masukkan password:")
#     percobaan += 1
#     if passwordInput == password:
#         print("Password benar!")
#         break
#     else:
#         print("Password salah!, sisa percobaan", maxPercobaan - percobaan)
# else:
#     print("Anda telah melebihi batas percobaan!")

for i in range(1, 11):
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print("---")