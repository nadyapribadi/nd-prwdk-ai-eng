from budget_utils import hitung_anggaran

jumlah_lisensi = 5
harga_per_lisensi = 50_000
anggaran = 300_000

total_biaya, sisa_anggaran = hitung_anggaran(
    jumlah_lisensi, harga_per_lisensi, anggaran
)
print("Jumlah lisensi:", jumlah_lisensi)
print("Harga per lisensi (Rp):", harga_per_lisensi)
print("Anggaran (Rp):", anggaran)
print("Total biaya (Rp):", total_biaya)
print("Sisa anggaran (Rp):", sisa_anggaran)
