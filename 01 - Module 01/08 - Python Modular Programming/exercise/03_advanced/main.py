from budgeting import hitung_anggaran
from budgeting.loader import baca_input
from budgeting.report import tampilkan_laporan

teks = "5,50000,300000"
jumlah_lisensi, harga_per_lisensi, anggaran = baca_input(teks)
total_biaya, sisa_anggaran = hitung_anggaran(
    jumlah_lisensi, harga_per_lisensi, anggaran
)
tampilkan_laporan(
    jumlah_lisensi, harga_per_lisensi, anggaran, total_biaya, sisa_anggaran
)
