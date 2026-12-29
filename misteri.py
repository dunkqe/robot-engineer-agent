import random
from robot import ukur


def buat_robot(**perubahan):
    robot = {
        "baterai": 6.1, "r_baterai": 2.2, "r_sambungan": 0.0, "arus": 0.18,
        "a_macet": False, "a_acak": False,
        "pin_aktif": 25, "skala": 0.004,
        "alamat_program": 0x40, "alamat_ditemukan": 0x40,
    }
    robot.update(perubahan)
    return robot


MASALAH = {
    "Normal": buat_robot(),
    "Baterai lemah": buat_robot(baterai=5.4, r_baterai=3.3, arus=0.15),
    "Sambungan buruk": buat_robot(r_sambungan=1.0),
    "Beban berlebih": buat_robot(arus=0.42),
    "Kabel motor lepas": buat_robot(arus=0.002),
    "Sensor A macet": buat_robot(a_macet=True),
    "Sensor A acak": buat_robot(a_acak=True),
    "Kabel data sensor lepas": buat_robot(alamat_ditemukan=None),
    "Pin salah di program C": buat_robot(arus=0.002, pin_aktif=26),
    "Rumus salah di program C": buat_robot(skala=0.002),
    "Alamat salah di program C": buat_robot(alamat_program=0x41),
}

TES = {
    "1": "Ukur saat motor diam",
    "2": "Ukur saat motor menyala",
    "3": "Baca sensor A 5 kali (motor diam)",
    "4": "Cek pin motor",
    "5": "Pindai alamat sensor B",
    "6": "Lihat data mentah sensor A",
}


def baca(robot, nyala, geser=None):
    arus = robot["arus"] if nyala else 0
    a, b, arus_ma = ukur(robot["baterai"], robot["r_baterai"], robot["r_sambungan"], arus)
    if robot["a_macet"]:
        a = robot["baterai"]
    if robot["a_acak"]:
        a += random.choice([-0.7, -0.4, 0.4, 0.7]) if geser is None else geser
    if robot["alamat_ditemukan"] != robot["alamat_program"]:
        b = None
    else:
        b = round(round(b / 0.004) * robot["skala"], 1)
    mentah = round(a / 0.004)
    a = round(mentah * robot["skala"], 1)
    return a, b, arus_ma, mentah


def baca_a_5_kali(robot):
    geser = random.sample([-0.7, -0.4, 0.0, 0.4, 0.7], 5)
    return [baca(robot, False, g)[0] for g in geser]


def jalankan_tes(robot, nomor):
    if nomor in ("1", "2"):
        a, b, arus_ma, _ = baca(robot, nyala=(nomor == "2"))
        b = "tidak terbaca" if b is None else f"{b} V"
        return f"A = {a} V, B = {b}, arus = {arus_ma} mA"
    if nomor == "3":
        return f"Sensor A = {baca_a_5_kali(robot)}"
    if nomor == "4":
        return f"Pin yang aktif = {robot['pin_aktif']} (driver motor di pin 25)"
    if nomor == "5":
        ketemu = robot["alamat_ditemukan"]
        ketemu = "tidak ada" if ketemu is None else hex(ketemu)
        return f"Yang menjawab = {ketemu}, program mencari = {hex(robot['alamat_program'])}"
    if nomor == "6":
        a, _, _, mentah = baca(robot, nyala=True)
        return f"Data mentah A = {mentah} (1 angka = 0.004 V), program menampilkan = {a} V"
    return "Tes tidak ada"


def main():
    jawaban = random.choice(list(MASALAH))
    robot = MASALAH[jawaban]
    jumlah_tes = 0
    print("Robotmu bertingkah aneh. Cari penyebabnya!")
    while True:
        print()
        for nomor, nama in TES.items():
            print(nomor, "-", nama)
        print("t - Tebak masalahnya")
        pilihan = input("Pilih: ").strip().lower()
        if pilihan != "t":
            if pilihan in TES:
                jumlah_tes += 1
            print(">>", jalankan_tes(robot, pilihan))
            continue
        daftar = list(MASALAH)
        for i, nama in enumerate(daftar, 1):
            print(i, "-", nama)
        nomor = input("Nomor masalah: ").strip()
        if not nomor.isdigit() or not 1 <= int(nomor) <= len(daftar):
            print("Nomor tidak ada, kembali ke daftar tes.")
            continue
        benar = daftar[int(nomor) - 1] == jawaban
        print()
        print("BENAR!" if benar else "SALAH.", "Masalahnya:", jawaban)
        print("Jumlah tes yang dipakai:", jumlah_tes)
        break


if __name__ == "__main__":
    main()
