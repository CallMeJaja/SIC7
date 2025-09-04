def konversi_suhu(nilai, dari, ke):
    dari = dari.lower()
    ke = ke.lower()

    # Validasi satuan
    if dari not in ["c", "f", "k"]:
        return f"Error: satuan asal '{dari}' tidak valid."
    if ke not in ["c", "f", "k"]:
        return f"Error: satuan tujuan '{ke}' tidak valid."

    # Validasi nilai Kelvin
    if dari == "k" and nilai < 0:
        return "Error: nilai Kelvin tidak boleh negatif."

    # Konversi ke Celsius
    if dari == "c":
        celsius = nilai
    elif dari == "f":
        celsius = (nilai - 32) * 5 / 9
    else:
        celsius = nilai - 273.15

    # Konversi ke satuan tujuan
    if ke == "c":
        return celsius
    elif ke == "f":
        return (celsius * 9 / 5) + 32
    else:
        hasil = celsius + 273.15
        return hasil if hasil >= 0 else "Error: hasil konversi Kelvin tidak valid."
