def ukur(baterai = 6.1, r_baterai = 2.2, r_sambungan = 0.0, arus = 0.18):
    a = baterai - r_baterai * arus
    b = a - r_sambungan * arus
    arus_ma = arus * 1000
    return round(a, 1), round(b, 1), round(arus_ma)

def tebak(a, b, arus_ma):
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
        

print("Normal            ->", tebak(*ukur()))
print("Sambungan buruk   ->", tebak(*ukur(r_sambungan=1.0)))
print("Beban berlebih    ->", tebak(*ukur(arus=0.42)))
print("Baterai lemah     ->", tebak(*ukur(baterai=5.4, r_baterai=3.3, arus=0.15)))
print("Kabel motor lepas ->", tebak(*ukur(arus=0.002)))
print("Dua gangguan      ->", tebak(*ukur(r_sambungan = 1.0, arus = 0.41)))
print("Lemah, 200 mA     ->", tebak(*ukur(baterai=5.4, r_baterai=3.3, arus=0.20)))