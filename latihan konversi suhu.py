print("KONVERSI FAHRENHEIT KE KELVIN")

fahrenheit = float(input("Masukkan suhu fahrenhait: ")) 
celcius = (5/9)*(fahrenheit-32)
kelvin = celcius + 273
print(fahrenheit, "fahrenheit ke kelvin adalah ", kelvin, " kelvin")

print("KONVERSI KELVIN KE FAHRENHEIT")

K = float(input("Masukkan suhu Kelvin :"))
C = K-273
F = ((9/5) * C) + 32
print(K, "Kelvin ke Fahrenheit adalah ", F, " Fahrenheit")