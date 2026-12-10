def baca_input(teks):
    bagian = teks.split(",")
    jumlah_lisensi = int(bagian[0])
    harga_per_lisensi = int(bagian[1])
    anggaran = int(bagian[2])
    return jumlah_lisensi, harga_per_lisensi, anggaran
