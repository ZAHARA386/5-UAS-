# Pola Segitiga Bintang
def cetak_pola(baris):
    # Perulangan untuk mencetak pola sesuai jumlah baris
    for i in range(1, baris + 1):
        print("*" * i)

# Meminta input dari pengguna
jumlah_baris = int(input("Masukkan jumlah baris: "))
cetak_pola(jumlah_baris)