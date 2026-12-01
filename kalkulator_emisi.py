"""
KALKULATOR KONSUMSI LISTRIK & EFISIENSI ALAT ELEKTRONIK
Materi: input/output, percabangan, perulangan, list, subprogram.

Alur:
  1. Pilih alat -> input watt, jam pakai, hari pakai, jumlah
  2. Hitung kWh dan biaya
  3. Jika AC     -> efisiensi dari suhu real vs suhu remot
     Jika bukan  -> efisiensi dari panas buang (suhu permukaan kamera infrared)
  4. Tampilkan skor + warna + saran
"""

# ---------------------------------------------------------------
# KONSTANTA
# ---------------------------------------------------------------
SIGMA = 5.67e-8          # konstanta Stefan-Boltzmann (W/m2.K4)
TARIF_CONTOH = 1444.70   # contoh tarif PLN (Rp/kWh), ganti sesuai tagihan
SELISIH_AC_MAKS = 5.0    # selisih suhu (derajat C) yang dianggap skor 0%

# Daftar alat: [nama, kategori, watt tipikal]
# kategori "AC" -> pakai suhu real vs remot, "LAIN" -> pakai infrared
DAFTAR_ALAT = [
    ["AC", "AC", 400],
    ["TV", "LAIN", 100],
    ["Laptop / charger", "LAIN", 65],
    ["Toaster", "LAIN", 800],
    ["Setrika", "LAIN", 350],
]


# ---------------------------------------------------------------
# SUBPROGRAM: INPUT
# ---------------------------------------------------------------
def input_angka(pesan, minimum):
    """Minta angka dari user, ulangi sampai valid dan >= minimum."""
    while True:
        teks = input(pesan)
        try:
            nilai = float(teks.replace(",", "."))
        except ValueError:
            print("  [!] Input harus berupa angka.")
            continue
        if nilai < minimum:
            print("  [!] Nilai tidak boleh kurang dari", minimum)
            continue
        return nilai


def input_pilihan(pesan, jumlah_pilihan):
    """Minta nomor pilihan 1..jumlah_pilihan."""
    while True:
        nilai = input_angka(pesan, 1)
        if nilai > jumlah_pilihan or nilai != int(nilai):
            print("  [!] Pilih nomor 1 sampai", jumlah_pilihan)
            continue
        return int(nilai)


# ---------------------------------------------------------------
# SUBPROGRAM: TAMPILAN (prosedur, tidak mengembalikan nilai)
# ---------------------------------------------------------------
def tampil_judul():
    print("=" * 56)
    print("  KALKULATOR KONSUMSI LISTRIK & EFISIENSI ALAT")
    print("=" * 56)


def tampil_menu_alat():
    print("\nPilih alat elektronik:")
    for i in range(len(DAFTAR_ALAT)):
        nama = DAFTAR_ALAT[i][0]
        watt = DAFTAR_ALAT[i][2]
        print(" ", i + 1, ".", nama, "(+-", watt, "W)")


def tampil_hasil_alat(nama, kwh, biaya, skor, warna, kelas):
    print("\n  --- HASIL:", nama, "---")
    print("  Konsumsi    :", round(kwh, 2), "kWh/bulan")
    print("  Biaya       : Rp", format(round(biaya), ","), "/bulan")
    print("  Efisiensi   :", round(skor, 1), "%")
    print("  Status      :", warna, "-", kelas)


# ---------------------------------------------------------------
# SUBPROGRAM: PERHITUNGAN KONSUMSI (fungsi)
# ---------------------------------------------------------------
def hitung_kwh(watt, jam_per_hari, hari_per_bulan, jumlah):
    """kWh per bulan = watt x jam x hari x jumlah / 1000"""
    return watt * jam_per_hari * hari_per_bulan * jumlah / 1000


def hitung_biaya(kwh, tarif):
    """Biaya = kWh x tarif per kWh"""
    return kwh * tarif


# ---------------------------------------------------------------
# SUBPROGRAM: PERHITUNGAN PANAS BUANG (untuk alat non-AC)
# ---------------------------------------------------------------
def hitung_luas_balok(p_cm, l_cm, t_cm):
    """Luas permukaan balok (cm) -> hasil dalam m2."""
    luas_cm2 = 2 * (p_cm * l_cm + p_cm * t_cm + l_cm * t_cm)
    return luas_cm2 / 10000


def hitung_q_konveksi(h, luas, t_permukaan, t_ruangan):
    """Q_conv = h x A x (T_permukaan - T_ruangan)  [Watt]"""
    return h * luas * (t_permukaan - t_ruangan)


def hitung_q_radiasi(emisivitas, luas, t_permukaan, t_ruangan):
    """Q_rad = e x sigma x A x (Ts^4 - Ta^4), suhu dalam Kelvin [Watt]"""
    ts = t_permukaan + 273.15
    ta = t_ruangan + 273.15
    return emisivitas * SIGMA * luas * (ts ** 4 - ta ** 4)


def hitung_efisiensi_dari_panas(watt, q_buang):
    """Efisiensi (%) = (P_masuk - Q_buang) / P_masuk x 100. Dibatasi 0-100."""
    if watt <= 0:
        return 0.0
    eta = (watt - q_buang) / watt * 100
    if eta < 0:
        eta = 0.0
    if eta > 100:
        eta = 100.0
    return eta


# ---------------------------------------------------------------
# SUBPROGRAM: PERHITUNGAN EFISIENSI AC
# ---------------------------------------------------------------
def hitung_skor_ac(suhu_real, suhu_remot):
    """
    Skor AC dari selisih suhu ruangan asli vs setpoint remot.
    Selisih 0 -> 100%, selisih >= SELISIH_AC_MAKS -> 0%.
    Jika suhu real <= remot, AC dianggap berhasil mencapai target (100%).
    """
    selisih = suhu_real - suhu_remot
    if selisih <= 0:
        return 100.0
    skor = 100 - (selisih / SELISIH_AC_MAKS * 100)
    if skor < 0:
        skor = 0.0
    return skor


# ---------------------------------------------------------------
# SUBPROGRAM: KLASIFIKASI & SARAN
# ---------------------------------------------------------------
def tentukan_warna(skor):
    """Mengembalikan (warna, kelas) berdasarkan skor efisiensi."""
    if skor < 50:
        return "MERAH", "Boros"
    elif skor < 70:
        return "ORANYE", "Kurang efisien"
    elif skor <= 90:
        return "KUNING", "Cukup efisien"
    else:
        return "HIJAU", "Efisien"


def beri_saran(kategori, skor, kwh):
    """Mengembalikan list saran berdasarkan kategori dan skor."""
    saran = []
    if kategori == "AC":
        if skor < 70:
            saran.append("Bersihkan filter AC dan cek freon.")
            saran.append("Pastikan PK AC sesuai luas ruangan.")
            saran.append("Tutup pintu/jendela saat AC menyala.")
        saran.append("Set suhu 24-26 C, jangan terlalu rendah.")
    else:
        if skor < 70:
            saran.append("Alat banyak membuang panas: cek ventilasi/kebersihan.")
            saran.append("Pertimbangkan ganti alat dengan label hemat energi.")
        if kwh > 50:
            saran.append("Konsumsi besar: kurangi jam pemakaian jika bisa.")
    if len(saran) == 0:
        saran.append("Kondisi alat sudah baik, pertahankan.")
    return saran


# ---------------------------------------------------------------
# SUBPROGRAM: PROSES SATU ALAT
# ---------------------------------------------------------------
def minta_data_non_ac():
    """Tanya data infrared dan hitung skor efisiensi alat non-AC. Return skor."""
    print("\n  Data kamera infrared (ukur di BODY LUAR alat saat sudah stabil):")
    t_permukaan = input_angka("  Suhu permukaan alat (C): ", 0)
    t_ruangan = input_angka("  Suhu ruangan (C): ", 0)

    print("  Dimensi alat (cm):")
    p = input_angka("    Panjang: ", 0.1)
    l = input_angka("    Lebar  : ", 0.1)
    t = input_angka("    Tinggi : ", 0.1)
    luas = hitung_luas_balok(p, l, t)

    print("  Kondisi udara sekitar alat:")
    print("    1. Udara diam (h = 8)")
    print("    2. Ada kipas / aliran udara (h = 25)")
    pilihan = input_pilihan("  Pilih (1/2): ", 2)
    if pilihan == 1:
        h = 8
    else:
        h = 25

    emisivitas = input_angka("  Emisivitas permukaan (0.1-1, plastik/cat = 0.9): ", 0.1)
    if emisivitas > 1:
        emisivitas = 1.0
    return t_permukaan, t_ruangan, luas, h, emisivitas


def proses_alat(tarif):
    """Proses satu alat. Mengembalikan [nama, kwh, biaya, skor]."""
    tampil_menu_alat()
    nomor = input_pilihan("Nomor alat: ", len(DAFTAR_ALAT))
    nama = DAFTAR_ALAT[nomor - 1][0]
    kategori = DAFTAR_ALAT[nomor - 1][1]
    watt_default = DAFTAR_ALAT[nomor - 1][2]

    print("\nData pemakaian", nama)
    watt = input_angka("  Daya (Watt) [tipikal " + str(watt_default) + "]: ", 1)
    jam = input_angka("  Jam pakai per hari: ", 0)
    while jam > 24:
        print("  [!] Maksimal 24 jam per hari.")
        jam = input_angka("  Jam pakai per hari: ", 0)
    hari = input_angka("  Hari pakai per bulan (1-31): ", 1)
    while hari > 31:
        print("  [!] Maksimal 31 hari.")
        hari = input_angka("  Hari pakai per bulan (1-31): ", 1)
    jumlah = input_angka("  Jumlah unit: ", 1)

    kwh = hitung_kwh(watt, jam, hari, jumlah)
    biaya = hitung_biaya(kwh, tarif)

    if kategori == "AC":
        print("\n  Data suhu AC:")
        suhu_remot = input_angka("  Suhu di remot / setpoint (C): ", 0)
        suhu_real = input_angka("  Suhu ruangan sebenarnya (C): ", 0)
        skor = hitung_skor_ac(suhu_real, suhu_remot)
    else:
        t_perm, t_ruang, luas, h, eps = minta_data_non_ac()
        q_conv = hitung_q_konveksi(h, luas, t_perm, t_ruang)
        q_rad = hitung_q_radiasi(eps, luas, t_perm, t_ruang)
        q_buang = q_conv + q_rad
        print("\n  Panas konveksi :", round(q_conv, 2), "W")
        print("  Panas radiasi  :", round(q_rad, 2), "W")
        print("  Total panas buang:", round(q_buang, 2), "W")
        skor = hitung_efisiensi_dari_panas(watt, q_buang)

    warna, kelas = tentukan_warna(skor)
    tampil_hasil_alat(nama, kwh, biaya, skor, warna, kelas)

    print("  Saran:")
    daftar_saran = beri_saran(kategori, skor, kwh)
    for s in daftar_saran:
        print("   -", s)

    return [nama, kwh, biaya, skor]


# ---------------------------------------------------------------
# SUBPROGRAM: RINGKASAN
# ---------------------------------------------------------------
def tampil_ringkasan(hasil):
    """hasil = list of [nama, kwh, biaya, skor]"""
    print("\n" + "=" * 56)
    print("  RINGKASAN")
    print("=" * 56)
    total_kwh = 0
    total_biaya = 0
    boros_nama = ""
    boros_kwh = -1
    for item in hasil:
        warna, kelas = tentukan_warna(item[3])
        print(" ", item[0], "|", round(item[1], 1), "kWh | Rp",
              format(round(item[2]), ","), "|", round(item[3]), "% |", warna)
        total_kwh = total_kwh + item[1]
        total_biaya = total_biaya + item[2]
        if item[1] > boros_kwh:
            boros_kwh = item[1]
            boros_nama = item[0]
    print("-" * 56)
    print("  Total konsumsi :", round(total_kwh, 2), "kWh/bulan")
    print("  Total biaya    : Rp", format(round(total_biaya), ","), "/bulan")
    print("  Paling boros   :", boros_nama, "(", round(boros_kwh, 1), "kWh )")


# ---------------------------------------------------------------
# PROGRAM UTAMA
# ---------------------------------------------------------------
def main():
    tampil_judul()
    print("Catatan: hasil efisiensi non-AC adalah ESTIMASI dari suhu permukaan.")
    tarif = input_angka("\nTarif listrik Rp/kWh (contoh " + str(TARIF_CONTOH) + "): ", 1)

    hasil = []
    lagi = "y"
    while lagi == "y":
        data = proses_alat(tarif)
        hasil.append(data)
        lagi = input("\nTambah alat lain? (y/n): ").lower()

    tampil_ringkasan(hasil)
    print("\nTerima kasih!")


main()