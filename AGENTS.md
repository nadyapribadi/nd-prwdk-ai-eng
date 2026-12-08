# Panduan notebook belajar

Pakai panduan ini saat membuat, merevisi, atau mengecek file `.ipynb` di semua modul. Kerjakan modul dan sesi yang diminta.

## Materi, bahasa, dan urutan file

- Baca PDF sesi kalau tersedia. Pakai PDF untuk menentukan cakupan teori dan mengambil soal latihan. Kalau PDF belum bisa dibaca, sebutkan bagian yang belum bisa dicocokkan.
- Notebook harus bisa dipelajari tanpa membuka PDF. Untuk setiap topik, jelaskan konsepnya, kasih contoh kode yang bisa dijalankan, lalu bantu pembaca membaca hasilnya. Boleh tambah contoh sendiri supaya bedanya lebih kelihatan. Tandai soal tambahan jika ada.
- Tulis dalam bahasa Indonesia sehari-hari. Anggap pembaca baru belajar ngoding dan belum kenal aljabar atau kalkulus. Kenalkan istilah, simbol, dan rumus lewat contoh kecil. Tunjukkan dari mana angka di tiap langkah berasal. Buang pengantar dan pengulangan yang nggak membantu pembaca menjalankan atau memahami contoh.
- Di tiap folder sesi, urutkan nama file dengan awalan `a_`, `b_`, `c_`, dan seterusnya, pakai nama topik yang jelas, misalnya `a_list_dan_tuple.ipynb`. Gabung topik yang enak dipelajari bareng. Pisah kalau topiknya butuh penjelasan atau beberapa contoh tersendiri.
- Simpan skrip asli dari instruktur di subfolder `materi_instruktur/` dalam sesi terkait. Pertahankan nama, nomor urut, dan isi file aslinya. Letakkan PDF dan notebook belajar langsung di folder sesi.
- Buat satu notebook per exercise dari instruktur, sesuai urutan aslinya. Kalau ada dua file teori sebelum latihan, nama file latihan bisa dimulai dari `c_exercise_1_vocabulary.ipynb`, lalu `d_exercise_2_pengguna_fitur.ipynb`. Simpan soal buatan sendiri di notebook latihan tambahan setelah semua exercise instruktur. Jangan tambah bagian “Coba Sendiri”.

## Urutan isi notebook

**Notebook teori**

1. **Judul dan arah belajar.** Sebutkan apa yang bisa dilakukan setelah membaca. Kalau perlu konsep dari sesi sebelumnya, sebutkan konsepnya dan tautkan ke notebook terkait.
2. **Satu bagian per konsep.** Mulai dari kapan konsepnya dipakai, lalu tunjukkan data kecil dan hasil yang diharapkan. Letakkan sel kode tepat setelah penjelasan. Di bawah sel, bahas bagian output yang perlu diperhatikan.
3. **Contoh pembanding.** Pakai data yang sama dan ubah satu hal, misalnya nama yang dicari atau operasi yang dipakai. Tunjukkan apa yang berubah di hasil dan kaitkan dengan aturannya. Taruh contoh gabungan setelah konsep penyusunnya sudah dikenalkan.

**Notebook latihan**

1. **Soal.** Ikuti urutan dari sumber instruktur. Kalau ada beberapa instruksi dalam satu exercise, pecah jadi bagian dengan heading masing-masing. Tulis pertanyaan, aturan, serta contoh input dan output di setiap bagian.
2. **Cara mikir.** Pakai urutan **Diketahui → Ditanya → Solusi**. Mulai dari langkah manual, lalu susun pseudocode. Kalau ada nilai yang berubah berulang kali, pakai tabel kecil untuk menunjukkan kapan nilainya berubah atau tetap.
3. **Kode.** Beri satu solusi sederhana per bagian. Tulis data contoh langsung di sel kode dan cetak nilainya. Pisahkan sel data dari sel solusi kalau datanya panjang. Buat tiap bagian bisa dimulai dari sel datanya sendiri. Kalau inputnya berasal dari hasil bagian sebelumnya, tulis nilai contoh itu dan sebutkan asalnya.
4. **Hasil.** Jalankan solusi dan cek apakah outputnya sesuai dengan yang diminta soal.

Pakai heading untuk topik, soal, dan solusi supaya gampang dicari dari outline notebook. Contoh pendek boleh memakai paragraf dan satu sel kode. Contoh yang panjang boleh dibagi jadi beberapa sel dengan penjelasan di dekat langkah yang dibahas.

## Cara mikir sebelum nulis kode

Untuk setiap contoh kode dan soal, beri penjelasan singkat tepat sebelum sel kode. Untuk contoh sederhana, beberapa kalimat cukup. Untuk soal yang lebih rumit, bedah langkahnya sampai pembaca bisa menyusun pseudocode sendiri.

1. **Diketahui.** Ambil fakta, input, dan aturan dari soal. Kalau ini demo tanpa soal, sebutkan apa yang lagi dicoba dan kenapa pakai data contoh itu.
2. **Ditanya.** Sebutkan hasil yang dicari dan bentuknya. Tunjukkan petunjuk dari soal yang membantu memilih konsep, misalnya “hitung berapa kali tiap nama muncul” berarti perlu menyimpan satu hitungan per nama.
3. **Solusi.** Kerjakan contoh kecil secara manual. Tunjukkan keputusan yang diambil, data apa yang perlu disimpan, dan apa yang berubah di tiap langkah. Dari situ, tulis pseudocode dengan kalimat sederhana, lalu terjemahkan ke kode. Jelaskan kenapa konsepnya cocok untuk langkah itu.

## Contoh yang bisa dibandingkan

- Cetak nilai input dengan label yang jelas, termasuk kalau input berasal dari variabel, dari pengguna, atau dari data yang disiapkan di sel sebelumnya. Cetak hasilnya juga. Cantumkan bentuk output yang patut diperhatikan kalau bentuknya kurang jelas.
- Kalau operasi mengubah data, tampilkan kondisi awal dan hasil langsung setelah operasi itu. Kalau beberapa operasi dijalankan berurutan, tampilkan hasil per langkah. Kalau operasi mengambil nilai sekaligus mengubah koleksi, seperti `pop()`, tampilkan nilai yang diambil dan isi yang tersisa.
- Kalau data tetap sama, tampilkan hasilnya dan jelaskan kenapa. Misalnya, untuk `discard()`, tunjukkan satu nama yang ada dan satu nama yang memang belum ada. Untuk membandingkan dua cara, mulai dari input yang setara supaya efek tiap cara kelihatan.
- Variasikan contoh sesuai perilaku yang sedang diajarkan. Coba kasus biasa dan satu kasus pembanding yang relevan, seperti data kosong, nama ganda, atau item yang nggak ditemukan. Kalau urutan atau pilihan hasil bisa berbeda saat dijalankan, jelaskan apa yang tetap bisa dicek. Kalau contoh sengaja memicu error, tampilkan arti errornya dan biarkan contoh berikutnya tetap bisa jalan.

## Memilih solusi latihan

- Ambil soal dari materi instruktur yang tersedia, termasuk PDF atau screenshot. Ikuti teknik yang memang diwajibkan soal, seperti `list comprehension`, `.get()`, atau `.items()`.
- Pilih langkah yang gampang diikuti dengan materi sesi ini atau sesi sebelumnya. Pakai nama variabel yang jelas dan pecah ekspresi yang menyembunyikan beberapa keputusan. Untuk pencarian akurasi tertinggi, misalnya, tunjukkan perbandingan satu angka dengan angka terbaik yang tersimpan.
- Pakai data yang bisa diedit langsung di sel, tanpa toggle `pakai_input` atau prompt `input()`. Kalau soal atau pengguna memang meminta input interaktif, tampilkan contoh yang bisa diketik dan cetak ulang nilai yang dipakai.
- Tambah solusi alternatif kalau pengguna memintanya. Jalankan dengan input yang sama dan jelaskan kapan cara itu berguna.

## Sebelum selesai

- Cocokkan isi teori dan daftar soal dengan PDF. Jalankan semua sel dari awal dengan kernel baru dan cek apakah hasil yang dicetak sesuai dengan penjelasannya.
- Kalau notebook bergantung pada file, paket, atau server lokal seperti MySQL, taruh catatan singkat sebelum dipakai. Cantumkan letak file atau cara cek pengaturan seperti host, port, database, dan user. Ambil kredensial dari konfigurasi lokal. Kalau koneksi belum bisa diuji, sebutkan itu.

## Ketentuan khusus Modul 01 sesi 01–05

- **Pakai kode yang bisa ditelusuri pemula.** Pertahankan konsep yang sedang dilatih, misalnya `def`, parameter, dan `return` di sesi 05. Cek urutan materi sebelum memakai teknik dari sesi sebelumnya. Gunakan nama variabel yang jelas. Pisahkan keputusan, konversi, dan pemanggilan fungsi yang bertumpuk jika hasil di tengah membantu pembaca. Operasi sederhana seperti `total = harga * jumlah` cukup ditulis langsung. Pakai loop dan percabangan biasa jika itu lebih mudah diikuti. `import`, lambda, dan comprehension boleh dipakai jika sudah dikenalkan atau diminta soal. Jelaskan teknik yang diwajibkan soal saat pertama dipakai. Pilih penyiapan contoh yang tidak membutuhkan modul, toggle, atau abstraksi tambahan tanpa manfaat belajar.
- **Bangun pemahaman dari contoh kecil.** Jelaskan istilah dan sintaks dekat kode pertama yang memakainya. Bedakan parameter dari argumen, `return` dari `print()`, dan teks dari angka saat perbedaannya berpengaruh. Coba tiap konsep penyusun sebelum menggabungkannya. Mulai dengan kasus biasa, baru bahas kasus khusus yang relevan. Tunjukkan perubahan nilai saat loop atau saat mengisi koleksi, misalnya `[]` → `[10000]` → `[10000, 9000]`.
- **Pertahankan aturan dan format dari sumber.** Cocokkan pertanyaan, contoh masukan, hasil, dan format file dengan soal instruktur. Tandai keputusan tambahan seperti pembulatan, validasi, atau penanda berhenti. Pastikan pseudocode, kode, petunjuk menjalankan, dan penjelasan hasil tetap cocok setiap kali salah satunya direvisi.
- **Kumpulkan Solusi 2 di akhir notebook.** Selesaikan semua soal dan Solusi 1 dahulu. Jika Solusi 2 diminta dan ada cara lain yang membantu belajar, letakkan semuanya di satu bagian paling bawah. Pakai nomor dan judul soal yang sama, tingkat kesulitan pemula, dan masukan yang setara untuk membandingkan hasil. Jelaskan manfaat pendekatannya. Hindari alternatif yang cuma mengganti nama variabel atau menambah fungsi tanpa tujuan belajar.
- **Bedakan soal mandiri dan soal yang bersambung.** Aturan menyiapkan data sendiri di atas berlaku untuk bagian mandiri. Jika soal lanjutan memang memakai hasil soal sebelumnya, jelaskan sel mana yang harus dijalankan dan gunakan hasil aslinya. Misalnya, soal 4 sesi 05 menulis `invoice.txt` dan soal 5 membuka file yang sama dalam mode baca. Tampilkan contoh isi file dalam penjelasan. Jalankan contoh soal 5 tanpa membuat ulang file atau menimpa transaksi dari soal 4.
- **Cek cara pembaca menjalankan notebook.** Selain menjalankan seluruh notebook dengan kernel baru, coba bagian mandiri secara terpisah. Untuk soal yang bersambung, uji alur dari pembuat data sampai pembacanya. Pakai masukan yang berbeda dari contoh untuk memastikan hasil mengikuti masukan pembaca. Untuk latihan invoice, pastikan isi file tetap sama setelah dibaca.
