print("====SOAL 1====")
inputUser = float(input("Masukkan angka: "))

# ----0++++5----8+++++11----

kecilDari0 = inputUser > 0 
besarDari5 = inputUser < 5
kecilDari8 = inputUser > 8
besarDari11 = inputUser < 11

correctInput = kecilDari0 and besarDari5 or kecilDari8 and besarDari11
print(kecilDari0)
print(besarDari5)
print(kecilDari8)
print(besarDari11)
print("Input correct:", correctInput)


print("====SOAL 2====")
inputUser = float(input("Masukkan angka: "))

# ++++0----5++++8----11++++

kecilDari0 = inputUser > 0 
besarDari5 = inputUser < 5
kecilDari8 = inputUser > 8
besarDari11 = inputUser < 11

correctInput = kecilDari0 or besarDari5 and kecilDari8 or besarDari11
print(kecilDari0)
print(besarDari5)
print(kecilDari8)
print(besarDari11)
print("Input correct:", correctInput)
