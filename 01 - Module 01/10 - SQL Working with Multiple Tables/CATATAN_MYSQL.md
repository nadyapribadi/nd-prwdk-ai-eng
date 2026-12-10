# Catatan MySQL lokal

| Isian | Nilai |
| --- | --- |
| Host | `127.0.0.1` |
| Port | `3306` |
| Username yang dicoba | `root` (pakai akun MySQL lo kalau berbeda) |
| Password | Password yang lo set waktu setup MySQL. Masukkan di prompt notebook. |
| Database latihan | `world` untuk sesi 09 dan `sakila` untuk sesi 10 |

1. Buka [notebook koneksi MySQL](b_query_gabungan_dan_koneksi_mysql.ipynb) dan pilih kernel **Anaconda**.
2. Hapus `#` di depan `cek_mysql()`, jalankan selnya, lalu isi password.
3. Kalau `sakila` muncul, jalankan `contoh_sakila()` di sel berikutnya.

Kalau lupa letak masalahnya:

- **No module named mysql** → jalankan `%pip install mysql-connector-python` di kernel yang dipakai.
- **Access denied** → periksa akun dan password MySQL.
- **Can't connect** → periksa apakah server MySQL sedang jalan.
- **world/sakila nggak muncul** → cek apakah database sudah diimpor dan akun punya akses.
