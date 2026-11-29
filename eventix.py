from datetime import datetime

BULAN_INDONESIA = {
    "januari": 1,
    "februari": 2,
    "maret": 3,
    "april": 4,
    "mei": 5,
    "juni": 6,
    "juli": 7,
    "agustus": 8,
    "september": 9,
    "oktober": 10,
    "november": 11,
    "desember": 12,
}
NAMA_BULAN_INDONESIA = {
    nomor: nama.capitalize() for nama, nomor in BULAN_INDONESIA.items()
}

info_event = {
    "nama": "Konser Musik josjiss 2026",
    "tanggal": "20 Desember 2026",
    "lokasi": "stadion gelora bangkalan",
}


kelas_tiket = {
    "REG": {
        "nama": "Reguler",
        "harga": 150000,
        "jenis": "standing",
        "stok_total": 12,
        "fnb_tersedia": False,
    },
    "VIP": {
        "nama": "VIP",
        "harga": 300000,
        "jenis": "duduk",
        "stok_total": 8,
        "fnb_tersedia": True,
    },
    "VVIP": {
        "nama": "VVIP",
        "harga": 500000,
        "jenis": "duduk",
        "stok_total": 8,
        "fnb_tersedia": True,
    },
}


denah_kursi = [
    ["O", "O", "O", "O", "O", "O", "O", "O"],
    ["O", "O", "O", "O", "O", "O", "O", "O"],
]


label_baris = ("A", "B")
kelas_baris = ("VIP", "VVIP")


katalog_fnb = {
    "F01": {
        "nama": "Popcorn Caramel",
        "kategori": "Makanan",
        "harga": 25000,
        "stok": 20,
    },
    "M01": {
        "nama": "Ice Lemon Tea",
        "kategori": "Minuman",
        "harga": 15000,
        "stok": 30,
    },
}


data_pesanan = {}


urutan_transaksi = 1000


hitung_pajak = lambda total_bersih: total_bersih * 0.10


def hitung_terjual(id_kelas):
    terjual = 0
    for transaksi in data_pesanan.values():
        if transaksi["status"] == "Aktif" and transaksi["id_kelas"] == id_kelas:
            terjual += transaksi["jumlah_tiket"]
    return terjual


def hitung_kursi_tersedia(id_kelas):
    return sum(
        status_kursi == "O"
        for indeks_baris, baris_kursi in enumerate(denah_kursi)
        if kelas_baris[indeks_baris] == id_kelas
        for status_kursi in baris_kursi
    )


def hitung_total_pendapatan_rekursif(daftar_id_transaksi, indeks=0):
    if indeks >= len(daftar_id_transaksi):
        return 0
    id_transaksi = daftar_id_transaksi[indeks]
    transaksi = data_pesanan[id_transaksi]
    pendapatan_transaksi = (
        transaksi["total_bayar"] if transaksi["status"] == "Aktif" else 0
    )
    return pendapatan_transaksi + hitung_total_pendapatan_rekursif(
        daftar_id_transaksi, indeks + 1
    )


def minta_konfirmasi(pesan):
    while True:
        jawaban = input(pesan).strip().lower()
        if jawaban in ("y", "n"):
            return jawaban == "y"
        print("Pilihan tidak valid! Masukkan 'y' atau 'n'.")


def tampilkan_event_dan_stok():
    print("\n===========================================")
    print("        INFORMASI EVENT & STOK TIKET")
    print("===========================================")
    print("Nama Event :", info_event["nama"])
    print("Tanggal    :", info_event["tanggal"])
    print("Lokasi     :", info_event["lokasi"])
    print("-------------------------------------------")
    print("ID   | Nama Kelas     | Jenis    | Harga     | Total | Terjual | Sisa")
    print("-------------------------------------------")
    for id_kelas, data_kelas in kelas_tiket.items():
        jumlah_terjual = hitung_terjual(id_kelas)
        stok_tersisa = data_kelas["stok_total"] - jumlah_terjual
        if data_kelas["jenis"] == "duduk":
            stok_tersedia_kursi = hitung_kursi_tersedia(id_kelas)
            stok_tersisa = min(stok_tersisa, stok_tersedia_kursi)
        print(
            f"{id_kelas:<4} | {data_kelas['nama']:<14} | "
            f"{data_kelas['jenis']:<8} | Rp{data_kelas['harga']:<7} | "
            f"{data_kelas['stok_total']:<5} | {jumlah_terjual:<7} | "
            f"{stok_tersisa:<4}"
        )
    print("-------------------------------------------")


def parse_tanggal_event(teks_tanggal):
    """Mengurai string tanggal event dan mengembalikan (datetime, jenis_error)."""
    if "-" in teks_tanggal and " " not in teks_tanggal:
        bagian = teks_tanggal.split("-")
        bulan_berupa_angka = True
    elif "/" in teks_tanggal and " " not in teks_tanggal:
        bagian = teks_tanggal.split("/")
        bulan_berupa_angka = True
    else:
        bagian = teks_tanggal.split()
        bulan_berupa_angka = False

    if len(bagian) != 3:
        return None, "format"

    hari_teks, bulan_teks, tahun_teks = bagian
    if bulan_berupa_angka:
        if not bulan_teks.isdigit():
            return None, "format"
        bulan_angka = int(bulan_teks)
        if not (1 <= bulan_angka <= 12):
            return None, "format"
    else:
        bulan_angka = BULAN_INDONESIA.get(bulan_teks.lower())
        if bulan_angka is None:
            return None, "format"

    if (
        not hari_teks.isdigit()
        or not tahun_teks.isdigit()
        or len(tahun_teks) != 4
    ):
        return None, "format"

    try:
        return datetime(int(tahun_teks), bulan_angka, int(hari_teks)), None
    except ValueError:
        return None, "kalender"


def validasi_tanggal_event(teks_tanggal):
    """Memvalidasi tanggal event dan mengembalikan (hasil_format, pesan_error)."""
    tanggal_obj, jenis_error = parse_tanggal_event(teks_tanggal)
    if jenis_error == "format":
        return None, (
            "Format tanggal tidak valid! Gunakan 'DD Bulan YYYY' "
            "(contoh: 20 Desember 2026), 'DD-MM-YYYY', atau 'DD/MM/YYYY'."
        )
    if jenis_error == "kalender":
        return None, (
            "Tanggal tidak ada di kalender! "
            "Periksa kembali jumlah hari pada bulan tersebut."
        )

    if tanggal_obj.date() < datetime.now().date():
        return None, "Tanggal event tidak boleh di masa lampau!"

    hasil = (
        f"{tanggal_obj.day} "
        f"{NAMA_BULAN_INDONESIA[tanggal_obj.month]} "
        f"{tanggal_obj.year}"
    )
    return hasil, None


def kelola_info_event():
    print("\n===========================================")
    print("          KELOLA INFORMASI EVENT")
    print("===========================================")
    print("Tekan Enter jika tidak ingin mengubah data.\n")

    while True:
        nama_baru = input(f"Nama Event [{info_event['nama']}]: ").strip()
        if not nama_baru:
            break
        if any(karakter.isalpha() for karakter in nama_baru):
            break
        print(
            "Nama event tidak valid! Masukkan nama yang mengandung huruf "
            "(bukan angka atau simbol saja)."
        )
    print("Format tanggal: DD Bulan YYYY, DD-MM-YYYY, atau DD/MM/YYYY.")
    while True:
        tanggal_baru = input(f"Tanggal    [{info_event['tanggal']}]: ").strip()
        if not tanggal_baru:
            break
        tanggal_tervalidasi, pesan_error = validasi_tanggal_event(tanggal_baru)
        if tanggal_tervalidasi is not None:
            tanggal_baru = tanggal_tervalidasi
            break
        print(pesan_error)
    while True:
        lokasi_baru = input(f"Lokasi     [{info_event['lokasi']}]: ").strip()
        if not lokasi_baru:
            break
        if any(karakter.isalpha() for karakter in lokasi_baru):
            break
        print(
            "Lokasi tidak valid! Masukkan nama lokasi yang mengandung huruf "
            "(bukan angka atau simbol saja)."
        )

    ada_perubahan = (
        (nama_baru and nama_baru != info_event["nama"])
        or (tanggal_baru and tanggal_baru != info_event["tanggal"])
        or (lokasi_baru and lokasi_baru != info_event["lokasi"])
    )
    if not ada_perubahan:
        print("[INFO] Tidak ada perubahan pada informasi event.")
        return

    if nama_baru:
        info_event["nama"] = nama_baru
    if tanggal_baru:
        info_event["tanggal"] = tanggal_baru
    if lokasi_baru:
        info_event["lokasi"] = lokasi_baru

    print("\n[BERHASIL] Informasi event berhasil diperbarui.")
    print("Nama Event :", info_event["nama"])
    print("Tanggal    :", info_event["tanggal"])
    print("Lokasi     :", info_event["lokasi"])


def ubah_stok_tiket():
    tampilkan_event_dan_stok()
    kelas_standing = [
        id_k
        for id_k, data_k in kelas_tiket.items()
        if data_k["jenis"] == "standing"
    ]
    if not kelas_standing:
        print(
            "Tidak ada kelas bertipe standing. "
            "Stok kelas duduk mengikuti denah kursi."
        )
        return

    daftar_id_standing = "/".join(kelas_standing)
    id_kelas = (
        input(
            "Masukkan ID kelas standing yang stoknya akan diubah "
            f"({daftar_id_standing}): "
        )
        .strip()
        .upper()
    )
    if id_kelas not in kelas_tiket:
        print("ID kelas tidak ditemukan.")
        return
    if kelas_tiket[id_kelas]["jenis"] == "duduk":
        print(
            f"Stok kelas {id_kelas} (bertipe duduk) mengikuti denah kursi. "
            "Gunakan menu Kelola Denah Tempat Duduk untuk mengubah jumlah atau status kursi."
        )
        return

    jumlah_terjual = hitung_terjual(id_kelas)
    print(
        f"Stok total: {kelas_tiket[id_kelas]['stok_total']}, "
        f"tiket aktif terjual: {jumlah_terjual}"
    )
    try:
        stok_baru = int(input("Masukkan stok total baru: "))
    except ValueError:
        print("Stok harus berupa bilangan bulat.")
        return

    if stok_baru < jumlah_terjual:
        print(
            "Stok baru tidak boleh lebih kecil "
            "dari jumlah tiket yang sudah terjual."
        )
        return

    kelas_tiket[id_kelas]["stok_total"] = stok_baru
    print(f"[BERHASIL] Stok kelas {id_kelas} diperbarui menjadi {stok_baru}.")


def sinkronkan_stok_kursi(id_kelas):
    if id_kelas not in kelas_tiket or kelas_tiket[id_kelas]["jenis"] != "duduk":
        return
    stok_sinkron = hitung_kursi_tersedia(id_kelas) + hitung_terjual(id_kelas)
    kelas_tiket[id_kelas]["stok_total"] = stok_sinkron
    print(
        f"[INFO] Stok total kelas {id_kelas} disinkronkan menjadi {stok_sinkron}."
    )


def tampilkan_denah_kursi():
    print("\n===========================================")
    print("        DENAH KURSI EVENT")
    print("===========================================")
    jumlah_kolom_maksimum = max(
        (len(baris_kursi) for baris_kursi in denah_kursi),
        default=0,
    )
    lebar_nama_kelas = max(
        (
            len(kelas_tiket[kelas_baris[i]]["nama"])
            for i in range(len(denah_kursi))
        ),
        default=7,
    )
    lebar_kolom = max(9, len(f"Kolom {jumlah_kolom_maksimum}") + 2)
    indentasi_header = " " * (11 + lebar_nama_kelas)
    judul_kolom = "".join(
        f"{f'Kolom {nomor_kolom}':<{lebar_kolom}}"
        for nomor_kolom in range(1, jumlah_kolom_maksimum + 1)
    )
    print(f"{indentasi_header}{judul_kolom}")
    for indeks_baris, baris_kursi in enumerate(denah_kursi):
        label_baris_kursi = label_baris[indeks_baris]
        nama_kelas = kelas_tiket[kelas_baris[indeks_baris]]["nama"]
        print(
            f"Baris {label_baris_kursi} ({nama_kelas:<{lebar_nama_kelas}}) ",
            end="",
        )
        for status_kursi in baris_kursi:
            print(f"{f'[{status_kursi}]':<{lebar_kolom}}", end="")
        print()
    print("Keterangan: [O] = Kosong | [X] = Terisi/tidak tersedia\n")


def tambah_baris_kursi():
    global label_baris, kelas_baris

    if len(denah_kursi) >= 26:
        print("Denah hanya mendukung label baris A sampai Z.")
        return

    kelas_duduk = [
        id_k
        for id_k, data_k in kelas_tiket.items()
        if data_k["jenis"] == "duduk"
    ]
    if not kelas_duduk:
        print("Tidak ada kelas tiket bertipe duduk.")
        return

    print(
        "Kelas duduk tersedia:",
        ", ".join(
            f"{id_k} ({kelas_tiket[id_k]['nama']})" for id_k in kelas_duduk
        ),
    )
    daftar_kelas_duduk = "/".join(kelas_duduk)
    id_kelas = (
        input(f"Masukkan ID kelas untuk baris baru ({daftar_kelas_duduk}): ")
        .strip()
        .upper()
    )
    if id_kelas not in kelas_tiket:
        print("ID kelas tidak ditemukan.")
        return
    if kelas_tiket[id_kelas]["jenis"] != "duduk":
        print("Baris kursi hanya bisa ditambahkan untuk kelas duduk.")
        return

    try:
        jumlah_kursi = int(input("Masukkan jumlah kursi pada baris baru: "))
    except ValueError:
        print("Jumlah kursi harus berupa bilangan bulat.")
        return
    if jumlah_kursi <= 0:
        print("Jumlah kursi harus lebih dari 0.")
        return

    huruf_baris = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if len(denah_kursi) >= len(huruf_baris):
        print("Jumlah baris kursi sudah mencapai batas maksimal (A-Z).")
        return

    label_baru = huruf_baris[len(denah_kursi)]
    denah_kursi.append(["O"] * jumlah_kursi)
    label_baris = label_baris + (label_baru,)
    kelas_baris = kelas_baris + (id_kelas,)
    print(
        f"[BERHASIL] Baris {label_baru} untuk kelas "
        f"{id_kelas} dengan {jumlah_kursi} kursi ditambahkan."
    )
    sinkronkan_stok_kursi(id_kelas)


def tambah_kursi_pada_baris():
    tampilkan_denah_kursi()
    daftar_baris = "/".join(label_baris)
    label = input(f"Masukkan label baris ({daftar_baris}): ").strip().upper()
    if label not in label_baris:
        print("Baris kursi tidak ditemukan.")
        return

    indeks_baris = label_baris.index(label)
    denah_kursi[indeks_baris].append("O")
    nomor_kursi = len(denah_kursi[indeks_baris])
    print(f"[BERHASIL] Kursi {label}{nomor_kursi} berhasil ditambahkan.")
    sinkronkan_stok_kursi(kelas_baris[indeks_baris])


def ubah_status_kursi():
    tampilkan_denah_kursi()
    kode_kursi = input("Masukkan kode kursi (contoh: A1): ").strip().upper()
    if len(kode_kursi) < 2:
        print("Format kode kursi salah.")
        return

    label = kode_kursi[0]
    if label not in label_baris:
        print("Baris kursi tidak ditemukan.")
        return

    try:
        indeks_kolom = int(kode_kursi[1:]) - 1
    except ValueError:
        print("Nomor kursi harus berupa angka.")
        return

    indeks_baris = label_baris.index(label)
    if indeks_kolom < 0 or indeks_kolom >= len(denah_kursi[indeks_baris]):
        print("Nomor kursi di luar jangkauan.")
        return

    kursi_dipakai = False
    for transaksi in data_pesanan.values():
        if transaksi["status"] == "Aktif":
            for posisi_kursi in transaksi["kursi"]:
                if (
                    posisi_kursi[0] == indeks_baris
                    and posisi_kursi[1] == indeks_kolom
                ):
                    kursi_dipakai = True
                    break
        if kursi_dipakai:
            break
    if kursi_dipakai:
        print(
            "Status kursi tidak dapat diubah karena "
            "sedang digunakan transaksi aktif."
        )
        return

    status_baru = (
        input("Status baru (O=kosong, X=tidak tersedia): ").strip().upper()
    )
    if status_baru not in ("O", "X"):
        print("Status hanya boleh O atau X.")
        return

    denah_kursi[indeks_baris][indeks_kolom] = status_baru
    print(
        f"[BERHASIL] Status kursi {kode_kursi} diubah menjadi {status_baru}."
    )
    sinkronkan_stok_kursi(kelas_baris[indeks_baris])


def hapus_kursi_dari_baris():
    tampilkan_denah_kursi()
    daftar_baris = "/".join(label_baris)
    label = input(f"Masukkan label baris ({daftar_baris}): ").strip().upper()
    if label not in label_baris:
        print("Baris kursi tidak ditemukan.")
        return

    indeks_baris = label_baris.index(label)
    if not denah_kursi[indeks_baris]:
        print("Baris tersebut tidak memiliki kursi.")
        return
    if denah_kursi[indeks_baris][-1] != "O":
        print("Kursi terakhir harus kosong sebelum dihapus.")
        return

    nomor_kursi = len(denah_kursi[indeks_baris])
    punya_riwayat = False
    for transaksi in data_pesanan.values():
        for posisi_kursi in transaksi["kursi"]:
            if (
                posisi_kursi[0] == indeks_baris
                and posisi_kursi[1] == nomor_kursi - 1
            ):
                punya_riwayat = True
                break
        if punya_riwayat:
            break
    if punya_riwayat:
        print(
            "Kursi tersebut tercatat di riwayat transaksi "
            "dan tidak dapat dihapus."
        )
        return

    denah_kursi[indeks_baris].pop()
    print(f"[BERHASIL] Kursi {label}{nomor_kursi} berhasil dihapus.")
    sinkronkan_stok_kursi(kelas_baris[indeks_baris])


def hapus_baris_kursi():
    global label_baris, kelas_baris

    if len(denah_kursi) <= 1:
        print("Denah harus memiliki setidaknya satu baris.")
        return

    indeks_baris = len(denah_kursi) - 1
    label = label_baris[indeks_baris]
    ada_kursi_terisi = False
    for status_kursi in denah_kursi[indeks_baris]:
        if status_kursi != "O":
            ada_kursi_terisi = True
            break
    if ada_kursi_terisi:
        print("Semua kursi pada baris terakhir harus kosong.")
        return

    punya_riwayat = False
    for transaksi in data_pesanan.values():
        for posisi_kursi in transaksi["kursi"]:
            if posisi_kursi[0] == indeks_baris:
                punya_riwayat = True
                break
        if punya_riwayat:
            break
    if punya_riwayat:
        print(
            "Baris tersebut sudah tercatat di riwayat transaksi "
            "dan tidak dapat dihapus."
        )
        return

    id_kelas_dihapus = kelas_baris[indeks_baris]
    jumlah_kursi_baris = len(denah_kursi[indeks_baris])
    if not minta_konfirmasi(
        f"Hapus baris terakhir {label} "
        f"(kelas {id_kelas_dihapus}, {jumlah_kursi_baris} kursi)? (y/n): "
    ):
        print("[INFO] Penghapusan baris dibatalkan.")
        return

    denah_kursi.pop()
    label_baris = label_baris[:-1]
    kelas_baris = kelas_baris[:-1]
    print(f"[BERHASIL] Baris {label} berhasil dihapus.")
    sinkronkan_stok_kursi(id_kelas_dihapus)


def kelola_denah_kursi():
    while True:
        print("\n===========================================")
        print("       KELOLA DENAH KURSI")
        print("===========================================")
        print("1. Lihat denah kursi")
        print("2. Tambah baris kursi")
        print("3. Tambah kursi pada baris")
        print("4. Ubah status kursi")
        print("5. Hapus kursi terakhir pada baris")
        print("6. Hapus baris terakhir")
        print("7. Kembali ke menu utama")

        try:
            pilihan = int(input("Pilih menu pengelolaan (1-7): "))
        except ValueError:
            print("Pilihan harus berupa bilangan bulat.")
            continue

        if pilihan == 1:
            tampilkan_denah_kursi()
        elif pilihan == 2:
            tambah_baris_kursi()
        elif pilihan == 3:
            tambah_kursi_pada_baris()
        elif pilihan == 4:
            ubah_status_kursi()
        elif pilihan == 5:
            hapus_kursi_dari_baris()
        elif pilihan == 6:
            hapus_baris_kursi()
        elif pilihan == 7:
            break
        else:
            print("Menu tidak tersedia. Pilih angka 1-7.")


def tampilkan_katalog_fnb():
    print("\n===========================================")
    print("       KATALOG MAKANAN & MINUMAN (F&B)")
    print("===========================================")
    print("ID   | Nama Item           | Kategori | Harga     | Stok Sisa")
    print("-------------------------------------------")
    for id_item, data_item in katalog_fnb.items():
        print(
            f"{id_item:<4} | {data_item['nama']:<19} | "
            f"{data_item['kategori']:<8} | Rp{data_item['harga']:<7} | "
            f"{data_item['stok']:<9}"
        )
    print("-------------------------------------------")


def buat_id_item_fnb(kategori_item):
    kategori_normal = kategori_item.casefold()
    if kategori_normal == "makanan":
        awalan_id = "F"
    elif kategori_normal == "minuman":
        awalan_id = "M"
    else:
        awalan_id = "X"
        for karakter in kategori_item:
            if karakter.isalnum():
                awalan_id = karakter.upper()
                break

    id_yang_pernah_dipakai = set(katalog_fnb)
    for transaksi in data_pesanan.values():
        for item_pesanan in transaksi["pesanan_fnb"]:
            id_yang_pernah_dipakai.add(item_pesanan["id_item"])

    nomor_id = 1
    while True:
        id_item = f"{awalan_id}{nomor_id:02d}"
        if id_item not in id_yang_pernah_dipakai:
            return id_item
        nomor_id += 1


def tambah_item_fnb():
    nama_item = input("Masukkan nama item: ").strip()
    kategori_item = input("Masukkan kategori item: ").strip()
    if not nama_item or not kategori_item:
        print("Nama dan kategori item tidak boleh kosong.")
        return
    if not any(karakter.isalnum() for karakter in nama_item):
        print("Nama item harus mengandung huruf atau angka.")
        return
    if not any(karakter.isalnum() for karakter in kategori_item):
        print("Kategori item harus mengandung huruf atau angka.")
        return

    try:
        harga_item = int(input("Masukkan harga item: "))
        stok_item = int(input("Masukkan stok awal: "))
    except ValueError:
        print("Harga dan stok harus berupa bilangan bulat.")
        return

    if harga_item <= 0 or stok_item < 0:
        print("Harga harus lebih dari 0 dan stok tidak boleh negatif.")
        return

    id_item = buat_id_item_fnb(kategori_item)
    katalog_fnb[id_item] = {
        "nama": nama_item,
        "kategori": kategori_item,
        "harga": harga_item,
        "stok": stok_item,
    }
    print(
        f"[BERHASIL] Item {nama_item} berhasil ditambahkan "
        f"dengan ID {id_item}."
    )


def ubah_item_fnb():
    if not katalog_fnb:
        print("[INFO] Katalog F&B masih kosong.")
        return
    tampilkan_katalog_fnb()
    id_item = input("Masukkan ID item yang akan diubah: ").strip().upper()
    if id_item not in katalog_fnb:
        print("ID item tidak ditemukan.")
        return

    data_item = katalog_fnb[id_item]
    print("Tekan Enter jika tidak ingin mengubah data.\n")
    nama_item = input(f"Nama [{data_item['nama']}]: ").strip()
    if nama_item and not any(karakter.isalnum() for karakter in nama_item):
        print("Nama item harus mengandung huruf atau angka.")
        return
    kategori_item = input(f"Kategori [{data_item['kategori']}]: ").strip()
    if kategori_item and not any(
        karakter.isalnum() for karakter in kategori_item
    ):
        print("Kategori item harus mengandung huruf atau angka.")
        return
    teks_harga = input(f"Harga [{data_item['harga']}]: ").strip()
    teks_stok = input(f"Stok [{data_item['stok']}]: ").strip()

    try:
        harga_item = int(teks_harga) if teks_harga else data_item["harga"]
        stok_item = int(teks_stok) if teks_stok else data_item["stok"]
    except ValueError:
        print("Harga dan stok harus berupa bilangan bulat.")
        return

    if harga_item <= 0 or stok_item < 0:
        print("Harga harus lebih dari 0 dan stok tidak boleh negatif.")
        return

    ada_perubahan = (
        (nama_item and nama_item != data_item["nama"])
        or (kategori_item and kategori_item != data_item["kategori"])
        or harga_item != data_item["harga"]
        or stok_item != data_item["stok"]
    )
    if not ada_perubahan:
        print("[INFO] Tidak ada perubahan pada item F&B.")
        return

    if nama_item:
        data_item["nama"] = nama_item
    if kategori_item:
        data_item["kategori"] = kategori_item
    data_item["harga"] = harga_item
    data_item["stok"] = stok_item
    print(f"[BERHASIL] Item {id_item} berhasil diperbarui.")


def hapus_item_fnb():
    if not katalog_fnb:
        print("[INFO] Katalog F&B masih kosong.")
        return
    tampilkan_katalog_fnb()
    id_item = input("Masukkan ID item yang akan dihapus: ").strip().upper()
    if id_item not in katalog_fnb:
        print("ID item tidak ditemukan.")
        return

    masih_dipesan = False
    for transaksi in data_pesanan.values():
        if transaksi["status"] == "Aktif":
            for item in transaksi["pesanan_fnb"]:
                if item["id_item"] == id_item:
                    masih_dipesan = True
                    break
        if masih_dipesan:
            break
    if masih_dipesan:
        print(
            "Item masih digunakan oleh transaksi aktif. "
            "Batalkan transaksi terkait sebelum menghapus item."
        )
        return

    if not minta_konfirmasi(
        f"Hapus item {katalog_fnb[id_item]['nama']}? (y/n): "
    ):
        print("[INFO] Penghapusan item dibatalkan.")
        return

    del katalog_fnb[id_item]
    print(f"[BERHASIL] Item {id_item} berhasil dihapus.")


def kelola_katalog_fnb():
    while True:
        print("\n===========================================")
        print("       KELOLA KATALOG F&B")
        print("===========================================")
        print("1. Lihat katalog")
        print("2. Tambah item")
        print("3. Ubah item")
        print("4. Hapus item")
        print("5. Kembali ke menu utama")

        try:
            pilihan = int(input("Pilih menu pengelolaan (1-5): "))
        except ValueError:
            print("Pilihan harus berupa bilangan bulat.")
            continue

        if pilihan == 1:
            tampilkan_katalog_fnb()
        elif pilihan == 2:
            tambah_item_fnb()
        elif pilihan == 3:
            ubah_item_fnb()
        elif pilihan == 4:
            hapus_item_fnb()
        elif pilihan == 5:
            break
        else:
            print("Menu tidak tersedia. Pilih angka 1-5.")


def proses_pemesanan():
    global urutan_transaksi
    print("\n-------------------------------------------")
    print("         FORM PEMESANAN TIKET")
    print("-------------------------------------------")
    try:
        nama_pembeli = input("Masukkan Nama Pembeli: ").strip()
        if nama_pembeli == "":
            print("Nama pembeli tidak boleh kosong!")
            return

        nama_valid = True
        ada_huruf = False
        for karakter in nama_pembeli:
            if karakter.isalpha():
                ada_huruf = True
            elif karakter not in (" ", ".", "'", "-"):
                nama_valid = False
                break
        if not nama_valid or not ada_huruf:
            print(
                "Nama pembeli hanya boleh berisi huruf dan "
                "tanda baca nama (spasi, titik, apostrof, atau tanda hubung)!"
            )
            return

        tampilkan_event_dan_stok()
        daftar_id_kelas = "/".join(kelas_tiket)
        id_kelas = (
            input(f"Masukkan ID Kelas Tiket ({daftar_id_kelas}): ")
            .strip()
            .upper()
        )
        if id_kelas not in kelas_tiket:
            print("ID Kelas tiket tidak valid!")
            return

        data_kelas = kelas_tiket[id_kelas]
        terjual = hitung_terjual(id_kelas)
        sisa_stok = data_kelas["stok_total"] - terjual
        if data_kelas["jenis"] == "duduk":
            sisa_stok = min(sisa_stok, hitung_kursi_tersedia(id_kelas))

        if sisa_stok <= 0:
            print("Stok tiket untuk kelas ini sudah habis!")
            return

        while True:
            try:
                jumlah_tiket = int(
                    input(f"Masukkan Jumlah Tiket (Sisa stok: {sisa_stok}): ")
                )
            except ValueError:
                print("Jumlah tiket harus berupa bilangan bulat!")
                continue
            if 1 <= jumlah_tiket <= sisa_stok:
                break
            print(f"Jumlah tiket harus antara 1 sampai {sisa_stok}!")

        daftar_kursi_dipilih = []
        if data_kelas["jenis"] == "duduk":
            tampilkan_denah_kursi()
            print(f"Pilih {jumlah_tiket} kursi untuk kelas {data_kelas['nama']}:")
            jumlah_kursi_terpilih = 0
            while jumlah_kursi_terpilih < jumlah_tiket:
                kode_kursi = (
                    input(
                        f"Masukkan Kode Kursi ke-{jumlah_kursi_terpilih + 1} "
                        "(contoh: A1, B3): "
                    )
                    .strip()
                    .upper()
                )
                if len(kode_kursi) < 2:
                    print("Format kode kursi salah!")
                    continue

                label_baris_kursi = kode_kursi[0]
                try:
                    indeks_kolom = int(kode_kursi[1:]) - 1
                except ValueError:
                    print("Nomor kolom kursi harus angka!")
                    continue

                if label_baris_kursi not in label_baris:
                    print("Baris kursi tidak ditemukan!")
                    continue

                indeks_baris = label_baris.index(label_baris_kursi)
                if (
                    indeks_kolom < 0
                    or indeks_kolom >= len(denah_kursi[indeks_baris])
                ):
                    print("Indeks kolom kursi di luar jangkauan!")
                    continue

                if kelas_baris[indeks_baris] != id_kelas:
                    nama_kelas_baris = kelas_tiket[
                        kelas_baris[indeks_baris]
                    ]["nama"]
                    print(
                        f"Kursi {kode_kursi} berada di area "
                        f"{nama_kelas_baris}, bukan {data_kelas['nama']}!"
                    )
                    continue

                sudah_dipilih = False
                for kursi in daftar_kursi_dipilih:
                    if kursi[2] == kode_kursi:
                        sudah_dipilih = True
                        break
                if (
                    denah_kursi[indeks_baris][indeks_kolom] == "X"
                    or sudah_dipilih
                ):
                    print(
                        f"Kursi {kode_kursi} sudah terisi "
                        "atau sudah dipilih pada pesanan ini!"
                    )
                    continue

                daftar_kursi_dipilih.append(
                    (indeks_baris, indeks_kolom, kode_kursi)
                )
                jumlah_kursi_terpilih += 1

        pesanan_fnb = []
        if data_kelas["fnb_tersedia"]:
            tampilkan_katalog_fnb()
            if minta_konfirmasi("Apakah pembeli ingin menambah F&B? (y/n): "):
                while True:
                    id_item_fnb = (
                        input(
                            "Masukkan ID F&B (atau tekan Enter untuk selesai): "
                        )
                        .strip()
                        .upper()
                    )
                    if id_item_fnb == "":
                        break
                    if id_item_fnb not in katalog_fnb:
                        print("ID F&B tidak ditemukan!")
                        continue

                    data_item = katalog_fnb[id_item_fnb]
                    item_terpesan = None
                    for item in pesanan_fnb:
                        if item["id_item"] == id_item_fnb:
                            item_terpesan = item
                            break
                    sisa_stok_fnb = data_item["stok"] - (
                        item_terpesan["jumlah"] if item_terpesan else 0
                    )
                    if sisa_stok_fnb <= 0:
                        print(
                            "Stok F&B tersebut sedang habis atau "
                            "seluruhnya sudah dipilih!"
                        )
                        continue

                    try:
                        jumlah_item = int(
                            input(
                                f"Masukkan Jumlah {data_item['nama']} "
                                f"(Stok: {sisa_stok_fnb}): "
                            )
                        )
                    except ValueError:
                        print(
                            "Jumlah item F&B harus berupa bilangan bulat!"
                        )
                        continue
                    if jumlah_item <= 0 or jumlah_item > sisa_stok_fnb:
                        print(
                            "Jumlah tidak valid atau melebihi stok yang tersedia!"
                        )
                        continue

                    if item_terpesan:
                        item_terpesan["jumlah"] += jumlah_item
                    else:
                        pesanan_fnb.append(
                            {
                                "id_item": id_item_fnb,
                                "nama": data_item["nama"],
                                "jumlah": jumlah_item,
                                "harga": data_item["harga"],
                            }
                        )
                    print(
                        f"[OK] {data_item['nama']} x{jumlah_item} "
                        "berhasil ditambahkan."
                    )
        else:
            kelas_fnb = ", ".join(
                id_k
                for id_k, data_k in kelas_tiket.items()
                if data_k["fnb_tersedia"]
            )
            if kelas_fnb:
                print(f"[INFO] F&B hanya tersedia untuk kelas {kelas_fnb}.")
            else:
                print("[INFO] Layanan F&B tidak tersedia untuk kelas mana pun.")

        subtotal_tiket = data_kelas["harga"] * jumlah_tiket
        subtotal_fnb = 0
        for pesanan_item in pesanan_fnb:
            subtotal_fnb += pesanan_item["harga"] * pesanan_item["jumlah"]

        pajak = hitung_pajak(subtotal_tiket + subtotal_fnb)
        total_akhir = subtotal_tiket + subtotal_fnb + pajak

        print("\n===========================================")
        print("          RINGKASAN PESANAN")
        print("===========================================")
        print("Pembeli        :", nama_pembeli)
        print("Kelas Tiket    :", data_kelas["nama"], f"x{jumlah_tiket}")
        if data_kelas["jenis"] == "duduk":
            teks_kursi = ", ".join(
                kursi[2] for kursi in daftar_kursi_dipilih
            )
            print("Kursi          :", teks_kursi)
        if pesanan_fnb:
            daftar_item_fnb = ", ".join(
                f"{data_item['nama']} (x{data_item['jumlah']})"
                for data_item in pesanan_fnb
            )
            print("F&B            :", daftar_item_fnb)
        print(f"Subtotal Tiket : Rp{subtotal_tiket}")
        print(f"Subtotal F&B   : Rp{subtotal_fnb}")
        print(f"Pajak (10%)    : Rp{pajak:.0f}")
        print(f"TOTAL BAYAR    : Rp{total_akhir:.0f}")
        print("===========================================")

        if not minta_konfirmasi("Simpan dan Konfirmasi Pesanan? (y/n): "):
            print("[CANCEL] Pesanan dibatalkan sebelum disimpan.")
            return

        for indeks_baris, indeks_kolom, _ in daftar_kursi_dipilih:
            denah_kursi[indeks_baris][indeks_kolom] = "X"

        for pesanan_item in pesanan_fnb:
            katalog_fnb[pesanan_item["id_item"]]["stok"] -= pesanan_item[
                "jumlah"
            ]

        urutan_transaksi += 1
        id_transaksi = "TRX" + str(urutan_transaksi)
        data_pesanan[id_transaksi] = {
            "pembeli": nama_pembeli,
            "id_kelas": id_kelas,
            "jumlah_tiket": jumlah_tiket,
            "kursi": daftar_kursi_dipilih,
            "pesanan_fnb": pesanan_fnb,
            "total_bayar": total_akhir,
            "status": "Aktif",
        }

        print(
            "\n[BERHASIL] Transaksi Berhasil disimpan dengan ID: "
            f"{id_transaksi}\n"
        )

    except ValueError:
        print("Input harus berupa bilangan bulat/angka yang sesuai!")
    except KeyError as kesalahan_kunci:
        print("Kesalahan data/kunci:", kesalahan_kunci)
    except IndexError:
        print("Indeks denah kursi di luar batas jangkauan!")


def cari_dan_batal_transaksi():
    print("\n-------------------------------------------")
    print("      PENCARIAN & PEMBATALAN TRANSAKSI")
    print("-------------------------------------------")
    if not data_pesanan:
        print("[INFO] Belum ada transaksi tersimpan.")
        return

    print("Daftar Transaksi:")
    for id_trx, trx in data_pesanan.items():
        print(
            f"- {id_trx} | Pembeli: {trx['pembeli']:<12} | Status: {trx['status']}"
        )

    try:
        id_transaksi = (
            input("\nMasukkan Nomor TRX (contoh TRX1001): ").strip().upper()
        )

        transaksi = data_pesanan[id_transaksi]

        print("\n--- Detail Transaksi ---")
        print("ID Transaksi   :", id_transaksi)
        print("Nama Pembeli   :", transaksi["pembeli"])
        print(
            "Kelas Tiket    :",
            kelas_tiket[transaksi["id_kelas"]]["nama"],
            f"x{transaksi['jumlah_tiket']}",
        )
        if transaksi["kursi"]:
            teks_kursi = ", ".join(
                kursi[2] for kursi in transaksi["kursi"]
            )
            print("Kursi          :", teks_kursi)
        if transaksi["pesanan_fnb"]:
            daftar_item_fnb = ", ".join(
                f"{item['nama']} (x{item['jumlah']})"
                for item in transaksi["pesanan_fnb"]
            )
            print("F&B            :", daftar_item_fnb)
        print("Status         :", transaksi["status"])
        print("Total Biaya    :", f"Rp{transaksi['total_bayar']:.0f}")

        if transaksi["status"] == "Dibatalkan":
            print("[INFO] Pesanan ini sudah pernah dibatalkan sebelumnya.")
            return

        if minta_konfirmasi("\nApakah ingin membatalkan pesanan ini? (y/n): "):
            for indeks_baris, indeks_kolom, _ in transaksi["kursi"]:
                denah_kursi[indeks_baris][indeks_kolom] = "O"

            for pesanan_item in transaksi["pesanan_fnb"]:
                katalog_fnb[pesanan_item["id_item"]]["stok"] += pesanan_item[
                    "jumlah"
                ]

            transaksi["status"] = "Dibatalkan"
            print(
                f"[BERHASIL] Pesanan {id_transaksi} berhasil dibatalkan. "
                "Stok dan kursi telah dikembalikan."
            )

    except KeyError:
        print("Nomor TRX tidak ditemukan dalam database!")


def tampilkan_statistik_ringkasan():
    print("\n===========================================")
    print("       RINGKASAN EVENT & STATISTIK")
    print("===========================================")
    jumlah_transaksi = len(data_pesanan)
    print("Total Riwayat Transaksi :", jumlah_transaksi)

    if jumlah_transaksi == 0:
        print("Belum ada transaksi aktif.")
        return

    daftar_id_transaksi = tuple(data_pesanan.keys())

    total_pendapatan = hitung_total_pendapatan_rekursif(daftar_id_transaksi)
    print(f"Total Pendapatan (Aktif): Rp{total_pendapatan:.0f}")

    print("\nRiwayat Semua Transaksi:")
    for id_transaksi, transaksi in data_pesanan.items():
        print(
            f"- {id_transaksi} | Pembeli: {transaksi['pembeli']:<12} | "
            f"Total: Rp{transaksi['total_bayar']:<8.0f} | "
            f"Status: {transaksi['status']}"
        )
    print("-------------------------------------------")


def jalankan_program():
    while True:
        print("\n===========================================")
        print("      ADMIN EVENTTIX  ")
        print("===========================================")
        print("1. Lihat Info Event & Stok Tiket")
        print("2. Lihat Denah Tempat Duduk (Grid 2D)")
        print("3. Lihat Katalog F&B")
        print("4. Pemesanan Tiket Baru")
        print("5. Cari / Batalkan Pesanan (TRX)")
        print("6. Lihat Ringkasan & Statistik Event")
        print("7. Kelola Katalog F&B")
        print("8. Ubah Stok Tiket")
        print("9. Kelola Denah Tempat Duduk")
        print("10. Kelola Info Event")
        print("11. Keluar Program")

        try:
            pilihan_menu = int(input("Pilih Menu (1-11): "))
            if pilihan_menu == 1:
                tampilkan_event_dan_stok()
            elif pilihan_menu == 2:
                tampilkan_denah_kursi()
            elif pilihan_menu == 3:
                tampilkan_katalog_fnb()
            elif pilihan_menu == 4:
                proses_pemesanan()
            elif pilihan_menu == 5:
                cari_dan_batal_transaksi()
            elif pilihan_menu == 6:
                tampilkan_statistik_ringkasan()
            elif pilihan_menu == 7:
                kelola_katalog_fnb()
            elif pilihan_menu == 8:
                ubah_stok_tiket()
            elif pilihan_menu == 9:
                kelola_denah_kursi()
            elif pilihan_menu == 10:
                kelola_info_event()
            elif pilihan_menu == 11:
                print(
                    "\nTerima kasih telah menggunakan "
                    "EventTix Admin CLI. Sampai jumpa!"
                )
                break
            else:
                print("Menu tidak tersedia! Pilih angka 1-11.")
        except ValueError:
            print("Input harus berupa bilangan bulat angka!")


if __name__ == "__main__":
    try:
        jalankan_program()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram dihentikan oleh pengguna. Sampai jumpa!")
