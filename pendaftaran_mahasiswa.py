mahasiswa = {}

while True:
    print("\n=== Menu Pendaftaran Mahasiswa ===")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Semua Mahasiswa")
    print("3. Cari Mahasiswa berdasarkan NIM")
    print("4. Hapus Mahasiswa berdasarkan NIM")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        nim = input("Masukkan NIM: ")
        if nim in mahasiswa:
            print("⚠️ NIM sudah terdaftar!")
        else:
            nama = input("Masukkan Nama: ")
            prodi = input("Masukkan Program Studi: ")
            try:
                ipk = float(input("Masukkan IPK: "))
                mahasiswa[nim] = {"Nama": nama, "Prodi": prodi, "IPK": ipk}
                print("✅ Data mahasiswa berhasil ditambahkan.")
            except ValueError:
                print("⚠️ IPK harus berupa angka.")

    elif pilihan == "2":
        if mahasiswa:
            print("\n=== Daftar Mahasiswa ===")
            for nim, data in mahasiswa.items():
                print(f"NIM: {nim}, Nama: {data['Nama']}, Prodi: {data['Prodi']}, IPK: {data['IPK']}")
        else:
            print("Belum ada data mahasiswa.")

    elif pilihan == "3":
        nim_cari = input("Masukkan NIM yang ingin dicari: ")
        if nim_cari in mahasiswa:
            data = mahasiswa[nim_cari]
            print(f"NIM: {nim_cari}, Nama: {data['Nama']}, Prodi: {data['Prodi']}, IPK: {data['IPK']}")
        else:
            print("⚠️ Mahasiswa dengan NIM tersebut tidak ditemukan.")

    elif pilihan == "4":
        nim_hapus = input("Masukkan NIM yang ingin dihapus: ")
        if nim_hapus in mahasiswa:
            del mahasiswa[nim_hapus]
            print("🗑️ Data mahasiswa berhasil dihapus.")
        else:
            print("⚠️ NIM tidak ditemukan.")

    elif pilihan == "5":
        print("Terima kasih! Program selesai.")
        break

    else:
        print("Pilihan tidak valid, coba lagi.")