mahasiswa_list = []

def tambah_data():
    nama = input("Masukkan Nama: ").strip()
    umur = input("Masukkan Umur: ").strip()

    if nama == "" or umur == "":
        print("❌ Input tidak boleh kosong!")
        return

    if not umur.isdigit():
        print("❌ Umur harus berupa angka!")
        return

    mahasiswa = {
        "nama": nama,
        "umur": int(umur)
    }

    mahasiswa_list.append(mahasiswa)
    tampilkan_data()


def tampilkan_data():
    if not mahasiswa_list:
        print("Belum ada data.")
        return

    print("\nDaftar Mahasiswa:")
    for i, mhs in enumerate(mahasiswa_list, start=1):
        print(f"{i}. {mhs['nama']} - {mhs['umur']}")


def main():
    while True:
        print("\n=== MENU ===")
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Keluar")

        pilihan = input("Pilih: ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampilkan_data()
        elif pilihan == "3":
            print("Program selesai.")
            break
        else:
            print("❌ Pilihan tidak valid!")


if __name__ == "__main__":
    main()