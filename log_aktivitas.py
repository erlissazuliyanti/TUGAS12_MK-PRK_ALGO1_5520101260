from datetime import datetime

NAMA_FILE = "log.txt"

def catat_log():
    aktivitas = input("Aktivitas: ").strip()
    if not aktivitas:
        print("Aktivitas tidak boleh kosong.")
        return
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(NAMA_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{waktu}] {aktivitas}\n")
    print("Log tersimpan.")

def lihat_log():
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as f:
            print(f.read(), end="")
    except FileNotFoundError:
        print("Belum ada log.")

while True:
    print("\n=== LOG AKTIVITAS ===")
    print("1. Catat  2. Lihat  3. Keluar")
    pilih = input("Pilih: ")
    if pilih == "1":
        catat_log()
    elif pilih == "2":
        lihat_log()
    elif pilih == "3":
        break
    else:
        print("Pilihan tidak valid.")
