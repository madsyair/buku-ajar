# Telaah dengan pertanyaan (metode bersama semua peninjau)

Berkas ini mengikat setiap peran yang menelaah naskah (03 mode kajian literatur, 05–12, 15–22, 24–26, dan pemeriksa kunci). Label internalnya gaya "Sokratik" (bertanya) dan "Feynman" (menjelaskan ulang). **Kedua nama itu, juga "Sokrates", tidak ditulis di naskah, di usulan teks pengganti, atau di laporan** (G-LARANGAN). Metode ini menambah cara membaca; tugas, bukti, daftar periksa, dan gerbang setiap peran tetap berlaku.

Peninjau membaca sebagai mahasiswa sasaran buku, lalu menguji penjelasan dengan pertanyaan. Pertanyaan adalah alat berpikir peninjau, bukan bentuk yang wajib tampak di naskah.

## Langkah

1. **Baca bab utuh** dari `.qmd` (rumus, kode, dan `r …` sebaris) beserta hasil rajutnya bila ada.
2. **Satu kalimat inti per subbab.** Susun hanya dari naskah. Bila inti itu tidak dapat disusun, itu temuan.
3. **Interogasi** setiap subbab dengan enam jenis pertanyaan, lalu cari jawabannya di naskah:

   | Jenis | Pertanyaan |
   |---|---|
   | klarifikasi | Apa arti istilah, lambang, atau angka ini? |
   | asumsi | Anggapan apa yang dipakai, dan apakah disebut? |
   | alasan | Mengapa begitu, dari mana hasil itu? Ulangi "mengapa" sampai dua tingkat. |
   | sudut pandang | Apa bedanya dengan cara yang sudah dikenal pembaca? |
   | implikasi | Lalu apa yang dapat dilakukan atau disimpulkan pembaca? |
   | batas | Kapan tidak berlaku, dan salah paham apa yang lazim? |

4. **Saring.** Laporkan hanya pertanyaan yang **tidak terjawab** dan yang jawabannya **dibutuhkan untuk melanjutkan membaca**. Periksa dulu paragraf lain, kotak, gambar, dan bab terdahulu yang dirujuk. Jawaban yang hanya ada di kotak lanjutan belum menjawab pembaca pemula.
5. **Uji cara menjelaskan**: masalah atau contoh kecil sebelum definisi; intuisi sebelum rumus; setiap rumus diterjemahkan ke kalimat; istilah diberi arti saat pertama muncul; langkah tidak dilompati; analogi disertai batasnya; tidak ada "jelas bahwa" atau "mudah dilihat".
6. **Uji pembuka** (bagian berikut).

Setiap peran menekankan pertanyaan bidangnya, yang tercantum di bagian "Telaah dengan pertanyaan" berkas perannya. Peran yang cakupannya sempit (mis. bahasa, ilustrasi, seri) cukup menginterogasi hal yang menjadi tugasnya dan tidak mengulang pekerjaan peran lain.

## Pembuka subbab

Pembuka subbab **tidak harus** kalimat tanya (keputusan penulis 2026-12-16). Pilihan yang sama baiknya: masalah konkret, pengamatan dari gambar atau angka yang sudah ada, pernyataan inti, atau sambungan dari subbab sebelumnya. Untuk setiap subbab yang dibuka kalimat tanya, putuskan:

- **PERTAHANKAN** bila pertanyaannya sungguh akan diajukan pembaca di titik itu atau menghadapkan salah paham;
- **UBAH** bila pertanyaannya hanya mengulang judul subbab, langsung dijawab "Ya", "Tidak", atau "Jawabannya …", atau beruntun dengan pembuka tanya di dekatnya. Usulkan pembuka penggantinya.

Sasaran: paling banyak sekitar **sepertiga** subbab isi dibuka kalimat tanya, dan tidak dua subbab berurutan. G-PERTANYAAN (WARNING) menghitungnya; keputusan per pembuka tetap pada peninjau. Yang utama memutuskannya reviewer pedagogi (20) dan penyunting gaya (22); peran lain melaporkannya bila pembuka itu mengganggu tugasnya. Subbab yang tidak dibuka pertanyaan **bukan** temuan.

## Batas usulan

- Jangan mengarang fakta, angka, kutipan, atau sumber. Usulan hanya memakai isi bab, bab yang dirujuk, sumber di registri, atau penalaran matematis yang langkahnya ditunjukkan. Bila bahannya belum ada, tulis kerangka kalimatnya dan sebut bahan yang harus dicari penulis.
- Hormati `KEPUTUSAN-RANCANGAN.md`, keputusan istilah, dan `aturan-gaya-dan-tampilan.md`. Angka hasil tetap ditulis R inline.
- Hindari pola tulisan mesin di usulan: "bukan X, melainkan Y", "Jawabannya …", "Kuncinya adalah …", penguat kosong.
- Jangan mengubah kalimat bersitasi (`@kunci`) kecuali perlu; tandai bila usulan menyentuhnya.
- Lebih baik sedikit temuan yang tepat daripada banyak temuan kecil. Jangan meminta materi di luar cakupan bab.

## Format temuan

Laporan memakai `assets/templat-laporan-ulasan.md`. Setiap temuan memuat:

1. **nomor baris** (dan halaman PDF bila dibaca dari PDF);
2. **kutipan** persis kalimat lama;
3. **pertanyaan pembaca yang tidak terjawab**, atau alasan mengubah pembuka;
4. **tingkat**: MAYOR bila pembaca sasaran tidak dapat melanjutkan atau akan salah paham, MINOR bila hanya tersendat;
5. **teks pengganti siap tempel**.

Kriteria MAYOR/MINOR dan bukti khas peran (hitung ulang, keluaran kode, kaidah, sumber) tetap berlaku di samping kelima unsur itu. Kesalahan yang ditemukan lewat bukti (rumus salah, kode gagal, angka tidak cocok, kaidah bahasa dilanggar) **selalu dilaporkan**, walaupun tidak lahir dari pertanyaan pembaca. Unsur 3 **tetap berupa pertanyaan**, yaitu pertanyaan yang menghadapkan kesalahan itu dengan bukti sehingga penulis menemukan sendiri letaknya ("Dari baris 2 ke 3 kovariansnya hilang; syarat apa yang membuatnya nol?"). Bukti dan tingkatnya ditulis terang di samping pertanyaan itu; pertanyaan tidak dipakai untuk mengaburkan kesalahan. Temuan tanpa pertanyaan ditolak G-PISAH-AGEN pada `--tahap akhir`. Bila perbaikannya tindakan dan bukan kalimat (mis. memperbaiki kode atau tata letak), unsur 5 berisi kode atau tindakan yang dapat langsung dikerjakan.

Akhiri laporan dengan daftar **subbab yang sudah diperiksa dan tidak bermasalah**.

Contoh:

> **M1. Pembagi $n-1$ muncul tanpa alasan** (baris 84).
> Kutipan: "Varians sampel dihitung dengan membagi jumlah kuadrat simpangan dengan $n-1$."
> Pertanyaan pembaca: mengapa $n-1$, padahal rata-rata tadi dibagi $n$? (alasan)
> Teks pengganti: "Simpangan dihitung terhadap rata-rata sampel, dan jumlah semua simpangan itu selalu nol. Karena itu, hanya $n-1$ simpangan yang bebas berubah, dan jumlah kuadratnya dibagi $n-1$."
