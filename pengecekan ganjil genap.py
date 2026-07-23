def cek_ganjil_genap(angka):
    if angka % 2 == 0:
        print(f"{angka} adalah angka Genap")
    else:
        print(f"{angka} adalah angka Ganjil")
        
  
while True:
    angka = int(input("Masukkan angka: "))
    cek_ganjil_genap(angka)

    ulang = input("Ingin cek lagi? (y/n): ")

    if ulang.lower() == "n":
        print("Program selesai, Sampai jumpa.")
        break
