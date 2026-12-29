from misteri import MASALAH, baca, baca_a_5_kali
from robot import *

def detektif(robot):
    # Tes 2: ukur saat motor menyala
    a, b, arus_ma, mentah = baca(robot, nyala=True)

    if b is None:
        # Tes 5: pindai alamat
        return penyebab_sensor_kosong(robot["alamat_program"], robot["alamat_ditemukan"]), 2

    if arus_ma < 20:
        #Tes 4: cek pin
        return penyebab_motor_diam(robot["pin_aktif"]), 2

    if a < 4:
        # Tes 6: data mentah
        if rumus_salah(mentah, a):
            return "Rumus salah di program C", 2

    if a != b:
        # Tes 3: baca sensor A 5 kali saat motor diam
        bacaan = baca_a_5_kali(robot)
        if sensor_acak(bacaan):
            return "Sensor A acak", 2
        if sensor_a_macet(bacaan[0], a, arus_ma):
            return "Sensor A macet", 2
        return tebak(a, b, arus_ma)[0], 2

    return tebak(a, b, arus_ma)[0], 1

benar = 0
total_tes = 0
for masalah, robot in MASALAH.items():
    jawaban, jumlah_tes = detektif(robot)
    total_tes += jumlah_tes
    if jawaban == masalah:
        benar += 1
    else:
        print("SALAH:", masalah, "| dijawab:", jawaban)

print(benar, "dari", len(MASALAH), "benar")
print("Rata-rata tes:", round(total_tes / len(MASALAH), 1))

from misteri import buat_robot

KASUS_SULIT = {
    "Sambungan buruk + Beban berlebih": buat_robot(r_sambungan=1.0, arus=0.41),
    "Baterai lemah + Rumus salah di program C": buat_robot(baterai=5.4, r_baterai=3.3, arus=0.15, skala=0.002),
    "Baterai lemah + Pin salah di program C": buat_robot(baterai=5.4, r_baterai=3.3, arus=0.002, pin_aktif=26),
    "Beban berlebih + Alamat salah di program C": buat_robot(arus=0.42, alamat_program=0x41),
    "Beban berlebih + Sensor A macet": buat_robot(arus=0.42, a_macet=True),
}

print()
for masalah, robot in KASUS_SULIT.items():
    print("Asli     :", masalah)
    print("Dijawab  :", detektif(robot)[0])
    print()