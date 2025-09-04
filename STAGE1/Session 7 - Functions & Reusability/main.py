from utils import konversi_suhu

print("=== Program Konversi Suhu ===")
dari = input("Satuan asal (C/F/K): ")
ke = input("Satuan tujuan (C/F/K): ")

try:
    nilai = float(input("Nilai suhu: "))
    hasil = konversi_suhu(nilai, dari, ke)
    print(
        f"Hasil konversi: {hasil} {ke.upper()}" if "Error" not in str(hasil) else hasil
    )
except ValueError:
    print("Error: input suhu harus berupa angka.")
