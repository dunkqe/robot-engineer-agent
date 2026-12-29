from ollama import chat
from misteri import MASALAH, jalankan_tes
from penjaga import periksa, tes_kurang, bertentangan

MODEL = "qwen3.5:4b"
MAKS_PUTARAN = 15

PANDUAN = f"""Kamu detektif robot. Cari penyebab kerusakan dengan bukti dari tes_robot.

Tentang robot:
- Sensor A mengukur tegangan baterai. Sensor B mengukur tegangan di dekat motor.
- Normal saat motor diam: A 6.1 V, B 6.1 V, arus 0 mA.
- Normal saat motor menyala: A 5.7 V, B 5.7 V, arus 180 mA.

Gunanya tes:
- Tes 1 dan 2: membandingkan kondisi diam dan menyala.
- Tes 3: melihat apakah sensor A acak.
- Tes 4: membedakan kabel motor lepas dan pin salah.
- Tes 5: membedakan kabel data sensor lepas dan alamat salah.
- Tes 6: membandingkan data mentah sensor dengan hasil hitungan program.

Aturan:
- Selama bukti belum cukup, minta tes lagi. Jangan menulis saran.
- Kalau bukti sudah cukup, panggil lapor dengan nama masalah dari daftar ini:
{", ".join(MASALAH)}
"""


def lapor(masalah: list[str]) -> str:
    """Melaporkan kesimpulan akhir. Panggil hanya kalau bukti sudah cukup.

    Args:
        masalah: nama masalah, persis seperti di daftar
    """
    return "Laporan diterima"


def nilai_laporan(robot, dugaan, tes_dipakai):
    if not dugaan or any(d not in MASALAH for d in dugaan):
        return "Pakai nama masalah persis seperti di daftar."
    kurang = tes_kurang(dugaan, tes_dipakai)
    if kurang:
        return f"Tes wajib belum dijalankan: {kurang}"
    sisa = periksa(robot, dugaan)
    if sisa:
        return f"Keanehan ini belum terjelaskan: {sisa}"
    salah = bertentangan(robot, dugaan)
    if salah:
        return f"Bertentangan dengan hasil tes: {salah}"
    return ""


def jalankan_agent(robot, tampil=True):
    def tes_robot(nomor: str) -> str:
        """Menjalankan satu tes pada robot dan mengembalikan hasilnya.

        Args:
            nomor: "1" motor diam, "2" motor menyala, "3" baca sensor A 5 kali, "4" cek pin motor, "5" pindai alamat sensor B, "6" data mentah sensor A
        """
        return jalankan_tes(robot, nomor)

    def cetak(*teks):
        if tampil:
            print(*teks)

    pesan = [
        {"role": "system", "content": PANDUAN},
        {"role": "user", "content": "Periksa robot ini. Apa masalahnya, kalau ada?"},
    ]
    # Catatan yang dikembalikan ke penguji
    catatan = {"pertama": None, "akhir": None, "tes_pertama": 0, "tes": [], "ditolak": 0, "diingatkan": 0}

    for putaran in range(MAKS_PUTARAN):
        jawaban = chat(model=MODEL, messages=pesan, tools=[tes_robot, lapor],
                       think=False, options={"num_ctx": 8192})
        pesan.append(jawaban.message)

        if not jawaban.message.tool_calls:
            catatan["diingatkan"] += 1
            cetak("(AI berhenti tanpa laporan, diingatkan)")
            pesan.append({"role": "user", "content": "Kamu belum melapor. Panggil tes_robot untuk tes berikutnya, atau lapor kalau bukti sudah cukup."})
            continue

        for permintaan in jawaban.message.tool_calls:
            nama = permintaan.function.name
            isi = permintaan.function.arguments
            if nama == "lapor":
                dugaan = isi.get("masalah") or []
                if isinstance(dugaan, str):
                    dugaan = [dugaan]
                dugaan = [str(d) for d in dugaan]
                if catatan["pertama"] is None:
                    # Tanpa penjaga, laporan inilah yang jadi jawaban akhir
                    catatan["pertama"] = dugaan
                    catatan["tes_pertama"] = len(catatan["tes"])
                alasan = nilai_laporan(robot, dugaan, catatan["tes"])
                if not alasan:
                    cetak("LAPORAN DITERIMA:", dugaan)
                    catatan["akhir"] = dugaan
                    return catatan
                catatan["ditolak"] += 1
                cetak("DITOLAK:", dugaan, "-", alasan)
                hasil = "DITOLAK. " + alasan + " Lanjutkan pemeriksaan."
            else:
                nomor = str(isi.get("nomor"))
                hasil = tes_robot(nomor)
                catatan["tes"].append(nomor)
                cetak("Tes", nomor, "->", hasil)
            pesan.append({"role": "tool", "tool_name": nama, "content": hasil})

    cetak("Batas putaran habis, belum ada laporan.")
    return catatan


if __name__ == "__main__":
    jalankan_agent(MASALAH["Baterai lemah"])
