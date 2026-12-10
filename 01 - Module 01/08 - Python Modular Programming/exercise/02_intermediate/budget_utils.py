def hitung_anggaran(jumlah_lisensi, harga_per_lisensi, anggaran):
    total_biaya = jumlah_lisensi * harga_per_lisensi
    sisa_anggaran = anggaran - total_biaya
    return total_biaya, sisa_anggaran


if __name__ == "__main__":
    print("Demo budget_utils")
    total_biaya, sisa_anggaran = hitung_anggaran(5, 50_000, 300_000)
    print("Total biaya (Rp):", total_biaya)
    print("Sisa anggaran (Rp):", sisa_anggaran)
