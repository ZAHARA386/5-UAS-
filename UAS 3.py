# Hitung Gaji Bulanan
def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji = 0
    
    # Perulangan untuk menghitung total gaji setiap hari
    for hari in range(hari_kerja):
        # Logika percabangan untuk lembur
        if jam_kerja_per_hari > 8:
            lembur = jam_kerja_per_hari - 8
            gaji_hari_ini = (8 * tarif_per_jam) + (lembur * tarif_per_jam * 1.5)
        else:
            gaji_hari_ini = jam_kerja_per_hari * tarif_per_jam
            
        total_gaji += gaji_hari_ini
    
    return total_gaji

# Input dari pengguna
tarif = float(input("Masukkan tarif gaji per jam: "))
jam_per_hari = float(input("Masukkan jam kerja per hari: "))
total_hari = int(input("Masukkan jumlah hari kerja dalam sebulan: "))

hasil_gaji = hitung_gaji(tarif, jam_per_hari, total_hari)
print(f"Total gaji bulanan Anda adalah: Rp {hasil_gaji:,.0f}")