def hitung_statistik(angka_list):
    total = sum(angka_list)
    rata_rata = total / len(angka_list)
    maksimum = max(angka_list)
    minimum = min(angka_list)
    genap = len([x for x in angka_list if x % 2 == 0])
    ganjil = len([x for x in angka_list if x % 2 != 0])

    return {
        "Rata-rata": rata_rata,
        "Maksimum": maksimum,
        "Minimum": minimum,
        "Jumlah Angka": len(angka_list),
        "Angka Genap": genap,
        "Angka Ganjil": ganjil
    }

try:
    data_input = input("Masukkan daftar angka (pisahkan dengan koma): ")
    angka_list = [float(x.strip()) for x in data_input.split(",")]

    hasil = hitung_statistik(angka_list)

    print("\n=== Hasil Statistik ===")
    for k, v in hasil.items():
        print(f"{k}: {v}")
except ValueError:
    print("⚠️ Input tidak valid. Pastikan hanya memasukkan angka yang dipisahkan koma.")