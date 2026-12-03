# Panduan notebook belajar

Pakai panduan ini saat membuat, merevisi, atau mengecek file `.ipynb` di semua modul. Kerjakan modul dan sesi yang diminta.

## Materi, bahasa, dan urutan file

- Baca PDF sesi kalau tersedia. Pakai PDF untuk menentukan cakupan teori dan mengambil soal latihan. Kalau PDF belum bisa dibaca, sebutkan bagian yang belum bisa dicocokkan.
- Notebook harus bisa dipelajari tanpa membuka PDF. Untuk setiap topik, jelaskan konsepnya, kasih contoh kode yang bisa dijalankan, lalu bantu pembaca membaca hasilnya. Boleh tambah contoh sendiri supaya bedanya lebih kelihatan. Tandai soal tambahan jika ada.
- Tulis dalam bahasa Indonesia sehari-hari. Anggap pembaca baru belajar ngoding dan belum kenal aljabar atau kalkulus. Kenalkan istilah, simbol, dan rumus lewat contoh kecil. Tunjukkan dari mana angka di tiap langkah berasal. Buang pengantar dan pengulangan yang nggak membantu pembaca menjalankan atau memahami contoh.
- Di tiap folder sesi, urutkan nama file dengan awalan `a_`, `b_`, `c_`, dan seterusnya, pakai nama topik yang jelas, misalnya `a_list_dan_tuple.ipynb`. Gabung topik yang enak dipelajari bareng. Pisah kalau topiknya butuh penjelasan atau beberapa contoh tersendiri.
- Simpan skrip asli dari instruktur di subfolder `materi_instruktur/` dalam sesi terkait. Pertahankan nama, nomor urut, dan isi file aslinya. Letakkan PDF dan notebook belajar langsung di folder sesi.
- Taruh soal dan pembahasan di notebook latihan terpisah, misalnya `c_latihan_dan_pembahasan.ipynb` kalau dua file teori mendahuluinya. Jangan tambah bagian “Coba Sendiri”.

## Urutan isi notebook

**Notebook teori**

1. **Judul dan arah belajar.** Sebutkan apa yang bisa dilakukan setelah membaca. Kalau perlu konsep dari sesi sebelumnya, sebutkan konsepnya dan tautkan ke notebook terkait.
2. **Satu bagian per konsep.** Mulai dari kapan konsepnya dipakai, lalu tunjukkan data kecil dan hasil yang diharapkan. Letakkan sel kode tepat setelah penjelasan. Di bawah sel, bahas bagian output yang perlu diperhatikan.
3. **Contoh pembanding.** Pakai data yang sama dan ubah satu hal, misalnya nama yang dicari atau operasi yang dipakai. Tunjukkan apa yang berubah di hasil dan kaitkan dengan aturannya. Taruh contoh gabungan setelah konsep penyusunnya sudah dikenalkan.

**Notebook latihan**

1. **Soal.** Pakai satu heading per soal dan ikuti urutan PDF. Di bawahnya, taruh pertanyaan, aturan, dan satu pasangan contoh input dan output.
2. **Cara mikir.** Pakai urutan **Diketahui → Ditanya → Solusi**. Mulai dari langkah manual, lalu susun pseudocode.
3. **Solusi 1 dan Solusi 2.** Beri subheading dan sel kode untuk tiap solusi. Untuk solusi kedua, sorot langkah yang berubah dan sebutkan materi sebelumnya yang dipakai, kalau ada.
4. **Bandingkan hasil.** Cek hasil kedua solusi terhadap output yang diharapkan. Tutup dengan perbedaan yang bisa dilihat dari contoh dan kapan masing-masing cara berguna.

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

## Latihan progresif untuk setiap soal

- Sertakan setiap soal dari PDF sesi. Untuk **masing-masing soal**, tulis apa yang diminta, contoh input dan output yang cocok, serta cara menurunkan solusi sebelum memperlihatkan kode.
- **Solusi 1** pakai materi sesi tersebut dan dasar yang memang dibutuhkan untuk menjalankannya. **Solusi 2** boleh memakai materi sesi tersebut dan semua sesi sebelumnya. Pilih konsep yang membantu menyelesaikan soal. Kalau konsepnya sama, cari perbedaan nyata di langkah atau cara menyimpan dan mengolah data. Jelaskan kalau soal itu memang nggak punya alternatif yang bermakna dengan materi yang sudah dipelajari.
- Jalankan kedua solusi dengan contoh input yang sama. Kalau butuh input dari pengguna, tampilkan contoh nilai yang bisa dimasukkan dan cetak ulang nilai yang dipakai. Jelaskan beda pendekatan dan kapan masing-masing berguna.

## Sebelum selesai

- Cocokkan isi teori dan daftar soal dengan PDF. Jalankan semua sel dari awal dengan kernel baru dan cek apakah hasil yang dicetak sesuai dengan penjelasannya.
- Kalau notebook bergantung pada file, paket, atau server lokal seperti MySQL, taruh catatan singkat sebelum dipakai. Cantumkan letak file atau cara cek pengaturan seperti host, port, database, dan user. Ambil kredensial dari konfigurasi lokal. Kalau koneksi belum bisa diuji, sebutkan itu.
