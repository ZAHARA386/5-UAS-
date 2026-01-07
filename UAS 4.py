# Soal 4: Kalkulator Sederhana
def tambah(a, b): return a + b
def kurang(a, b): return a - b
def kali(a, b): return a * b
def bagi(a, b):
    if b == 0:
        return "Error: Pembagian dengan nol tidak diperbolehkan"
    return a / b

print("Pilih Operasi:")
print("1. Penjumlahan (+)\n2. Pengurangan (-)\n3. Perkalian (*)\n4. Pembagian (/)")

pilihan = input("Masukkan pilihan (1/2/3/4): ")
num1 = float(input("Masukkan angka pertama: "))
num2 = float(input("Masukkan angka kedua: "))

if pilihan == '1':
    print(f"Hasil: {tambah(num1, num2)}")
elif pilihan == '2':
    print(f"Hasil: {kurang(num1, num2)}")
elif pilihan == '3':
    print(f"Hasil: {kali(num1, num2)}")
elif pilihan == '4':
    print(f"Hasil: {bagi(num1, num2)}")
else:
    print("Pilihan tidak valid")