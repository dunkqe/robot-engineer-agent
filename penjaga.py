from misteri import baca, buat_robot

def cari_keanehan(robot):
    # setiap keanehan dipasangkan dengan masalah yang bisa menjelaskannya
    a_diam, _, _, mentah = baca(robot, nyala=False)
    a, b, arus_ma, _ = baca(robot, nyala=True)
    keanehan = []

    if arus_ma < 20:
        keanehan.append(("Arus hampir nol", ["Kabel motor lepas", "Pin salah di program C"]))
    if arus_ma > 300:
        keanehan.append(("Arus melonjak", ["Beban berlebih"]))
    if mentah * 0.004 < 5.8:
        keanehan.append(("Tegangan diam rendah", ["Baterai lemah", "Sensor A acak"]))
    if abs(mentah * 0.004 - a_diam) > 0.1:
        keanehan.append(("Data mentah dan program beda", ["Rumus salah di program C"]))
    if b is None:
        keanehan.append(("Sensor B kosong", ["Kabel data sensor lepas", "Alamat salah di program C"]))
    elif abs(a - b) > 0.1:
        keanehan.append(("A dan B berbeda", ["Sambungan buruk", "Sensor A macet", "Sensor A acak"]))
    return keanehan

def periksa(robot, dugaan):
    sisa = []
    for nama, penjelas in cari_keanehan(robot):
        if not any(d in penjelas for d in dugaan):
            sisa.append(nama)
    return sisa

TES_WAJIB = {
    "Kabel motor lepas": "4",
    "Pin salah di program C": "4",
    "Kabel data sensor lepas": "5",
    "Alamat salah di program C": "5",
    "Rumus salah di program C": "6",
    "Sambungan buruk": "3",
    "Sensor A macet": "3",
    "Sensor A acak": "3",
}

def tes_kurang(dugaan, tes_dipakai):
    kurang = []
    for d in dugaan:
        if d in TES_WAJIB and TES_WAJIB[d] not in tes_dipakai:
            kurang.append(TES_WAJIB[d])
    return kurang

def bertentangan(robot, dugaan):
    salah = []
    pin = robot["pin_aktif"]
    alamat = robot["alamat_ditemukan"]

    if "Kabel motor lepas" in dugaan and pin != 25:
        salah.append("Kabel motor lepas")
    if "Pin salah di program C" in dugaan and pin == 25:
        salah.append("Pin salah di program C")
    if "Kabel data sensor lepas" in dugaan and alamat is not None:
        salah.append("Kabel data sensor lepas")
    if "Alamat salah di program C" in dugaan and alamat is None:
        salah.append("Alamat salah di program C")
    return salah

if __name__ == "__main__":
    # Robot dengan dua masalah: baterai lemah + pin salah
    robot = buat_robot(baterai = 5.4, r_baterai = 3.3, arus = 0.002, pin_aktif = 26)
    print("Dugaan 1:", periksa(robot, ["Pin salah di program C"]))
    print("Dugaan 2:", periksa(robot, ["Pin salah di program C", "Baterai lemah"]))
    print("Tanpa tes 4 :", tes_kurang(["Kabel motor lepas"], ["1", "2"]))
    print("Dengan tes 4:", tes_kurang(["Kabel motor lepas"], ["1", "2", "4"]))
    print("Tuduh kabel :", bertentangan(robot, ["Kabel motor lepas"]))
    print("Tuduh pin   :", bertentangan(robot, ["Pin salah di program C"]))