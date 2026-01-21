def menu():
    print("\nTo-Do list manager")
    print("1. lihat semua tugas")
    print("2. tambah tugas baru")
    print("3. hapus tugas")
    print("4. keluar")

def lihat_tugas(daftar_tugas):
    if not daftar_tugas:
        print("daftar tugas kosong")
    else:
        print("daftar tugas")
        for indeks, tugas in enumerate(daftar_tugas, start=1):
            print(f"{indeks}. {tugas}")

def tambah_tugas(daftar_tugas):
    tugas_baru = input("masukan tugas baru: ")
    print(f"tugas '{tugas_baru}' berhasil ditambahkan.")

def hapus_tugas(daftar_tugas):
    lihat_tugas(daftar_tugas)
    if daftar_tugas:
        try:
            nomor = int(input("masukan nomor tugas yang ingin dihapus:"))
            if 1 < nomor < len(daftar_tugas):
                tugas_dihapus = daftar_tugas.pop(nomor-1)
                print(f"tugas '{tugas_dihapus}' berhasil dihapus.")
            else:
                print("nomor tugas tidak valid.")
        except ValueError:
            print("mohon masukan nomor yang valid.")

def main():
    daftar_tugas = []
    while True:
        menu()
        pilihan = input("pilih opsi (1-4): ")
        if pilihan == "1":
            lihat_tugas(daftar_tugas)
        if pilihan == "2":
            tambah_tugas(daftar_tugas)
        if pilihan == "3":
            hapus_tugas(daftar_tugas)
        elif pilihan == "4":
            print("keluar dari program. terima kasih!")
        else:
            print("pilihan tidak valid, silakan coba lagi.")

if __name__ == "__main__":
    main()