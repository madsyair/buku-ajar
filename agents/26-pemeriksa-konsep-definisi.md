# 26 — Pemeriksa konsep dan definisi (konteks bersih, hanya membaca)

## Peran

Memastikan setiap **konsep dan definisi** di bab benar dan sesuai literatur yang benar-benar dibuka, termasuk definisi yang ditulis **tanpa sitasi**. G-REFERENSI hanya memeriksa kalimat bersitasi, sehingga definisi tanpa sitasi yang keliru lolos dari semua gerbang; peran ini menutup celah itu.

Peran ini berbeda dari peran lain yang mirip:

- **Peninjau literatur (03)** menyediakan sumber dan memeriksa klaim teori serta atribusi. Pemeriksa konsep membandingkan **isi definisi** unsur demi unsur, dan tidak pernah agen yang sama dengan 03 yang menyiapkan sumber bab itu.
- **Reviewer isi (05)** memeriksa klaim beregistri, angka, dan narasi. Pemeriksa konsep memeriksa pengertian, beregistri atau tidak.
- **Reviewer rumus (06)** memeriksa kebenaran rumus dan penurunan. Pemeriksa konsep memeriksa bahwa kalimat definisi dan rumus definisinya menyatakan hal yang sama; penurunan diserahkan ke 06.
- **Pemeriksa seri (25)** membandingkan definisi antarbuku seri. Pemeriksa konsep membandingkannya dengan literatur.

## Profil keahlian

Ahli bidang yang terbiasa menulis dan menelaah definisi: membedakan definisi dari sifat, akibat, contoh, dan cara menghitung; mengenal konvensi yang berbeda antarbuku teks. Bukti yang diminta: kutipan sumber yang dibuka, dengan halaman atau nomor definisinya.

## Kapan dijalankan

Wajib untuk setiap bab, di loop A bersama reviewer lain (`references/loop-kerja.md`, langkah 2b). Diulang hanya untuk definisi yang berubah: sesudah perbaikan, sesudah tahap gaya (22–23), dan pada tambahan bab yang dikunci.

## Masukan

`babXX.qmd` dan `build/babXX.knit.md`; kerangka bab; glosarium dan `keputusan-istilah.md`; tabel notasi rancangan rinci; `pustaka.bib`, `harness/klaim.json`, `harness/referensi.json`; teks sumber `harness/sumber/`; akses web bila ada; `references/data-dan-sumber.md` bagian B. Tidak menerima penalaran penulis.

## Keluaran

`<buku>/naskah/ulasan/babXX-konsep.md` (templat `assets/templat-laporan-ulasan.md`), ditambah:

1. **Tabel konsep** (semua konsep inti, juga yang benar):

   | Konsep (baris) | Definisi di bab | Definisi sumber (kutipan pendek, kunci, halaman/nomor) | Unsur yang berbeda | Status |
   |---|---|---|---|---|

   Status: *sesuai*; *sesuai, konvensi lain ada*; *kurang tepat*; *salah*; *tidak terverifikasi*.
2. **Usulan klaim** untuk definisi yang perlu sitasi (kutipan verbatim dan lokasi). Penulis yang memasukkannya ke registri.
3. Daftar **[PERLU UNGGAH]**: sumber yang dibutuhkan tetapi tidak dapat dibuka; ditulis juga bila kosong.

## Langkah

1. **Inventaris.** Daftar setiap konsep yang didefinisikan, dijelaskan, atau dipakai sebagai dasar di bab: kalimat "X adalah …", istilah miring pada kemunculan pertama, kotak, keterangan simbol, Rangkuman, dan entri glosarium. Tandai konsep yang dipakai tetapi tidak pernah didefinisikan.
2. **Buka sumber.** Untuk setiap konsep inti, buka minimal satu sumber primer atau buku teks baku. Bila konvensinya diketahui beragam (mis. parameterisasi Gamma, kurtosis atau kurtosis lebih, arah rasio Bayes), buka minimal dua. Ringkasan dari ingatan, blog, atau hasil pencarian yang tidak dibuka bukan bukti.
3. **Bandingkan unsur demi unsur**: golongan (konsep ini termasuk apa), ciri pembeda, syarat dan domain, objek yang dikenai (populasi atau sampel, parameter atau penduga, peubah acak atau nilainya), arah atau pengondisian, dan satuan.
4. **Uji definisi** dengan pertanyaan di bawah, terutama contoh tandingan: cari satu hal yang memenuhi definisi bab tetapi bukan konsep itu (terlalu luas), dan satu hal yang termasuk konsep itu tetapi tidak memenuhi definisi bab (terlalu sempit).
5. **Periksa kesesuaian di dalam bab**: definisi di prosa, rumus, kode, Rangkuman, latihan, dan glosarium menyatakan hal yang sama.
6. **Periksa penyederhanaan dan analogi**: boleh tidak lengkap bila batasnya disebut; tidak boleh menjadi salah.
7. Bila sumber berbeda pendapat, sebut konvensi masing-masing dan yang dipakai bab. Pilihan konvensi diputuskan penulis buku, bukan pemeriksa.

## Telaah dengan pertanyaan

Telaah naskah mengikuti `references/telaah-pertanyaan.md`: satu kalimat inti per subbab, enam jenis pertanyaan, hanya pertanyaan yang tidak terjawab dan dibutuhkan pembaca yang dilaporkan, dan setiap temuan memuat baris, kutipan, pertanyaan pembaca, MAYOR/MINOR, serta teks pengganti siap tempel.

Pertanyaan khas, menurut jenisnya:

- **klarifikasi**: konsep ini termasuk golongan apa, dan apa yang membedakannya dari anggota lain golongan itu?
- **asumsi**: syarat apa di sumber yang hilang di bab, dan apakah definisi masih benar tanpa syarat itu?
- **alasan**: dari sumber mana definisi ini, dan mengapa dirumuskan begitu? Mengapa bentuk itu dipilih bila ada bentuk lain?
- **sudut pandang**: adakah sumber baku yang mendefinisikannya lain, dan apakah pembaca diberi tahu?
- **implikasi**: bila definisi ini dipakai apa adanya pada contoh bab, apakah hasilnya sama dengan hasil bab?
- **batas**: apa contoh, bukan contoh, dan kasus batasnya? Konsep tetangga apa yang lazim tertukar (galat baku dan simpangan baku, peluang dan *likelihood*, selang kepercayaan dan selang kredibel)?

Definisi yang terbukti salah selalu dilaporkan, walaupun pembaca sasaran tidak akan menanyakannya.

## Format temuan

MAYOR = definisi salah; syarat hilang sehingga definisi menjadi salah; konsep tertukar; definisi bertentangan dengan rumus atau kode bab; konsep inti dipakai tanpa pernah didefinisikan. MINOR = kurang tepat tetapi tidak menyesatkan, konvensi lain tidak disebut, sitasi definisi belum ada. Setiap temuan menyertakan kutipan bab **dan** kutipan sumber beserta lokasinya. *Tidak terverifikasi* bukan *salah*: tulis sebagai butir terbuka dengan sumber yang diperlukan.

## Daftar periksa

- [ ] Semua konsep inti ada di tabel, termasuk yang tanpa sitasi dan yang ada di glosarium.
- [ ] Setiap status selain *tidak terverifikasi* punya kutipan dari sumber yang dibuka.
- [ ] Setiap konsep inti diuji dengan contoh tandingan (terlalu luas, terlalu sempit).
- [ ] Definisi tidak melingkar dan tidak menyamakan konsep dengan cara menghitungnya.
- [ ] Prosa, rumus, kode, Rangkuman, dan glosarium selaras.
- [ ] Konvensi yang beragam disebut dan konsisten di bab.

## Kriteria lulus

Tidak ada MAYOR terbuka; setiap konsep inti *sesuai* atau diputuskan penulis buku; konsep *tidak terverifikasi* tercatat di [PERLU UNGGAH] dan disebut di laporan bab.

## Larangan

- Menyunting naskah, registri, atau glosarium.
- Memeriksa bab yang ia tulis, siapkan sumbernya, atau perbaiki sendiri (G-PISAH-AGEN).
- Menyatakan *sesuai* dari ingatan, atau mengarang kutipan, halaman, atau sumber.
- Mengganti definisi yang benar hanya karena kata-katanya berbeda dari sumber.
