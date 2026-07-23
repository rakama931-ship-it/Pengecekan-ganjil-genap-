def ganjil_genap():
    angka = int(input("Masukkan sebuah angka: "))

    if angka % 2 == 0:
        print(f"{angka} adalah angka Genap")
    else:
        print(f"{angka} adalah angka Ganjil")


def luas_persegi_panjang():
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))

    luas = panjang * lebar
    print(f"Luas persegi panjang = {luas}")


while True:
    print("\n===== MENU =====")
    print("1. Ganjil Genap")
    print("2. Luas Persegi Panjang")
    print("3. Exit")

    pilihan = input("Masukkan pilihan (1/2/3): ")

    if pilihan == "1":
        ganjil_genap()

    elif pilihan == "2":
        luas_persegi_panjang()

    elif pilihan == "3":
        print("Terima kasih, program selesai.")
        break

    else:
        print("Pilihan tidak tersedia.")