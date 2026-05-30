# ============================================================
#   Tugas 8 - Looping
#   1. Layout Catur
#   2. Manajemen Aktivitas Harian
# ============================================================


def garis(karakter="=", panjang=55):
    print(karakter * panjang)


# ============================================================
#   PROGRAM 1 - LAYOUT CATUR
# ============================================================

def cetak_papan_catur():
    garis()
    print("   ♟️  PAPAN CATUR 8x8")
    garis()
    print()

    HITAM = "⬛"
    PUTIH = "⬜"

    for baris in range(8):
        for kolom in range(8):
            if (baris + kolom) % 2 == 0:
                print(PUTIH, end="")
            else:
                print(HITAM, end="")
        print()

    print()
    print("  Keterangan:")
    print("  ⬜ = Kotak Putih")
    print("  ⬛ = Kotak Hitam")
    print()


# ============================================================
#   PROGRAM 2 - MANAJEMEN AKTIVITAS
# ============================================================

def input_aktivitas():
    garis()
    print("   📋  MANAJEMEN AKTIVITAS HARIAN")
    garis()
    print()

    daftar_aktivitas = []

    print("Masukkan aktivitas kamu hari ini.")
    print("Ketik 'selesai' jika sudah selesai menginput.\n")

    nomor = 1
    while True:
        aktivitas = input(f"Aktivitas {nomor}: ").strip()

        if aktivitas.lower() == "selesai":
            if len(daftar_aktivitas) == 0:
                print("⚠️  Belum ada aktivitas yang diinput!\n")
                continue
            else:
                break

        if aktivitas == "":
            print("⚠️  Aktivitas tidak boleh kosong, coba lagi.\n")
            continue

        waktu = input(f"   ⏰ Jam berapa aktivitas '{aktivitas}' dilakukan? (contoh: 08:00): ").strip()

        print(f"   🎯 Prioritas aktivitas '{aktivitas}'?")
        print("      1. Tinggi  2. Sedang  3. Rendah")
        pilihan_prioritas = input("      Pilih (1/2/3): ").strip()

        if pilihan_prioritas == "1":
            prioritas = "🔴 Tinggi"
        elif pilihan_prioritas == "2":
            prioritas = "🟡 Sedang"
        elif pilihan_prioritas == "3":
            prioritas = "🟢 Rendah"
        else:
            prioritas = "🟡 Sedang"

        status_input = input(f"   ✅ Apakah '{aktivitas}' sudah selesai? (y/n): ").strip().lower()
        status = "✅ Selesai" if status_input == "y" else "⏳ Belum Selesai"

        daftar_aktivitas.append({
            "nama": aktivitas,
            "waktu": waktu if waktu else "-",
            "prioritas": prioritas,
            "status": status
        })

        print(f"   ➕ Aktivitas '{aktivitas}' berhasil ditambahkan!\n")
        nomor += 1

    return daftar_aktivitas


def cetak_aktivitas(daftar_aktivitas):
    print()
    garis()
    print("   📊  REKAP AKTIVITAS HARI INI")
    garis()
    print()

    total = len(daftar_aktivitas)
    selesai = sum(1 for a in daftar_aktivitas if "Selesai" in a["status"] and "Belum" not in a["status"])
    belum = total - selesai

    for i, aktivitas in enumerate(daftar_aktivitas, start=1):
        print(f"  [{i}] {aktivitas['nama']}")
        print(f"       ⏰ Waktu     : {aktivitas['waktu']}")
        print(f"       🎯 Prioritas : {aktivitas['prioritas']}")
        print(f"       📌 Status    : {aktivitas['status']}")
        print()

    garis("-")
    print(f"  📈 Total Aktivitas  : {total}")
    print(f"  ✅ Selesai          : {selesai}")
    print(f"  ⏳ Belum Selesai    : {belum}")
    garis("-")

    if belum == 0:
        print("\n  🎉 Luar biasa! Semua aktivitas sudah selesai!")
    elif selesai == 0:
        print("\n  💪 Semangat! Mulai kerjakan aktivitasmu hari ini!")
    else:
        persen = int((selesai / total) * 100)
        print(f"\n  💪 Progress kamu hari ini: {persen}% — terus semangat!")
    print()


# ============================================================
#   MAIN
# ============================================================

def main():
    garis()
    print("   🔄  TUGAS 8 - LOOPING")
    garis()
    print()

    cetak_papan_catur()

    daftar = input_aktivitas()
    cetak_aktivitas(daftar)


if __name__ == "__main__":
    main()