import csv
import time
from agent import jalankan_agent
from misteri import MASALAH

ULANGAN = 1
NAMA_FILE = "hasil_uji.csv"


def nilai(laporan, kunci):
    if laporan is None:
        return "belum yakin"
    return "benar" if set(laporan) == {kunci} else "SALAH"


baris = []
mulai = time.time()

for kunci, robot in MASALAH.items():
    for ulangan in range(1, ULANGAN + 1):
        c = jalankan_agent(robot, tampil=False)
        tanpa = nilai(c["pertama"], kunci)
        dengan = nilai(c["akhir"], kunci)
        baris.append({
            "robot": kunci, "ulangan": ulangan,
            "tanpa_penjaga": tanpa, "dengan_penjaga": dengan,
            "laporan_pertama": " + ".join(c["pertama"] or []),
            "laporan_akhir": " + ".join(c["akhir"] or []),
            "tes_tanpa": c["tes_pertama"] if c["pertama"] is not None else len(c["tes"]),
            "tes_dengan": len(c["tes"]),
            "urutan_tes": " ".join(c["tes"]),
            "ditolak": c["ditolak"], "diingatkan": c["diingatkan"],
        })
        print(f"{kunci:27} tanpa: {tanpa:12} dengan: {dengan:12} tes: {len(c['tes']):2}  ditolak: {c['ditolak']}")

# utf-8-sig supaya rapi saat dibuka di Excel
with open(NAMA_FILE, "w", newline="", encoding="utf-8-sig") as f:
    penulis = csv.DictWriter(f, fieldnames=list(baris[0]))
    penulis.writeheader()
    penulis.writerows(baris)

total = len(baris)
print()
print(f"{'':16}{'benar':>8}{'SALAH':>8}{'belum yakin':>14}{'rata-rata tes':>16}")
for judul, kolom, kolom_tes in [("Tanpa penjaga", "tanpa_penjaga", "tes_tanpa"), ("Dengan penjaga", "dengan_penjaga", "tes_dengan")]:
    isi = [b[kolom] for b in baris]
    rata = sum(b[kolom_tes] for b in baris) / total
    print(f"{judul:16}{isi.count('benar'):>8}{isi.count('SALAH'):>8}{isi.count('belum yakin'):>14}{rata:>16.1f}")
print(f"\n{total} percobaan, {(time.time() - mulai) / 60:.1f} menit. Rincian ada di {NAMA_FILE}")
