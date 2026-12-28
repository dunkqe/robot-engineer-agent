from robot import *

UJI = [
    # nama, hasil, harapan
    ("Normal", tebak(*ukur()), ["Normal"]),
    ("Sambungan buruk", tebak(*ukur(r_sambungan=1.0)), ["Sambungan buruk"]),
    ("Beban berlebih", tebak(*ukur(arus=0.42)), ["Beban berlebih"]),
    ("Baterai lemah", tebak(*ukur(baterai=5.4, r_baterai=3.3, arus=0.15)), ["Baterai lemah"]),
    ("Lemah, 200 mA", tebak(*ukur(baterai=5.4, r_baterai=3.3, arus=0.20)), ["Baterai lemah"]),
    ("Kabel motor lepas", tebak(*ukur(arus=0.002)), ["Kabel motor lepas"]),
    ("Dua gangguan", tebak(*ukur(r_sambungan=1.0, arus=0.41)), ["Sambungan buruk", "Beban berlebih"]),
    ("Sensor B kosong", tebak(5.7, None, 180), ["Sensor tidak terbaca"]),
    ("Robot 1", sensor_a_macet(5.4, 4.9, 150), False),
    ("Robot 2", sensor_a_macet(5.4, 5.4, 150), True),
    ("Kabel lepas", sensor_a_macet(6.1, 6.1, 2), False),
    ("Sensor stabil", sensor_acak([5.7, 5.7, 5.6, 5.7, 5.7]), False),
    ("Sensor acak", sensor_acak([5.7, 6.4, 5.1, 6.2, 5.0]), True),
    ("Rumus benar", rumus_salah(1425, 5.7), False),
    ("Rumus salah", rumus_salah(1425, 2.85), True),
    ("Pin 25 aktif", penyebab_motor_diam(25), "Kabel motor lepas"),
    ("Pin 26 aktif", penyebab_motor_diam(26), "Pin salah di program C"),
    ("Tidak menjawab", penyebab_sensor_kosong(0x40, None), "Kabel data sensor lepas"),
    ("Alamat beda", penyebab_sensor_kosong(0x41, 0x40), "Alamat salah di program C"),
    ("Alamat sama", penyebab_sensor_kosong(0x40, 0x40), "Belum yakin"),
]

lolos = 0
for nama, hasil, harapan in UJI:
    if hasil == harapan:
        lolos += 1
    else:
        print("GAGAL:", nama, "| hasil:", hasil, "| harapan:", harapan)

print(lolos, "dari", len(UJI), "lolos")