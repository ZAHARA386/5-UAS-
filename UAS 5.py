# Soal 5: Kategori Usia
print("=== Program Penentu Kategori Usia ===")
usia = int(input("Masukkan usia Anda: "))

# Logika percabangan untuk kategori usia
if 0 <= usia <= 5:
    kategori = "Balita"
elif 6 <= usia <= 12:
    kategori = "Anak-anak"
elif 13 <= usia <= 17:
    kategori = "Remaja"
elif 18 <= usia <= 59:
    kategori = "Dewasa"
elif usia >= 60:
    kategori = "Lansia"
else:
    kategori = "Input usia tidak valid"

print(f"Kategori usia Anda: {kategori}")