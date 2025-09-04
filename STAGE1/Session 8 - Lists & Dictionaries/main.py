# Data awal
siswa = ["Fikri", "Reza", "Jauza", "Teuku", "Anomali"]
nilai_siswa = {
    "Fikri": 85,
    "Reza": 90,
    "Jauza": 78,
    "Teuku": 88,
    "Anomali": 100
}

# Tambah siswa baru dan hapus satu siswa
siswa.append("Susanti")
siswa.remove("Anomali")
print("Daftar siswa:", siswa)

# Akses elemen tertentu dan slicing
print("Siswa pertama:", siswa[0])
print("Siswa terakhir:", siswa[-1])
print("3 siswa terakhir:", siswa[-3:])

# Iterasi dengan index
print("\nDaftar siswa dengan index:")
for i, nama in enumerate(siswa):
    print(f"{i}: {nama}")

# Update dan hapus nilai pada dictionary
nilai_siswa["Reza"] = 99
nilai_siswa.pop("Anomali")
print("\nDictionary nilai siswa:", nilai_siswa)

# Ganti key dictionary (ubah nama siswa)
nilai_siswa["Reza_Ganteng"] = nilai_siswa.pop("Reza")
print("Dictionary setelah ganti nama key:", nilai_siswa)

