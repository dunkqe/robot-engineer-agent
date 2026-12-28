def ukur(baterai = 6.1, r_baterai = 2.2, r_sambungan = 0.0, arus = 0.18):
    a = baterai - r_baterai * arus
    b = a - r_sambungan * arus
    arus_ma = arus * 1000
    return round(a, 1), round(b, 1), round(arus_ma)

def tebak(a, b, arus_ma):
    if a is None or b is None:
        return ["Sensor tidak terbaca"]
    dugaan = []
    if arus_ma < 20:
        dugaan.append("Kabel motor lepas")
        
    if a - b > 0.1:
        dugaan.append("Sambungan buruk")

    if arus_ma > 300:
        dugaan.append("Beban berlebih")

    if a < 5.3 and arus_ma <= 300:
        dugaan.append("Baterai lemah")
    if not dugaan:
        dugaan.append("Normal")
    return dugaan

def sensor_a_macet(a_diam, a_nyala, arus_ma):
    return arus_ma > 100 and a_diam - a_nyala < 0.1

def sensor_acak(bacaan):
    return max(bacaan) - min(bacaan) > 0.5

def rumus_salah(mentah, volt_program):
    volt_benar = mentah * 0.004
    return abs(volt_benar - volt_program) > 0.1

def penyebab_motor_diam(pin_aktif):
    if pin_aktif == 25:
        return "Kabel motor lepas"
    else:
        return "Pin salah di program C"

def penyebab_sensor_kosong(alamat_program, alamat_ditemukan):
    if alamat_ditemukan is None:
        return "Kabel data sensor lepas"
    elif alamat_ditemukan != alamat_program:
        return "Alamat salah di program C"
    else:
        return "Belum yakin"

print("Normal            ->", tebak(*ukur()))
print("Sambungan buruk   ->", tebak(*ukur(r_sambungan=1.0)))
print("Beban berlebih    ->", tebak(*ukur(arus=0.42)))
print("Baterai lemah     ->", tebak(*ukur(baterai=5.4, r_baterai=3.3, arus=0.15)))
print("Kabel motor lepas ->", tebak(*ukur(arus=0.002)))
print("Dua gangguan      ->", tebak(*ukur(r_sambungan = 1.0, arus = 0.41)))
print("Lemah, 200 mA     ->", tebak(*ukur(baterai=5.4, r_baterai=3.3, arus=0.20)))
print("Robot 1           ->", sensor_a_macet(5.4, 4.9, 150))
print("Robot 2           ->", sensor_a_macet(5.4, 5.4, 150))
print("Kabel lepas       ->", sensor_a_macet(6.1, 6.1, 2))
print("Sensor stabil     ->", sensor_acak([5.7, 5.7, 5.6, 5.7, 5.7]))
print("Sensor acak       ->", sensor_acak([5.7, 6.4, 5.1, 6.2, 5.0]))
print("Sensor B kosong   ->", tebak(5.7, None, 180))
print("Rumus benar       ->", rumus_salah(1425, 5.7))
print("Rumus salah       ->", rumus_salah(1425, 2.85))
print("Pin 25 aktif      ->", penyebab_motor_diam(25))
print("Pin 26 aktif      ->", penyebab_motor_diam(26))
print("Tidak menjawab    ->", penyebab_sensor_kosong(0x40, None))
print("Alamat beda       ->", penyebab_sensor_kosong(0x41, 0x40))
print("Alamat sama       ->", penyebab_sensor_kosong(0x40, 0x40))