def hitung_anggaran(jumlah_lisensi, harga_per_lisensi, anggaran):
    total_biaya = jumlah_lisensi * harga_per_lisensi
    sisa_anggaran = anggaran - total_biaya
    return total_biaya, sisa_anggaran
