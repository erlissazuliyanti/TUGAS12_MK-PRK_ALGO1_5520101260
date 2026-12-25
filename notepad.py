NAMA_FILE = "catatan.txt"

def baca_catatan():
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        return []

def tambah_catatan():
    teks = input("Tulis catatan: ").strip()
    if not teks:
        print("Catatan kosong tidak disimpan.")
        return
    with open(NAMA_FILE, "a", encoding="utf-8") as f:
        f.write(teks + "\n")
    print("Catatan ditambahkan.")

def tampilkan_catatan():
    catatan = baca_catatan()
    if not catatan:
        print("Belum ada catatan.")
    for no, baris in enumerate(catatan, 1):
        print(f"{no}. {baris}")

def cari_kata():
    kata = input("Kata yang dicari: ").strip().lower()
    if not kata:
        print("Kata tidak boleh kosong.")
        return
    hasil = [(no, b) for no, b in enumerate(baca_catatan(), 1) if kata in b.lower()]
    if not hasil:
        print("Kata tidak ditemukan.")
    for no, baris in hasil:
        print(f"Baris {no}: {baris}")

def main():
    menu = {"1": tambah_catatan, "2": tampilkan_catatan, "3": cari_kata}
    while True:
        print("\n=== SIMPLE NOTEPAD ===")
        print("1. Tambah  2. Tampilkan  3. Cari  4. Keluar")
        pilih = input("Pilih: ")
        if pilih == "4":
            break
        if pilih in menu:
            menu[pilih]()
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
