import csv

NAMA_FILE = "nilai.txt"

def input_angka(pesan):
    while True:
        try:
            nilai = float(input(pesan))
            if 0 <= nilai <= 100:
                return nilai
            print("Nilai harus 0 - 100.")
        except ValueError:
            print("Masukkan angka yang valid.")

def tambah_data():
    nama = input("Nama: ").strip()
    if not nama:
        print("Nama tidak boleh kosong.")
        return
    nilai = [input_angka(f"Nilai {i}: ") for i in range(1, 4)]
    with open(NAMA_FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([nama] + nilai)
    print("Data tersimpan.")

def tampilkan_data():
    try:
        with open(NAMA_FILE, "r", newline="", encoding="utf-8") as f:
            print(f"{'Nama':<10}{'N1':>7}{'N2':>7}{'N3':>7}{'Rata':>8}")
            for baris in csv.reader(f):
                nilai = [float(x) for x in baris[1:4]]
                rata = sum(nilai) / len(nilai)
                print(f"{baris[0]:<10}" + "".join(f"{n:>7.1f}" for n in nilai) + f"{rata:>8.2f}")
    except FileNotFoundError:
        print("Belum ada data.")

def main():
    while True:
        print("\n=== SISTEM NILAI ===")
        print("1. Input nilai  2. Lihat rata-rata  3. Keluar")
        pilih = input("Pilih: ")
        if pilih == "1":
            tambah_data()
        elif pilih == "2":
            tampilkan_data()
        elif pilih == "3":
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
