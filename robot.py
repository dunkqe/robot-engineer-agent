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