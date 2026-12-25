import csv

NAMA_FILE = "inventori.txt"

def input_bulat(pesan):
    while True:
        teks = input(pesan).strip()
        if teks.isdecimal():
            return int(teks)
        print("Masukkan bilangan bulat 0 atau lebih.")

def tambah_barang():
    nama = input("Nama barang: ").strip()
    if not nama:
        print("Nama tidak boleh kosong.")
        return
    jumlah = input_bulat("Jumlah: ")
    harga = input_bulat("Harga satuan: ")
    with open(NAMA_FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([nama, jumlah, harga])
    print("Barang tersimpan.")

def lihat_barang():
    try:
        with open(NAMA_FILE, "r", newline="", encoding="utf-8") as f:
            total = 0
            print(f"{'Barang':<12}{'Jumlah':>7}{'Harga':>10}{'Subtotal':>11}")
            for nama, jumlah, harga in csv.reader(f):
                subtotal = int(jumlah) * int(harga)
                total += subtotal
                print(f"{nama:<12}{jumlah:>7}{harga:>10}{subtotal:>11}")
            print(f"Total nilai persediaan: {total}")
    except FileNotFoundError:
        print("Belum ada data.")

while True:
    print("\n=== INVENTORI ===")
    print("1. Tambah  2. Lihat  3. Keluar")
    pilih = input("Pilih: ")
    if pilih == "1":
        tambah_barang()
    elif pilih == "2":
        lihat_barang()
    elif pilih == "3":
        break
    else:
        print("Pilihan tidak valid.")
